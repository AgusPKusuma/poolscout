"""PoolScout command line.

Usage:
    python -m poolscout --mode demo                 # offline, recorded fixtures
    python -m poolscout --mode live                 # needs COINGECKO_API_KEY
    python -m poolscout --mode live --limit 8 --out-dir output

Outputs (in --out-dir): report.md, report.html, and a terminal brief.
"""
from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from .report import html_report, markdown_report, terminal_brief
from .screen import screen_pool
from .sources import CoinGeckoSource, FixtureSource, load_env_file

DEMO_NOTE = ("Demo mode: figures come from recorded CoinGecko/GeckoTerminal API "
             "and Solana RPC responses captured 2026-12-09 (see "
             "poolscout/fixtures/README.md). Run --mode live for current data.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="poolscout",
        description="PoolScout — Solana new-pool due-diligence agent (data by CoinGecko).")
    parser.add_argument("--mode", choices=["live", "demo"], default="demo",
                        help="demo = offline recorded fixtures; live = CoinGecko API")
    parser.add_argument("--limit", type=int, default=5,
                        help="number of top pools (by liquidity) that get the deep "
                             "check: CoinGecko token info + Solana mint-authority RPC")
    parser.add_argument("--out-dir", default="output", help="output directory")
    args = parser.parse_args(argv)

    load_env_file()

    # Windows consoles default to a legacy code page (cp1252) that cannot
    # print some token names; force UTF-8 output with replacement fallback.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    if args.mode == "demo":
        source = FixtureSource()
        now = source.reference_now
        data_note = DEMO_NOTE
    else:
        api_key = os.environ.get("COINGECKO_API_KEY", "").strip()
        if not api_key:
            print("ERROR: COINGECKO_API_KEY is not set. Copy .env.example to .env "
                  "and add your CoinGecko API key, or run --mode demo.", file=sys.stderr)
            return 2
        plan = os.environ.get("COINGECKO_API_PLAN", "demo").strip().lower()
        source = CoinGeckoSource(api_key=api_key, plan=plan)
        now = datetime.now(timezone.utc)
        data_note = None

    pools = source.get_new_pools()
    if not pools:
        print("No pools returned by the data source.", file=sys.stderr)
        return 1

    # Deep-check the most liquid pools; screen the rest at pool level.
    ranked = sorted(pools, key=lambda p: p.reserve_usd or 0, reverse=True)
    deep_mints = {p.base_token_address for p in ranked[: max(0, args.limit)]}

    reports = []
    for pool in pools:
        deep = pool.base_token_address in deep_mints
        token_info = mint = None
        if deep:
            try:
                token_info = source.get_token_info(pool.base_token_address)
            except Exception as exc:  # keep the brief alive; rule shows unavailable
                print(f"warning: token info failed for {pool.base_token_address}: {exc}",
                      file=sys.stderr)
            try:
                mint = source.get_mint(pool.base_token_address)
            except Exception as exc:
                print(f"warning: Solana RPC check failed for {pool.base_token_address}: {exc}",
                      file=sys.stderr)
        reports.append(screen_pool(pool, token_info=token_info, mint=mint,
                                   now=now, deep_checked=deep))

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.md").write_text(
        markdown_report(reports, args.mode, now, data_note), encoding="utf-8")
    (out_dir / "report.html").write_text(
        html_report(reports, args.mode, now, data_note), encoding="utf-8")
    print(terminal_brief(reports, args.mode, now, data_note))
    print(f"\nWrote {out_dir / 'report.md'} and {out_dir / 'report.html'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
