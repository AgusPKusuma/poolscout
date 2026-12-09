"""Re-capture the demo fixtures from the live public endpoints.

The bundled fixtures were recorded with exactly this script on 2026-12-09.
Sources (no API key required):
  - GeckoTerminal public API (CoinGecko's onchain data product):
    new pools, token data, token info for the 4 most liquid base tokens.
  - Public Solana mainnet RPC: getAccountInfo (jsonParsed) for those mints.

Usage:  python scripts/capture_fixtures.py
"""
from __future__ import annotations

import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

FIXTURES = Path(__file__).parent.parent / "poolscout" / "fixtures"
GT = "https://api.geckoterminal.com/api/v2"
RPC = "https://api.mainnet-beta.solana.com"


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"accept": "application/json",
                                                "User-Agent": "poolscout-fixture-capture"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def post_json(url: str, payload: dict) -> dict:
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main() -> None:
    FIXTURES.mkdir(parents=True, exist_ok=True)
    pools = get_json(f"{GT}/networks/solana/new_pools?include=base_token,quote_token")
    (FIXTURES / "new_pools.json").write_text(json.dumps(pools, indent=1))

    ranked = sorted(pools["data"],
                    key=lambda p: float(p["attributes"].get("reserve_in_usd") or 0),
                    reverse=True)
    chosen = [ranked[0], ranked[1], ranked[3], ranked[-3]]
    for pool in chosen:
        mint = pool["relationships"]["base_token"]["data"]["id"].replace("solana_", "")
        token = get_json(f"{GT}/networks/solana/tokens/{mint}")
        (FIXTURES / f"token_{mint}.json").write_text(json.dumps(token, indent=1))
        time.sleep(1)
        info = get_json(f"{GT}/networks/solana/tokens/{mint}/info")
        (FIXTURES / f"token_info_{mint}.json").write_text(json.dumps(info, indent=1))
        time.sleep(1)
        rpc = post_json(RPC, {"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                              "params": [mint, {"encoding": "jsonParsed"}]})
        (FIXTURES / f"rpc_mint_{mint}.json").write_text(json.dumps(rpc, indent=1))
        print("captured", mint)
        time.sleep(1)

    meta = {"captured_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "note": "Recorded live from the public GeckoTerminal API "
                    "(api.geckoterminal.com, CoinGecko onchain data, no key required) "
                    "and the public Solana mainnet RPC. See fixtures/README.md."}
    (FIXTURES / "fixtures_meta.json").write_text(json.dumps(meta, indent=1))
    print("done ->", FIXTURES)


if __name__ == "__main__":
    main()
