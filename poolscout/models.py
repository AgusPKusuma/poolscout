"""Data models shared across sources, screening and reporting."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import re

_ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)")
_CONTROL_RE = re.compile(r"[\x00-\x1f\x7f]")
_MD_RE = re.compile(r"(?<!\\)([\\`*_{}\[\]()#+\-.!|>])")


def clean_text(value) -> Optional[str]:
    """Strip ANSI escapes, control chars and newlines from untrusted text."""
    if value is None:
        return None
    text = _ANSI_RE.sub("", str(value))
    text = _CONTROL_RE.sub(" ", text)
    return " ".join(text.split())


def escape_markdown(value) -> str:
    """clean_text + escape markdown metacharacters."""
    return _MD_RE.sub(lambda m: "\\" + m.group(1), clean_text(value) or "")


@dataclass
class PoolData:
    """One pool from CoinGecko Onchain `new_pools` (JSON:API shape)."""

    pool_address: str
    pool_name: str
    base_token_address: str
    base_token_symbol: str
    quote_token_symbol: str
    created_at: Optional[datetime]
    reserve_usd: Optional[float]
    fdv_usd: Optional[float]
    volume_h24_usd: Optional[float]
    buys_h24: Optional[int]
    sells_h24: Optional[int]
    unique_traders_h24: Optional[int]
    source: str = "GET /onchain/networks/solana/new_pools"


@dataclass
class TokenInfo:
    """Token-level data merged from CoinGecko token endpoints."""

    address: str
    name: Optional[str] = None
    symbol: Optional[str] = None
    total_supply: Optional[float] = None
    fdv_usd: Optional[float] = None
    holder_count: Optional[int] = None
    top10_share_pct: Optional[float] = None  # % of supply held by top 10 holders
    is_honeypot: Optional[bool] = None  # True = cannot sell; None = unknown
    source: str = ""


@dataclass
class MintAuthority:
    """Parsed result of Solana RPC getAccountInfo on a token mint."""

    mint: str
    mint_authority: Optional[str]  # None = revoked / not set
    freeze_authority: Optional[str]  # None = revoked / not set
    decimals: Optional[int] = None
    supply_raw: Optional[str] = None
    found: bool = True
    source: str = "Solana RPC getAccountInfo (api.mainnet-beta.solana.com)"


@dataclass
class RuleResult:
    rule: str
    status: str  # "pass" | "flag" | "fail" | "unavailable"
    figure: str  # the actual measured figure, human readable
    detail: str  # why this status, incl. the threshold applied
    source: str  # endpoint the figure came from
    hard: bool = False  # hard rules force an AVOID verdict on fail


@dataclass
class TokenReport:
    pool: PoolData
    token_info: Optional[TokenInfo]
    mint_authority: Optional[MintAuthority]
    rules: list[RuleResult] = field(default_factory=list)
    score: int = 0  # 0..100
    verdict: str = "WATCH"  # SCOUT | WATCH | AVOID
    memo: str = ""
    deep_checked: bool = False
