# 🔭 PoolScout — Solana New-Pool Due-Diligence Agent

**PoolScout watches Solana's newest DEX pools the moment they appear, runs a
transparent due-diligence screen on each base token, and cross-checks the
token mint directly on Solana before issuing a verdict: SCOUT / WATCH / AVOID.**

New Solana pools are where the long tail lives — and where most rugs live too.
PoolScout combines the two listing ideas "token due-diligence agent" and
"new-pool scout" into one agent, then adds a verification layer no API can
fake: it reads the mint account **on-chain** and hard-fails any token whose
mint or freeze authority is still active.

Every figure in a PoolScout memo is traceable to the exact API endpoint it
came from. When data is missing, the report says `unavailable` — it never
invents a number.

> Built from scratch for the **Long Tail Hackathon — AI Agents track
> (CoinGecko × Superteam)**. All code in this repository was written during
> the hackathon (from 1 December 2026); nothing is a reskin of any starter
> kit. **Data provided by [CoinGecko](https://www.coingecko.com).**

![PoolScout HTML brief](docs/screenshot-brief.png)
![PoolScout terminal brief](docs/screenshot-terminal.png)

---

## Quick start (judges: runs end-to-end in under a minute)

```bash
git clone https://github.com/AgusPKusuma/poolscout.git && cd poolscout
pip install -r requirements.txt

# 1) Offline demo — bundled recorded API responses, no key needed
python -m poolscout --mode demo

# 2) Live mode — your own CoinGecko key
cp .env.example .env        # paste your key, set the plan
python -m poolscout --mode live --limit 8
```

Both modes print a terminal brief and write:

- `output/report.md` — Markdown brief
- `output/report.html` — self-contained static HTML brief (the live-demo
  artifact; host it anywhere, e.g. GitHub Pages)

A committed sample of the demo-mode output lives at
[`docs/sample-report.html`](docs/sample-report.html) /
[`docs/sample-report.md`](docs/sample-report.md) so the result is visible
before running anything.

Run the tests with:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

## How CoinGecko API is used

CoinGecko data is the **core** of PoolScout — the screen is meaningless
without it. Live mode calls:

| Endpoint | What PoolScout takes from it |
|---|---|
| `GET /onchain/networks/solana/new_pools?include=base_token,quote_token` | The discovery feed: pool address, creation time, `reserve_in_usd` (liquidity), `fdv_usd`, 24h `volume_usd`, 24h transactions (buys, sells, unique traders) |
| `GET /onchain/networks/solana/tokens/{address}/info` | Token name/symbol, total supply, and the **holder distribution** (`holders.distribution_percentage.top_10`) behind the concentration rule |
| `GET /onchain/networks/solana/tokens/{address}/top_holders?holders=10` | Optional enrichment of the top-10 share — **Analyst plan and above**; PoolScout degrades gracefully when the plan does not include it |

Plan support (set `COINGECKO_API_PLAN` in `.env`):

- `demo` → `https://api.coingecko.com/api/v3`, header `x-cg-demo-api-key`
- `pro` → `https://pro-api.coingecko.com/api/v3`, header `x-cg-pro-api-key`
  (the hackathon's free Analyst key is a `pro` key here)

**Demo mode** replays recorded responses instead of calling the API: the
pool feed and token data were captured from CoinGecko's public GeckoTerminal
API (`api.geckoterminal.com` — the keyless public face of the same onchain
data, in the same JSON:API shape) because the Onchain API itself requires a
key. Provenance for every fixture file is documented in
[`poolscout/fixtures/README.md`](poolscout/fixtures/README.md), and
`scripts/capture_fixtures.py` re-records them.

## How Solana is used

Solana is not a label here — it is the verification layer:

- **Discovery is Solana-native**: the screened universe is Solana DEX pools
  and SPL token mints from the CoinGecko Onchain `solana` network feed.
- **On-chain authority cross-check**: for every deep-checked token, PoolScout
  calls the public Solana mainnet RPC
  (`https://api.mainnet-beta.solana.com`, `getAccountInfo` with
  `jsonParsed` encoding) on the mint account itself and reads
  `mintAuthority` and `freezeAuthority` from the parsed mint state.
  An authority that is still set is a **hard fail** — an active mint
  authority can inflate supply, an active freeze authority can freeze holder
  accounts — no matter how good the market data looks.

## The screening rules

| Rule | Pass | Flag | Fail | Source |
|---|---|---|---|---|
| Liquidity (`reserve_in_usd`) | ≥ $50k | ≥ $10k | < $10k | CoinGecko new_pools |
| Pool age | 1–48h | < 1h or > 48h | — | CoinGecko new_pools |
| Buy/sell balance (24h) | ratio ≥ 0.8 | ≥ 0.4 | < 0.4, or 0 buys | CoinGecko new_pools |
| Unique traders (24h) | ≥ 100 | ≥ 25 | < 25 | CoinGecko new_pools |
| Volume (24h) | ≥ $50k | ≥ $5k | < $5k | CoinGecko new_pools |
| FDV / liquidity | ≤ 20× | ≤ 50× | > 50× | CoinGecko new_pools / token |
| Holder concentration (top 10) | ≤ 40% | ≤ 60% | > 60% | CoinGecko token /info (+ /top_holders on Analyst+) |
| Mint authority | revoked (null) | — | **still set (hard fail)** | Solana RPC getAccountInfo |
| Freeze authority | revoked (null) | — | **still set (hard fail)** | Solana RPC getAccountInfo |

**Verdicts.** Any hard fail, or ≥ 2 fails → **AVOID**. No fails, ≤ 1 flag,
and the deep check ran → **SCOUT**. Everything else → **WATCH**. A 0–100
score (pass = 1, flag = ½, fail = 0 across available rules) ranks the brief.
A pool that did not get the deep check can never be a SCOUT.

## Architecture

```
poolscout/
  sources.py   CoinGeckoSource (live) · FixtureSource (offline) · SolanaRPC
  screen.py    explicit threshold rules -> verdicts, scores, memos
  report.py    terminal brief · report.md · self-contained report.html
  cli.py       python -m poolscout [--mode live|demo] [--limit N] [--out-dir D]
  fixtures/    recorded real API/RPC responses + provenance README
scripts/capture_fixtures.py   re-records the fixtures from the live public APIs
tests/         pytest unit tests for every rule + fixture provenance checks
```

Only dependency: `requests`. Python 3.10+.

## Demo video

See [`DEMO_KIT.md`](DEMO_KIT.md) for the ≤ 3-minute demo script and the
pre-drafted submission fields.

## Attribution & disclaimer

Data provided by [CoinGecko](https://www.coingecko.com) — pool, token and
holder data via the CoinGecko API / GeckoTerminal. Solana mint state via the
public Solana mainnet RPC. PoolScout is a screening aid, **not financial
advice**; a SCOUT verdict means "passed these checks", never "safe to buy".

## Security

No API key is ever committed (`.env` is git-ignored; only `.env.example`
ships). Keys are read from the environment or a local `.env` file only.
