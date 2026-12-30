"""Unit tests for PoolScout's screening rules and fixture parsing.

The rule tests use small hand-built inputs to exercise the rule logic itself
(threshold boundaries, hard-fail behaviour, missing-data handling). They are
NOT market data and are never presented as results — all reported figures in
PoolScout output come from real CoinGecko / Solana RPC responses, as the
fixture-provenance tests below verify for the bundled recordings.
"""
from datetime import datetime, timedelta, timezone

import pytest

from poolscout.models import MintAuthority, PoolData, TokenInfo
from poolscout.screen import screen_pool
from poolscout.sources import FixtureSource, parse_mint_account, parse_pools

NOW = datetime(2026, 12, 9, 16, 0, tzinfo=timezone.utc)


def make_pool(**overrides) -> PoolData:
    base = dict(
        pool_address="PoolAddr111",
        pool_name="TEST / SOL",
        base_token_address="MintAddr111",
        base_token_symbol="TEST",
        quote_token_symbol="SOL",
        created_at=NOW - timedelta(hours=6),
        reserve_usd=120_000.0,
        fdv_usd=600_000.0,
        volume_h24_usd=90_000.0,
        buys_h24=300,
        sells_h24=250,
        unique_traders_h24=180,
    )
    base.update(overrides)
    return PoolData(**base)


def clean_mint() -> MintAuthority:
    return MintAuthority(mint="MintAddr111", mint_authority=None,
                         freeze_authority=None, decimals=6, supply_raw="1000000")


def rule(report, name):
    return next(r for r in report.rules if r.rule.startswith(name))


# --- Rule thresholds ---------------------------------------------------------

def test_healthy_pool_is_scout():
    info = TokenInfo(address="MintAddr111", top10_share_pct=22.0)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    assert rep.verdict == "SCOUT"
    assert rep.score >= 90


def test_low_liquidity_fails():
    rep = screen_pool(make_pool(reserve_usd=500.0), now=NOW)
    assert rule(rep, "Liquidity").status == "fail"


def test_no_buys_fails():
    rep = screen_pool(make_pool(buys_h24=0, sells_h24=40), now=NOW)
    assert rule(rep, "Buy/sell").status == "fail"


def test_sell_pressure_flags_then_fails():
    rep = screen_pool(make_pool(buys_h24=60, sells_h24=100), now=NOW)
    assert rule(rep, "Buy/sell").status == "flag"
    rep = screen_pool(make_pool(buys_h24=20, sells_h24=100), now=NOW)
    assert rule(rep, "Buy/sell").status == "fail"


def test_concentrated_holders_fail():
    info = TokenInfo(address="MintAddr111", top10_share_pct=78.0)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    assert rule(rep, "Holder concentration").status == "fail"


def test_missing_holder_data_is_unavailable_not_invented():
    info = TokenInfo(address="MintAddr111", top10_share_pct=None)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    assert rule(rep, "Holder concentration").status == "unavailable"


def test_fdv_liquidity_ratio():
    rep = screen_pool(make_pool(fdv_usd=12_000_000.0, reserve_usd=120_000.0), now=NOW)
    assert rule(rep, "FDV / liquidity").status == "fail"


def test_fresh_pool_flags_age():
    rep = screen_pool(make_pool(created_at=NOW - timedelta(minutes=10)), now=NOW)
    assert rule(rep, "Pool age").status == "flag"


# --- Hard rules: Solana authority checks -------------------------------------

def test_active_mint_authority_is_hard_fail_and_avoid():
    mint = MintAuthority(mint="MintAddr111", mint_authority="SomeAuthority111",
                         freeze_authority=None)
    info = TokenInfo(address="MintAddr111", top10_share_pct=10.0)
    rep = screen_pool(make_pool(), token_info=info, mint=mint, now=NOW,
                      deep_checked=True)
    r = rule(rep, "Mint authority")
    assert r.status == "fail" and r.hard is True
    assert rep.verdict == "AVOID"


def test_active_freeze_authority_is_hard_fail():
    mint = MintAuthority(mint="MintAddr111", mint_authority=None,
                         freeze_authority="SomeAuthority111")
    rep = screen_pool(make_pool(), mint=mint, now=NOW, deep_checked=True)
    assert rule(rep, "Freeze authority").status == "fail"
    assert rep.verdict == "AVOID"


