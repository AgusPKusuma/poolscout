"""Data sources for PoolScout.

Two interchangeable sources expose the same interface:

- ``CoinGeckoSource`` — live mode. Talks to the CoinGecko API:
  Demo plan  -> https://api.coingecko.com/api/v3, header ``x-cg-demo-api-key``
  Pro/Analyst-> https://pro-api.coingecko.com/api/v3, header ``x-cg-pro-api-key``
  Endpoints used:
    GET /onchain/networks/solana/new_pools?include=base_token
    GET /onchain/networks/solana/tokens/{address}/info
    GET /onchain/networks/solana/tokens/{address}/top_holders?holders=10  (Analyst+)
  plus the public Solana mainnet RPC for the mint-authority cross-check.

- ``FixtureSource`` — demo mode. Loads the recorded responses bundled in
  ``poolscout/fixtures/`` (see that folder's README for provenance). Fully
  offline; every figure is a real recorded API response.

Both return the models defined in ``poolscout.models``.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

import requests

from .models import MintAuthority, PoolData, TokenInfo, clean_text

FIXTURES_DIR = Path(__file__).parent / "fixtures"
SOLANA_RPC_URL = "https://api.mainnet-beta.solana.com"
USER_AGENT = "poolscout/0.1 (hackathon project; data by CoinGecko)"


def _f(value) -> Optional[float]:
    try:
        return float(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def _i(value) -> Optional[int]:
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def _honeypot(value) -> Optional[bool]:
    """Normalise the API's is_honeypot field ('unknown' stays unknown)."""
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        v = value.strip().lower()
        if v in ("true", "yes", "1"):
            return True
        if v in ("false", "no", "0"):
            return False
    return None


def _parse_ts(value) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


def parse_pools(payload: dict) -> list[PoolData]:
    """Parse the JSON:API `new_pools` payload (CoinGecko Onchain shape).

    The same shape is returned by the CoinGecko Onchain API and by the
    public GeckoTerminal API, which is how the bundled fixtures were recorded.
    """
    included = {
        item.get("id"): item.get("attributes", {})
        for item in payload.get("included", [])
        if item.get("type") == "token"
    }
    pools: list[PoolData] = []
    for item in payload.get("data", []):
        attrs = item.get("attributes", {})
        rel = item.get("relationships", {})
        base_id = (rel.get("base_token", {}).get("data") or {}).get("id", "")
        quote_id = (rel.get("quote_token", {}).get("data") or {}).get("id", "")
        base_attrs = included.get(base_id, {})
        quote_attrs = included.get(quote_id, {})
        # Fallback for captures that only include the base token: pool names
        # are formatted "BASE / QUOTE" by the API.
        quote_symbol = quote_attrs.get("symbol")
        if not quote_symbol and " / " in (attrs.get("name") or ""):
            quote_symbol = attrs["name"].rsplit(" / ", 1)[-1].strip()
        tx = (attrs.get("transactions") or {}).get("h24") or {}
        pools.append(
            PoolData(
                pool_address=attrs.get("address") or item.get("id", ""),
                pool_name=clean_text(attrs.get("name")) or "?",
                base_token_address=base_attrs.get("address")
                or base_id.replace("solana_", ""),
                base_token_symbol=clean_text(base_attrs.get("symbol")) or "?",
                quote_token_symbol=clean_text(quote_symbol) or "?",
                created_at=_parse_ts(attrs.get("pool_created_at")),
                reserve_usd=_f(attrs.get("reserve_in_usd")),
                fdv_usd=_f(attrs.get("fdv_usd")),
                volume_h24_usd=_f((attrs.get("volume_usd") or {}).get("h24")),
                buys_h24=_i(tx.get("buys")),
                sells_h24=_i(tx.get("sells")),
                unique_traders_h24=_i(tx.get("unique_traders")),
            )
        )
    return pools


def parse_mint_account(payload: dict, mint: str) -> MintAuthority:
    """Parse a Solana RPC getAccountInfo (jsonParsed) response for a mint."""
    result = payload.get("result") or {}
    value = result.get("value")
    if not value:
        return MintAuthority(mint=mint, mint_authority=None, freeze_authority=None,
                             found=False)
    parsed = ((value.get("data") or {}).get("parsed") or {})
    info = parsed.get("info") or {}
    return MintAuthority(
        mint=mint,
        mint_authority=info.get("mintAuthority"),
        freeze_authority=info.get("freezeAuthority"),
        decimals=_i(info.get("decimals")),
        supply_raw=str(info.get("supply")) if info.get("supply") is not None else None,
        found=True,
    )


