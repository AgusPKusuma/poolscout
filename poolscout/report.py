"""Output rendering: terminal brief, Markdown report, static HTML brief.

The HTML brief is a single self-contained file (inline CSS, no external
assets) so it can be hosted as-is (e.g. GitHub Pages) as the live demo.
CoinGecko attribution is printed in every output format.
"""
from __future__ import annotations

import html
from datetime import datetime
from typing import Optional

from .models import TokenReport, clean_text, escape_markdown

ATTRIBUTION = "Data provided by CoinGecko — https://www.coingecko.com"
ATTRIBUTION_HTML = ('Data provided by <a href="https://www.coingecko.com" '
                    'rel="noopener">CoinGecko</a>')

_ICON = {"pass": "✅", "flag": "⚠️", "fail": "⛔", "unavailable": "—"}
_VERDICT_ICON = {"SCOUT": "🟢", "WATCH": "🟡", "AVOID": "🔴"}


def _sorted(reports: list[TokenReport]) -> list[TokenReport]:
    order = {"SCOUT": 0, "WATCH": 1, "AVOID": 2}
    return sorted(reports, key=lambda r: (order.get(r.verdict, 3), -r.score))


def terminal_brief(reports: list[TokenReport], mode: str, generated_at: datetime,
                   data_note: Optional[str] = None) -> str:
    lines = [
        "=" * 72,
        f"PoolScout — Solana new-pool due-diligence brief  [{mode.upper()} mode]",
        f"Generated: {generated_at.strftime('%Y-%m-%d %H:%M UTC')}",
    ]
    if data_note:
        lines.append(f"Data note: {data_note}")
    lines.append("=" * 72)
    for rep in _sorted(reports):
        p = rep.pool
        lines.append("")
        lines.append(f"{_VERDICT_ICON[rep.verdict]} {rep.verdict}  "
                     f"{clean_text(p.base_token_symbol)}/{clean_text(p.quote_token_symbol)}  "
                     f"(score {rep.score}/100)")
        lines.append(f"   {rep.memo}")
        for rule in rep.rules:
            lines.append(f"   {_ICON[rule.status]} {rule.rule}: {rule.figure} — {rule.detail}")
    lines += ["", "-" * 72, ATTRIBUTION,
              "Solana mint/freeze authority verified directly via the public "
              "Solana mainnet RPC (getAccountInfo)."]
    return "\n".join(lines)


def markdown_report(reports: list[TokenReport], mode: str, generated_at: datetime,
                    data_note: Optional[str] = None) -> str:
    lines = [
        "# PoolScout — Solana New-Pool Due-Diligence Brief",
        "",
        f"- Mode: **{mode}**",
        f"- Generated: {generated_at.strftime('%Y-%m-%d %H:%M UTC')}",
    ]
    if data_note:
        lines.append(f"- Data note: {data_note}")
    lines += ["", f"> {ATTRIBUTION}. Solana mint/freeze authority is verified "
              "directly on-chain via the public Solana mainnet RPC (`getAccountInfo`).",
              ""]
    for rep in _sorted(reports):
        p = rep.pool
        lines += [f"## {_VERDICT_ICON[rep.verdict]} {rep.verdict} — "
                  f"{escape_markdown(p.base_token_symbol)}/{escape_markdown(p.quote_token_symbol)} (score {rep.score}/100)",
                  "", rep.memo, "",
                  "| Rule | Result | Figure | Detail | Source |",
                  "|---|---|---|---|---|"]
        for rule in rep.rules:
            lines.append(f"| {rule.rule} | {_ICON[rule.status]} {rule.status} | "
                         f"{rule.figure} | {rule.detail} | {rule.source} |")
        lines.append("")
    lines += ["---", f"*{ATTRIBUTION}. Not financial advice — a screening aid only.*"]
    return "\n".join(lines)


