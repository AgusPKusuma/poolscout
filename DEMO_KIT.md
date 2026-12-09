# PoolScout — Demo Kit

Everything the owner needs to record the demo and submit, in one pass.
Total recording time: under 3 minutes, one take, no editing required
(screen-record the terminal, then the browser).

## Before you record (2 minutes of setup)

1. Claim the free CoinGecko Analyst API key from the hackathon listing
   **before the claim deadline on the listing page**, and keep it out of the
   repo: copy `.env.example` to `.env`, paste the key, set
   `COINGECKO_API_PLAN=pro`. Never show `.env` on screen.
2. `pip install -r requirements.txt`
3. Warm run once: `python -m poolscout --mode demo` (so `output/` exists).
4. Open `output/report.html` in a browser tab, scrolled to the top.

## Shot list + narration (English, ≈2:40)

**Shot 1 — Terminal, demo mode (0:00–0:35)**
Run: `python -m poolscout --mode demo`
Say: *"This is PoolScout, a due-diligence agent for brand-new Solana pools.
Right now it's running offline on recorded CoinGecko data, so you can see
exactly what it does. It pulls the newest Solana pools from the CoinGecko
Onchain API and screens every token against nine explicit rules."*

**Shot 2 — Terminal, scroll to a WATCH and an AVOID card (0:35–1:20)**
Say: *"Each token gets a verdict — SCOUT, WATCH, or AVOID — and every figure
is traceable to its source endpoint. This one is flagged for thin liquidity
and a pool that's only minutes old. This one fails on liquidity, volume and
unique traders, so it's an AVOID. Nothing is a black box: the rule, the
threshold, and the measured figure are printed side by side."*

**Shot 3 — Terminal, the Solana check (1:20–1:55)**
Scroll to the Mint authority / Freeze authority lines.
Say: *"Here's the part an API alone can't give you. PoolScout reads the
token mint directly on Solana, through the public mainnet RPC. If the mint
authority or the freeze authority is still active, that's a hard fail —
instant AVOID — because the issuer can still print supply or freeze your
account. On these recorded tokens both authorities are revoked, so they
pass."*

**Shot 4 — Browser, `output/report.html` (1:55–2:30)**
Scroll slowly through two cards.
Say: *"The same brief is rendered as a self-contained HTML report — this is
the live demo page. Data provided by CoinGecko, with attribution on every
output, and a clear 'unavailable' wherever data doesn't exist yet instead
of an invented number."*

**Shot 5 — Terminal, live mode (2:30–2:55)**
Run: `python -m poolscout --mode live --limit 8` (key already in `.env`;
do not show the file).
Say: *"And with a CoinGecko Analyst key, the same command runs live —
fresh pools, token holder distribution from the CoinGecko info endpoint,
and the on-chain authority check, end to end. PoolScout: scout the long
tail, skip the rugs. Thank you."*

## Pre-drafted submission fields (Superteam Earn)

- **Project name:** PoolScout — Solana New-Pool Due-Diligence Agent
- **One-liner:** An agent that screens every new Solana pool with CoinGecko
  data and verifies the token mint on-chain before saying SCOUT, WATCH, or
  AVOID.
- **Description (long):**
  PoolScout is a Python CLI agent built for the Long Tail Hackathon (AI
  Agents track). It fetches newly created Solana pools from the CoinGecko
  Onchain API, screens each base token against nine explicit, published
  rules (liquidity, pool age, buy/sell balance, unique traders, volume,
  FDV/liquidity, and top-10 holder concentration from CoinGecko's token
  info endpoint), then cross-checks the mint directly on Solana via the
  public mainnet RPC: a still-active mint or freeze authority is a hard
  fail. Every verdict ships with a memo where each figure names its source
  endpoint, in three formats — terminal brief, Markdown, and a
  self-contained HTML brief that serves as the live demo. It runs offline
  in demo mode on recorded real API responses (provenance documented in
  the repo), and live with a Demo or Analyst/Pro CoinGecko key. 16 pytest
  unit tests cover every rule. Data provided by CoinGecko.
- **GitHub repo:** *(paste the public repo URL after pushing)*
- **Live demo:** *(the hosted `output/report.html`, e.g. GitHub Pages URL —
  or the repo file link)*
- **Video:** *(link after recording with the script above)*

## Owner submission checklist

- [ ] Claim Analyst API key from the listing (before its claim deadline)
- [ ] Create the public GitHub repo, push this folder, confirm no `.env`
      or key is in the history (`git log -p | grep -i coingecko_api_key`
      should only show `.env.example`)
- [ ] Optional: enable GitHub Pages on `output/report.html` from a live run
- [ ] Record the ≤3-minute video with the script above
- [ ] Submit on Superteam Earn **before 15 Dec 2026, 23:59 UTC**
