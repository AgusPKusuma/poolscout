# Recorded fixtures — provenance

Every file in this directory is a **real, unedited API response** recorded on
**2026-12-09 (~15:43–15:52 UTC)** — the pool list and four token deep-checks at
15:43–15:44, two further mint deep-checks minutes later. Nothing here is
hand-written or simulated.
They exist so `python -m poolscout --mode demo` runs fully offline and judges
can reproduce the exact brief that ships in `output/`.

| File | Source |
|---|---|
| `new_pools.json` | `GET https://api.geckoterminal.com/api/v2/networks/solana/new_pools?include=base_token` (GeckoTerminal is CoinGecko's onchain data product; the response shape is the same JSON:API shape as the CoinGecko Onchain API) |
| `token_<mint>.json` | `GET https://api.geckoterminal.com/api/v2/networks/solana/tokens/<mint>` |
| `token_info_<mint>.json` | `GET https://api.geckoterminal.com/api/v2/networks/solana/tokens/<mint>/info` |
| `rpc_mint_<mint>.json` | Solana mainnet public RPC `getAccountInfo` (`jsonParsed`) for the mint, `https://api.mainnet-beta.solana.com` |
| `fixtures_meta.json` | Capture timestamp used as the reference "now" in demo mode, so ages are reproducible |

Why GeckoTerminal for the recording? The CoinGecko Onchain API endpoints
require an API key (even the Demo plan), so a keyless live capture is only
possible through CoinGecko's public GeckoTerminal API. In **live mode**
PoolScout talks to the CoinGecko API directly
(`api.coingecko.com` Demo plan or `pro-api.coingecko.com` Pro/Analyst plan).

Known data gaps in these recordings (shown honestly in the demo output):
for brand-new tokens, GeckoTerminal's `holders.distribution_percentage` was
still `null` at capture time, so the holder-concentration rule reports
"unavailable" for the fixture tokens. With a live Analyst-plan key, PoolScout
fills that rule from CoinGecko's token `/info` endpoint (and can enrich it
with `/top_holders`).

Refresh the fixtures any time with:

```bash
python scripts/capture_fixtures.py
```