_CSS = """
:root{color-scheme:light}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;background:#f6f7f9;color:#14181d}
header{background:#0b3d2e;color:#fff;padding:28px 20px}header h1{margin:0 0 6px;font-size:26px}
header p{margin:2px 0;opacity:.9;font-size:14px}.wrap{max-width:960px;margin:0 auto;padding:20px}
.card{background:#fff;border:1px solid #e3e6ea;border-radius:12px;padding:18px 20px;margin:16px 0;box-shadow:0 1px 3px rgba(16,24,40,.06)}
.card h2{margin:0 0 4px;font-size:20px}.meta{color:#5b6572;font-size:13px;margin-bottom:10px}
.badge{display:inline-block;padding:2px 10px;border-radius:999px;font-weight:700;font-size:13px;color:#fff}
.SCOUT{background:#1a9e54}.WATCH{background:#d99a00}.AVOID{background:#d43a2f}
.score{float:right;font-size:22px;font-weight:700;color:#0b3d2e}
table{width:100%;border-collapse:collapse;font-size:13.5px;margin-top:8px}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid #eef0f3;vertical-align:top}
th{color:#5b6572;font-weight:600}.st{font-weight:700;white-space:nowrap}
.st-pass{color:#1a9e54}.st-flag{color:#b97e00}.st-fail{color:#d43a2f}.st-unavailable{color:#8a94a0}
.memo{font-size:14.5px;line-height:1.55}.addr{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;color:#5b6572;word-break:break-all}
footer{color:#5b6572;font-size:13px;text-align:center;padding:24px 12px 36px}
.note{background:#fff7e0;border:1px solid #f0d48a;border-radius:10px;padding:10px 14px;font-size:13.5px}
"""


def html_report(reports: list[TokenReport], mode: str, generated_at: datetime,
                data_note: Optional[str] = None) -> str:
    e = html.escape
    parts = [
        "<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>PoolScout — Solana New-Pool Due-Diligence Brief</title>",
        f"<style>{_CSS}</style></head><body>",
        "<header><h1>🔭 PoolScout</h1>",
        "<p>Solana new-pool due-diligence agent — every figure traceable to its source.</p>",
        f"<p>Mode: <strong>{e(mode)}</strong> · Generated {e(generated_at.strftime('%Y-%m-%d %H:%M UTC'))}</p>",
        "</header>", '<div class="wrap">',
    ]
    if data_note:
        parts.append(f'<div class="note">⚠️ {e(data_note)}</div>')
    for rep in _sorted(reports):
        p = rep.pool
        parts.append('<section class="card">')
        parts.append(f'<span class="score">{rep.score}/100</span>')
        parts.append(f'<h2>{e(clean_text(p.base_token_symbol) or chr(63))}/{e(clean_text(p.quote_token_symbol) or chr(63))} '
                     f'<span class="badge {rep.verdict}">{rep.verdict}</span></h2>')
        parts.append(f'<div class="meta">Pool created {e(p.created_at.strftime("%Y-%m-%d %H:%M UTC") if p.created_at else "n/a")} · '
                     f'Liquidity and trading data by CoinGecko</div>')
        parts.append(f'<p class="memo">{e(rep.memo)}</p>')
        parts.append("<table><tr><th>Rule</th><th>Result</th><th>Figure</th>"
                     "<th>Detail</th><th>Source</th></tr>")
        for rule in rep.rules:
            parts.append(
                f"<tr><td>{e(rule.rule)}</td>"
                f'<td class="st st-{rule.status}">{e(rule.status.upper())}</td>'
                f"<td>{e(rule.figure)}</td><td>{e(rule.detail)}</td>"
                f"<td>{e(rule.source)}</td></tr>")
        parts.append("</table>")
        parts.append(f'<p class="addr">Mint: {e(p.base_token_address)}<br>'
                     f'Pool: {e(p.pool_address)}</p>')
        parts.append("</section>")
    parts.append("</div>")
    parts.append(f"<footer>{ATTRIBUTION_HTML}. Solana mint/freeze authority verified "
                 "directly on-chain via the public Solana mainnet RPC. "
                 "Not financial advice — a screening aid only.</footer>")
    parts.append("</body></html>")
    return "\n".join(parts)