def test_shallow_screen_cannot_be_scout():
    # Without the deep check, the best possible verdict is WATCH.
    rep = screen_pool(make_pool(), now=NOW, deep_checked=False)
    assert rep.verdict == "WATCH"
    assert rule(rep, "Mint authority").status == "unavailable"


def test_parse_mint_account_revoked():
    payload = {"result": {"value": {"data": {"parsed": {"info": {
        "mintAuthority": None, "freezeAuthority": None,
        "decimals": 6, "supply": "1000"}}}}}}
    parsed = parse_mint_account(payload, "MintAddr111")
    assert parsed.mint_authority is None and parsed.found is True


def test_parse_mint_account_missing():
    parsed = parse_mint_account({"result": {"value": None}}, "MintAddr111")
    assert parsed.found is False


# --- Fixture provenance: bundled recordings are real API responses -----------

def test_fixtures_parse_into_pools():
    src = FixtureSource()
    pools = src.get_new_pools()
    assert len(pools) >= 10
    for p in pools:
        assert p.base_token_address
        assert p.pool_address


def test_fixture_deep_check_data_exists():
    src = FixtureSource()
    pools = src.get_new_pools()
    top = max(pools, key=lambda p: p.reserve_usd or 0)
    info = src.get_token_info(top.base_token_address)
    mint = src.get_mint(top.base_token_address)
    assert info is not None and info.symbol
    assert mint is not None and mint.found is True
    # Recorded 2026-12-09: these pump-style mints had both authorities revoked.
    assert mint.mint_authority is None
    assert mint.freeze_authority is None


def test_parse_pools_handles_missing_numbers():
    payload = {"data": [{"id": "solana_X", "type": "pool",
                         "attributes": {"address": "X", "name": "A / SOL"},
                         "relationships": {}}], "included": []}
    pools = parse_pools(payload)
    assert len(pools) == 1 and pools[0].reserve_usd is None
    rep = screen_pool(pools[0], now=NOW)
    assert rule(rep, "Liquidity").status == "unavailable"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))


# --- Honeypot, holder gate, sanitisation ------------------------------------

def test_honeypot_true_is_hard_fail_and_avoid():
    info = TokenInfo(address="MintAddr111", top10_share_pct=10.0,
                     is_honeypot=True)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    r = rule(rep, "Honeypot")
    assert r.status == "fail" and r.hard is True
    assert rep.verdict == "AVOID"


def test_honeypot_unknown_is_unavailable_not_pass():
    info = TokenInfo(address="MintAddr111", top10_share_pct=10.0,
                     is_honeypot=None)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    assert rule(rep, "Honeypot").status == "unavailable"


def test_unavailable_holder_data_caps_verdict_at_watch():
    info = TokenInfo(address="MintAddr111", top10_share_pct=None,
                     is_honeypot=False)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    assert rule(rep, "Holder concentration").status == "unavailable"
    assert rep.verdict == "WATCH"


def test_flag_holder_data_still_allows_scout():
    info = TokenInfo(address="MintAddr111", top10_share_pct=50.0,
                     is_honeypot=False)
    rep = screen_pool(make_pool(), token_info=info, mint=clean_mint(),
                      now=NOW, deep_checked=True)
    assert rule(rep, "Holder concentration").status == "flag"
    assert rep.verdict == "SCOUT"


def test_symbol_sanitised_in_parse_terminal_and_markdown():
    from poolscout.report import markdown_report, terminal_brief
    evil = "\x1b[31mEVIL\n# PWNED *x*"
    payload = {"data": [{"id": "solana_X", "type": "pool",
                         "attributes": {"address": "X", "name": evil + " / SOL"},
                         "relationships": {
                             "base_token": {"data": {"id": "solana_X"}},
                             "quote_token": {"data": {"id": "solana_Y"}}}}],
               "included": [
                   {"id": "solana_X", "type": "token",
                    "attributes": {"address": "X", "symbol": evil}},
                   {"id": "solana_Y", "type": "token",
                    "attributes": {"address": "Y", "symbol": "SOL"}}]}
    pool = parse_pools(payload)[0]
    assert "\x1b" not in pool.base_token_symbol
    assert "\n" not in pool.base_token_symbol
    rep = screen_pool(pool, now=NOW)
    term = terminal_brief([rep], "demo", NOW)
    md = markdown_report([rep], "demo", NOW)
    assert "\x1b" not in term and "\x1b" not in md
    assert "\\*x\\*" in md  # markdown metacharacters escaped in the report
    assert "\n# PWNED" not in md
