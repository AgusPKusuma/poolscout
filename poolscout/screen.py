"""Screening rules, verdict logic and memo generation.

Every rule is explicit, threshold-based, and carries the measured figure plus
the endpoint it came from, so a judge can trace every number in a memo back
to a CoinGecko API (or Solana RPC) response. No figure is ever invented:
when a data point is missing, the rule reports ``unavailable`` instead.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from .models import (MintAuthority, PoolData, RuleResult, TokenInfo,
                     TokenReport, clean_text)

# --- Thresholds (also documented in README.md) ------------------------------
LIQ_PASS, LIQ_FLAG = 50_000, 10_000          # reserve_in_usd
VOL_PASS, VOL_FLAG = 50_000, 5_000           # volume h24 USD
TRADERS_PASS, TRADERS_FLAG = 100, 25         # unique traders h24
RATIO_PASS, RATIO_FLAG = 0.8, 0.4            # buys / sells, h24
TOP10_PASS, TOP10_FLAG = 40.0, 60.0          # % of supply in top-10 holders
FDV_LIQ_PASS, FDV_LIQ_FLAG = 20.0, 50.0      # FDV / liquidity ratio
AGE_FRESH_H, AGE_STALE_H = 1.0, 48.0         # pool age window in hours

POOL_SRC = "CoinGecko GET /onchain/networks/solana/new_pools"
RPC_SRC = "Solana RPC getAccountInfo"


def _money(v: Optional[float]) -> str:
    if v is None:
        return "n/a"
    if v >= 1_000_000:
        return f"${v/1_000_000:.2f}M"
    if v >= 1_000:
        return f"${v/1_000:.1f}k"
    return f"${v:,.2f}"


def screen_pool(
    pool: PoolData,
    token_info: Optional[TokenInfo] = None,
    mint: Optional[MintAuthority] = None,
    now: Optional[datetime] = None,
    deep_checked: bool = False,
) -> TokenReport:
    now = now or datetime.now(timezone.utc)
    rules: list[RuleResult] = []

    # 1 — Liquidity -----------------------------------------------------------
    r = pool.reserve_usd
    if r is None:
        rules.append(RuleResult("Liquidity", "unavailable", "n/a",
                                "reserve_in_usd missing from pool record", POOL_SRC))
    else:
        status = "pass" if r >= LIQ_PASS else "flag" if r >= LIQ_FLAG else "fail"
        rules.append(RuleResult(
            "Liquidity", status, _money(r),
            f"pass ≥ {_money(LIQ_PASS)}, flag ≥ {_money(LIQ_FLAG)}, fail below",
            POOL_SRC))

    # 2 — Pool age ------------------------------------------------------------
    if pool.created_at is None:
        rules.append(RuleResult("Pool age", "unavailable", "n/a",
                                "pool_created_at missing", POOL_SRC))
    else:
        age_h = max(0.0, (now - pool.created_at).total_seconds() / 3600)
        if age_h < AGE_FRESH_H:
            status, why = "flag", "younger than 1h — almost no trading history yet"
        elif age_h <= AGE_STALE_H:
            status, why = "pass", "inside the 1–48h new-pool window"
        else:
            status, why = "flag", "older than 48h — stale for a new-pool feed"
        age_str = f"{age_h * 60:.0f}m" if age_h < 1 else f"{age_h:.1f}h"
        rules.append(RuleResult("Pool age", status, age_str, why, POOL_SRC))

    # 3 — Buy/sell balance ------------------------------------------------------
    b, s = pool.buys_h24, pool.sells_h24
    if b is None or s is None:
        rules.append(RuleResult("Buy/sell balance (24h)", "unavailable", "n/a",
                                "transaction counts missing", POOL_SRC))
    elif b == 0:
        rules.append(RuleResult("Buy/sell balance (24h)", "fail", "0 buys / "
                                f"{s} sells", "no buy pressure at all in 24h", POOL_SRC))
    elif s == 0:
        rules.append(RuleResult(
            "Buy/sell balance (24h)", "pass", f"{b} buys / 0 sells (no sells yet)",
            "buys exist and there is no sell pressure to measure against", POOL_SRC))
    else:
        ratio = b / s
        status = "pass" if ratio >= RATIO_PASS else "flag" if ratio >= RATIO_FLAG else "fail"
        rules.append(RuleResult(
            "Buy/sell balance (24h)", status, f"{b} buys / {s} sells (ratio {ratio:.2f})",
            f"pass ≥ {RATIO_PASS}, flag ≥ {RATIO_FLAG}, fail below", POOL_SRC))

    # 4 — Unique traders --------------------------------------------------------
    t = pool.unique_traders_h24
    if t is None:
        rules.append(RuleResult("Unique traders (24h)", "unavailable", "n/a",
                                "unique_traders missing", POOL_SRC))
    else:
        status = "pass" if t >= TRADERS_PASS else "flag" if t >= TRADERS_FLAG else "fail"
        rules.append(RuleResult(
            "Unique traders (24h)", status, str(t),
            f"pass ≥ {TRADERS_PASS}, flag ≥ {TRADERS_FLAG}, fail below", POOL_SRC))

    # 5 — Volume ----------------------------------------------------------------
    v = pool.volume_h24_usd
    if v is None:
        rules.append(RuleResult("Volume (24h)", "unavailable", "n/a",
                                "volume_usd.h24 missing", POOL_SRC))
    else:
        status = "pass" if v >= VOL_PASS else "flag" if v >= VOL_FLAG else "fail"
        rules.append(RuleResult(
            "Volume (24h)", status, _money(v),
            f"pass ≥ {_money(VOL_PASS)}, flag ≥ {_money(VOL_FLAG)}, fail below",
            POOL_SRC))

    # 6 — FDV / liquidity ratio ---------------------------------------------------
    fdv = (token_info.fdv_usd if token_info and token_info.fdv_usd else pool.fdv_usd)
    if fdv is None or not r:
        rules.append(RuleResult("FDV / liquidity", "unavailable", "n/a",
                                "FDV or liquidity missing", POOL_SRC))
    else:
        ratio = fdv / r
        status = "pass" if ratio <= FDV_LIQ_PASS else "flag" if ratio <= FDV_LIQ_FLAG else "fail"
        rules.append(RuleResult(
            "FDV / liquidity", status, f"{ratio:.1f}× (FDV {_money(fdv)})",
            f"pass ≤ {FDV_LIQ_PASS:.0f}×, flag ≤ {FDV_LIQ_FLAG:.0f}×, fail above",
            POOL_SRC))

    # 7 — Holder concentration (deep check) ---------------------------------------
    if token_info is None:
        rules.append(RuleResult("Holder concentration (top 10)", "unavailable", "n/a",
                                "deep check not run for this pool (outside --limit)",
                                "CoinGecko token /info"))
    elif token_info.top10_share_pct is None:
        rules.append(RuleResult(
            "Holder concentration (top 10)", "unavailable", "n/a",
            "holder distribution not yet published for this token "
            "(needs CoinGecko /info data or Analyst+ /top_holders)",
            token_info.source))
    else:
        share = token_info.top10_share_pct
        status = "pass" if share <= TOP10_PASS else "flag" if share <= TOP10_FLAG else "fail"
        rules.append(RuleResult(
            "Holder concentration (top 10)", status, f"{share:.1f}% of supply",
            f"pass ≤ {TOP10_PASS:.0f}%, flag ≤ {TOP10_FLAG:.0f}%, fail above",
            token_info.source))

    # 7b — Honeypot flag from token info (hard rule) -----------------------------
    if token_info is None or token_info.is_honeypot is None:
        rules.append(RuleResult(
            "Honeypot", "unavailable", "unknown",
            "is_honeypot not published / unknown for this token",
            token_info.source if token_info else "CoinGecko token /info"))
    elif token_info.is_honeypot:
        rules.append(RuleResult(
            "Honeypot", "fail", "is_honeypot = true",
            "token is flagged as a honeypot (buyable, not sellable) — hard fail",
            token_info.source, hard=True))
    else:
        rules.append(RuleResult(
            "Honeypot", "pass", "is_honeypot = false",
            "token is not flagged as a honeypot", token_info.source))

    # 8/9 — Solana mint & freeze authority (hard rules, deep check) ---------------
    if mint is None:
        for name in ("Mint authority (Solana)", "Freeze authority (Solana)"):
            rules.append(RuleResult(name, "unavailable", "n/a",
                                    "deep check not run for this pool (outside --limit)",
                                    RPC_SRC))
    elif not mint.found:
        for name in ("Mint authority (Solana)", "Freeze authority (Solana)"):
            rules.append(RuleResult(name, "unavailable", "n/a",
                                    "mint account not found on Solana mainnet", RPC_SRC))
    else:
        ma = mint.mint_authority
        rules.append(RuleResult(
            "Mint authority (Solana)", "pass" if ma is None else "fail",
            "revoked (null)" if ma is None else f"STILL SET: {ma}",
            "an active mint authority can create new supply at any time — hard fail"
            if ma else "supply is fixed; no one can mint more",
            mint.source, hard=True))
        fa = mint.freeze_authority
        rules.append(RuleResult(
            "Freeze authority (Solana)", "pass" if fa is None else "fail",
            "revoked (null)" if fa is None else f"STILL SET: {fa}",
            "an active freeze authority can freeze holder accounts — hard fail"
            if fa else "holder accounts cannot be frozen by an authority",
            mint.source, hard=True))

    # --- Score + verdict ---------------------------------------------------------
    weights = {"pass": 1.0, "flag": 0.5, "fail": 0.0}
    scored = [x for x in rules if x.status in weights]
    score = round(100 * sum(weights[x.status] for x in scored) / len(scored)) if scored else 0
    fails = [x for x in rules if x.status == "fail"]
    hard_fails = [x for x in fails if x.hard]
    flags = [x for x in rules if x.status == "flag"]

    holder = next((x for x in rules
                   if x.rule.startswith("Holder concentration")), None)
    holder_measured = holder is not None and holder.status in ("pass", "flag")

    if hard_fails or len(fails) >= 2:
        verdict = "AVOID"
    elif not fails and len(flags) <= 1 and deep_checked and holder_measured:
        # SCOUT needs holder concentration actually measured; unavailable
        # holder data caps the verdict at WATCH.
        verdict = "SCOUT"
    else:
        verdict = "WATCH"

    report = TokenReport(pool=pool, token_info=token_info, mint_authority=mint,
                         rules=rules, score=score, verdict=verdict,
                         deep_checked=deep_checked)
    report.memo = build_memo(report, now)
    return report


def build_memo(report: TokenReport, now: datetime) -> str:
    p = report.pool
    age = ""
    if p.created_at:
        age_h = (now - p.created_at).total_seconds() / 3600
        age = f", pool age {age_h * 60:.0f}m" if age_h < 1 else f", pool age {age_h:.1f}h"
    lines = [
        f"{clean_text(p.base_token_symbol)}/{clean_text(p.quote_token_symbol)} — verdict {report.verdict} "
        f"(score {report.score}/100). Liquidity {_money(p.reserve_usd)}, "
        f"24h volume {_money(p.volume_h24_usd)}, {p.buys_h24} buys / {p.sells_h24} sells, "
        f"{p.unique_traders_h24} unique traders{age}.",
    ]
    bad = [x for x in report.rules if x.status in ("fail", "flag")]
    if bad:
        lines.append("Watch-outs: " + "; ".join(
            f"{x.rule}: {x.figure} ({x.status})" for x in bad) + ".")
    good = [x.rule for x in report.rules if x.status == "pass"]
    if good:
        lines.append("Passing: " + ", ".join(good) + ".")
    if not report.deep_checked:
        lines.append("Pool-level screen only — run with a higher --limit for the "
                     "Solana mint-authority and holder-concentration checks.")
    lines.append(f"Mint: {p.base_token_address} · Pool: {p.pool_address}")
    return " ".join(lines)