class SolanaRPC:
    """Thin client for the public Solana mainnet RPC (live mint checks)."""

    def __init__(self, url: str = SOLANA_RPC_URL, timeout: int = 30):
        self.url = url
        self.timeout = timeout

    def get_mint(self, mint: str) -> MintAuthority:
        resp = requests.post(
            self.url,
            json={"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                  "params": [mint, {"encoding": "jsonParsed"}]},
            headers={"User-Agent": USER_AGENT},
            timeout=self.timeout,
        )
        resp.raise_for_status()
        return parse_mint_account(resp.json(), mint)


class CoinGeckoSource:
    """Live data from the CoinGecko API (Demo or Pro/Analyst plan)."""

    def __init__(self, api_key: str, plan: str = "demo", timeout: int = 30):
        plan = (plan or "demo").lower()
        if plan == "pro":
            self.base = "https://pro-api.coingecko.com/api/v3"
            self.headers = {"x-cg-pro-api-key": api_key, "accept": "application/json",
                            "User-Agent": USER_AGENT}
        else:
            self.base = "https://api.coingecko.com/api/v3"
            self.headers = {"x-cg-demo-api-key": api_key, "accept": "application/json",
                            "User-Agent": USER_AGENT}
        self.plan = plan
        self.timeout = timeout
        self.rpc = SolanaRPC()

    def _get(self, path: str, params: Optional[dict] = None) -> dict:
        resp = requests.get(f"{self.base}{path}", headers=self.headers,
                            params=params or {}, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def get_new_pools(self) -> list[PoolData]:
        payload = self._get("/onchain/networks/solana/new_pools",
                            {"include": "base_token,quote_token"})
        return parse_pools(payload)

    def get_token_info(self, mint: str) -> TokenInfo:
        """CoinGecko token /info endpoint (holder distribution included)."""
        payload = self._get(f"/onchain/networks/solana/tokens/{mint}/info")
        attrs = (payload.get("data") or {}).get("attributes") or {}
        holders = attrs.get("holders") or {}
        dist = holders.get("distribution_percentage") or {}
        info = TokenInfo(
            address=mint,
            name=clean_text(attrs.get("name")),
            symbol=clean_text(attrs.get("symbol")),
            is_honeypot=_honeypot(attrs.get("is_honeypot")),
            total_supply=_f(attrs.get("total_supply")),
            fdv_usd=None,  # /info carries supply; FDV comes from the pool record
            holder_count=_i(holders.get("count")),
            top10_share_pct=_f(dist.get("top_10")),
            source="GET /onchain/networks/solana/tokens/{address}/info",
        )
        # Enrich with top_holders when the plan allows it (Analyst+).
        # Failures (401/403 on lower plans) are non-fatal by design.
        try:
            th = self._get(f"/onchain/networks/solana/tokens/{mint}/top_holders",
                           {"holders": "10"})
            rows = ((th.get("data") or {}).get("attributes") or {}).get("holders") or []
            pct = sum(_f(r.get("percentage")) or 0.0 for r in rows[:10])
            if rows and pct > 0:
                info.top10_share_pct = pct
                info.source += " + /top_holders (Analyst+)"
        except requests.HTTPError:
            pass
        return info

    def get_mint(self, mint: str) -> MintAuthority:
        return self.rpc.get_mint(mint)


class FixtureSource:
    """Offline source backed by the recorded responses in fixtures/."""

    def __init__(self, fixtures_dir: Path = FIXTURES_DIR):
        self.dir = Path(fixtures_dir)
        meta = json.loads((self.dir / "fixtures_meta.json").read_text(encoding="utf-8"))
        self.reference_now = _parse_ts(meta.get("captured_at")) or datetime.now(timezone.utc)

    def _load(self, name: str) -> Optional[dict]:
        path = self.dir / name
        if not path.exists():
            return None
        return json.loads(path.read_text(encoding="utf-8"))

    def get_new_pools(self) -> list[PoolData]:
        payload = self._load("new_pools.json") or {}
        return parse_pools(payload)

    def get_token_info(self, mint: str) -> Optional[TokenInfo]:
        """Merge the recorded GeckoTerminal token + token/info responses.

        GeckoTerminal is CoinGecko's onchain product; its token endpoints are
        the keyless public counterparts of the CoinGecko /info data.
        """
        token = self._load(f"token_{mint}.json")
        info = self._load(f"token_info_{mint}.json")
        if token is None and info is None:
            return None
        t_attrs = ((token or {}).get("data") or {}).get("attributes") or {}
        i_attrs = ((info or {}).get("data") or {}).get("attributes") or {}
        holders = i_attrs.get("holders") or {}
        dist = holders.get("distribution_percentage") or {}
        return TokenInfo(
            address=mint,
            name=clean_text(t_attrs.get("name") or i_attrs.get("name")),
            symbol=clean_text(t_attrs.get("symbol") or i_attrs.get("symbol")),
            is_honeypot=_honeypot(i_attrs.get("is_honeypot")
                                  if i_attrs.get("is_honeypot") is not None
                                  else t_attrs.get("is_honeypot")),
            total_supply=_f(t_attrs.get("normalized_total_supply")),
            fdv_usd=_f(t_attrs.get("fdv_usd")),
            holder_count=_i(holders.get("count")),
            top10_share_pct=_f(dist.get("top_10")),
            source=("recorded GeckoTerminal /networks/solana/tokens/{address} "
                    "+ /tokens/{address}/info (fixtures)"),
        )

    def get_mint(self, mint: str) -> Optional[MintAuthority]:
        payload = self._load(f"rpc_mint_{mint}.json")
        if payload is None:
            return None
        parsed = parse_mint_account(payload, mint)
        parsed.source = "recorded Solana RPC getAccountInfo response (fixtures)"
        return parsed


def load_env_file(path: str = ".env") -> None:
    """Minimal .env loader (KEY=VALUE lines) so no extra dependency is needed."""
    p = Path(path)
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())
