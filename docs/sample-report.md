# PoolScout — Solana New-Pool Due-Diligence Brief

- Mode: **demo**
- Generated: 2026-12-09 15:44 UTC
- Data note: Demo mode: figures come from recorded CoinGecko/GeckoTerminal API and Solana RPC responses captured 2026-12-09 (see poolscout/fixtures/README.md). Run --mode live for current data.

> Data provided by CoinGecko — https://www.coingecko.com. Solana mint/freeze authority is verified directly on-chain via the public Solana mainnet RPC (`getAccountInfo`).

## 🟡 WATCH — 乖巧宝宝/SOL (score 81/100)

乖巧宝宝/SOL — verdict WATCH (score 81/100). Liquidity $12.8k, 24h volume $14.3k, 160 buys / 49 sells, 151 unique traders, pool age 2m. Watch-outs: Liquidity: $12.8k (flag); Pool age: 2m (flag); Volume (24h): $14.3k (flag). Passing: Buy/sell balance (24h), Unique traders (24h), FDV / liquidity, Mint authority (Solana), Freeze authority (Solana). Mint: AbC85BnAwc8GTV1duVyCfFdN497VqSfnpa7LJb4xtMtL · Pool: 5KkkaMyVLwKWyCwbVBrDetPnit4SScRgv1YBonynj2cG

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⚠️ flag | $12.8k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 160 buys / 49 sells (ratio 3.27) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ✅ pass | 151 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⚠️ flag | $14.3k | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 7.9× (FDV $101.7k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | holder distribution not yet published for this token (needs CoinGecko /info data or Analyst+ /top_holders) | recorded GeckoTerminal /networks/solana/tokens/{address} + /tokens/{address}/info (fixtures) |
| Mint authority (Solana) | ✅ pass | revoked (null) | supply is fixed; no one can mint more | recorded Solana RPC getAccountInfo response (fixtures) |
| Freeze authority (Solana) | ✅ pass | revoked (null) | holder accounts cannot be frozen by an authority | recorded Solana RPC getAccountInfo response (fixtures) |

## 🔴 AVOID — jew/USDC (score 56/100)

jew/USDC — verdict AVOID (score 56/100). Liquidity $3.8k, 24h volume $8.98, 1 buys / 0 sells, 1 unique traders, pool age 1m. Watch-outs: Liquidity: $3.8k (fail); Pool age: 1m (flag); Unique traders (24h): 1 (fail); Volume (24h): $8.98 (fail). Passing: Buy/sell balance (24h), FDV / liquidity, Mint authority (Solana), Freeze authority (Solana). Mint: FsnHH9NaadyvdGkLpjRztucUBjibt7XXvWyXZ3ovpump · Pool: 4YdiPeYptKQ3tDTJi7QjMMygSZz2y16kFVgSAj5ovjq8

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $3.8k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 1 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $8.98 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 2.5× (FDV $9.5k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | holder distribution not yet published for this token (needs CoinGecko /info data or Analyst+ /top_holders) | recorded GeckoTerminal /networks/solana/tokens/{address} + /tokens/{address}/info (fixtures) |
| Mint authority (Solana) | ✅ pass | revoked (null) | supply is fixed; no one can mint more | recorded Solana RPC getAccountInfo response (fixtures) |
| Freeze authority (Solana) | ✅ pass | revoked (null) | holder accounts cannot be frozen by an authority | recorded Solana RPC getAccountInfo response (fixtures) |

## 🔴 AVOID — SIR/SOL (score 56/100)

SIR/SOL — verdict AVOID (score 56/100). Liquidity $3.2k, 24h volume $1.4k, 10 buys / 2 sells, 10 unique traders, pool age 2m. Watch-outs: Liquidity: $3.2k (fail); Pool age: 2m (flag); Unique traders (24h): 10 (fail); Volume (24h): $1.4k (fail). Passing: Buy/sell balance (24h), FDV / liquidity, Mint authority (Solana), Freeze authority (Solana). Mint: GGiATEJ5ZT2YLdjRp3VjM9ZhYeHcPXwJhiWAfRQHpump · Pool: G1Yv2Mm2TQzUns4XFKxXp6JknKsjEHWaw9CpjQMNcse9

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $3.2k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 10 buys / 2 sells (ratio 5.00) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 10 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $1.4k | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.6× (FDV $5.2k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | holder distribution not yet published for this token (needs CoinGecko /info data or Analyst+ /top_holders) | recorded GeckoTerminal /networks/solana/tokens/{address} + /tokens/{address}/info (fixtures) |
| Mint authority (Solana) | ✅ pass | revoked (null) | supply is fixed; no one can mint more | recorded Solana RPC getAccountInfo response (fixtures) |
| Freeze authority (Solana) | ✅ pass | revoked (null) | holder accounts cannot be frozen by an authority | recorded Solana RPC getAccountInfo response (fixtures) |

## 🔴 AVOID — REP/USDC (score 56/100)

REP/USDC — verdict AVOID (score 56/100). Liquidity $6.5k, 24h volume $106.72, 23 buys / 17 sells, 5 unique traders, pool age 2m. Watch-outs: Liquidity: $6.5k (fail); Pool age: 2m (flag); Unique traders (24h): 5 (fail); Volume (24h): $106.72 (fail). Passing: Buy/sell balance (24h), FDV / liquidity, Mint authority (Solana), Freeze authority (Solana). Mint: 3PhSEXXAqJR8ppGzUkaG44CeGEFHs2zCnQfxE9RWpump · Pool: 8Qno9rWwNHsKXUjML1pRke1FYEiP1VZxu9rQpv5rqnED

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $6.5k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 23 buys / 17 sells (ratio 1.35) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 5 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $106.72 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 0.1× (FDV $762.30) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | holder distribution not yet published for this token (needs CoinGecko /info data or Analyst+ /top_holders) | recorded GeckoTerminal /networks/solana/tokens/{address} + /tokens/{address}/info (fixtures) |
| Mint authority (Solana) | ✅ pass | revoked (null) | supply is fixed; no one can mint more | recorded Solana RPC getAccountInfo response (fixtures) |
| Freeze authority (Solana) | ✅ pass | revoked (null) | holder accounts cannot be frozen by an authority | recorded Solana RPC getAccountInfo response (fixtures) |

## 🔴 AVOID — profit/PUMP (score 56/100)

profit/PUMP — verdict AVOID (score 56/100). Liquidity $2.5k, 24h volume $240.84, 2 buys / 1 sells, 2 unique traders, pool age 2m. Watch-outs: Liquidity: $2.5k (fail); Pool age: 2m (flag); Unique traders (24h): 2 (fail); Volume (24h): $240.84 (fail). Passing: Buy/sell balance (24h), FDV / liquidity, Mint authority (Solana), Freeze authority (Solana). Mint: FuBTKE3tBbMc8oQB8Rjy4aGijuCYTfNFa2bx48TZGsjv · Pool: DVspPG1DNzTXZixT4dv5u7N45f8AB9Ke1UX5Bq3pCaBh

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $2.5k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 2 buys / 1 sells (ratio 2.00) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 2 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $240.84 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.3× (FDV $3.2k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | holder distribution not yet published for this token (needs CoinGecko /info data or Analyst+ /top_holders) | recorded GeckoTerminal /networks/solana/tokens/{address} + /tokens/{address}/info (fixtures) |
| Mint authority (Solana) | ✅ pass | revoked (null) | supply is fixed; no one can mint more | recorded Solana RPC getAccountInfo response (fixtures) |
| Freeze authority (Solana) | ✅ pass | revoked (null) | holder accounts cannot be frozen by an authority | recorded Solana RPC getAccountInfo response (fixtures) |

## 🔴 AVOID — ®️/SOL (score 42/100)

®️/SOL — verdict AVOID (score 42/100). Liquidity $1.2k, 24h volume $1.24, 1 buys / 0 sells, 1 unique traders, pool age 1m. Watch-outs: Liquidity: $1.2k (fail); Pool age: 1m (flag); Unique traders (24h): 1 (fail); Volume (24h): $1.24 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: HkrdEvXgi5ZSfJKGGPDRLWhbvME9DBXd8UzhEvRQpump · Pool: CiQk196U8k52McUcUTuE5qwJvm6L254igH1C52qpiW2t

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.2k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 1 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $1.24 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 3.0× (FDV $3.5k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — MAYHEM G/SOL (score 42/100)

MAYHEM G/SOL — verdict AVOID (score 42/100). Liquidity $1.6k, 24h volume $0.65, 1 buys / 0 sells, 1 unique traders, pool age 1m. Watch-outs: Liquidity: $1.6k (fail); Pool age: 1m (flag); Unique traders (24h): 1 (fail); Volume (24h): $0.65 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: GTfChddCTiHTmbeSsWornxGevU4ym4HdVKRMZJ8kpump · Pool: Bx3pVZzyiyYudNrH5dwyZ2zWxLokmTkQRXURZz2XNqz1

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.6k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 1 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $0.65 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 2.1× (FDV $3.5k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — Quanticular/SOL (score 42/100)

Quanticular/SOL — verdict AVOID (score 42/100). Liquidity $1.5k, 24h volume $140.08, 2 buys / 2 sells, 3 unique traders, pool age 1m. Watch-outs: Liquidity: $1.5k (fail); Pool age: 1m (flag); Unique traders (24h): 3 (fail); Volume (24h): $140.08 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: 4mghMDYeLWfdJwYQMhGpAVQhihC6GisfhnhTNGnwVeBE · Pool: CPVu11ixS2VoHJuTjPGpyn6KutheaC8Rd1mDtBhfKuhp

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.5k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 2 buys / 2 sells (ratio 1.00) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 3 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $140.08 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.4× (FDV $2.0k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — beer/SOL (score 42/100)

beer/SOL — verdict AVOID (score 42/100). Liquidity $1.2k, 24h volume $182.06, 12 buys / 11 sells, 5 unique traders, pool age 1m. Watch-outs: Liquidity: $1.2k (fail); Pool age: 1m (flag); Unique traders (24h): 5 (fail); Volume (24h): $182.06 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: FsMCLsLYQ4ciJNUY3KV3eKQDgeAsz98eBcASdXbppump · Pool: 344dZq8GGQK9sF4YrDSbJaj8a8rss7LCK4ec8LnusZT8

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.2k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 12 buys / 11 sells (ratio 1.09) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 5 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $182.06 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.2× (FDV $1.4k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — SATINU/SOL (score 42/100)

SATINU/SOL — verdict AVOID (score 42/100). Liquidity $1.5k, 24h volume $26.33, 5 buys / 2 sells, 2 unique traders, pool age 1m. Watch-outs: Liquidity: $1.5k (fail); Pool age: 1m (flag); Unique traders (24h): 2 (fail); Volume (24h): $26.33 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: BY5BDbnN8nPCRVTHBuP8uDXq1tc2v9kcpGN9oCBEpump · Pool: Er9EzVF9UQRBHj9chDhiGwNNF5cRVS71HXTVmF9JY4eb

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.5k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 5 buys / 2 sells (ratio 2.50) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 2 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $26.33 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 4.6× (FDV $7.0k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — exe1/SOL (score 42/100)

exe1/SOL — verdict AVOID (score 42/100). Liquidity $797.07, 24h volume $49.50, 18 buys / 13 sells, 4 unique traders, pool age 1m. Watch-outs: Liquidity: $797.07 (fail); Pool age: 1m (flag); Unique traders (24h): 4 (fail); Volume (24h): $49.50 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: JBMJnQYQiGtPGdwTjEd1wbGcQZ6HTV4FxBZAYRkFpump · Pool: 9axhyDkiRTmqWJWm74AgJ7DR2ejYBcrqfyPq9ZnKcbPY

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $797.07 | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 18 buys / 13 sells (ratio 1.38) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 4 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $49.50 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 6.1× (FDV $4.9k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — profit/SOL (score 42/100)

profit/SOL — verdict AVOID (score 42/100). Liquidity $1.4k, 24h volume $0.00, 1 buys / 0 sells, 1 unique traders, pool age 1m. Watch-outs: Liquidity: $1.4k (fail); Pool age: 1m (flag); Unique traders (24h): 1 (fail); Volume (24h): $0.00 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: AAdfEtkVb4nRyeF4a2Wdy9AUwk7BD8NSTiuZBGU26Aqv · Pool: 6SggdjUE8AzxUse3GSEHh16MrGSds3cBWAA6yum2AfeH

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.4k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 1 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $0.00 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.3× (FDV $1.8k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — tf vs aj/SOL (score 42/100)

tf vs aj/SOL — verdict AVOID (score 42/100). Liquidity $1.4k, 24h volume $1.24, 1 buys / 0 sells, 1 unique traders, pool age 2m. Watch-outs: Liquidity: $1.4k (fail); Pool age: 2m (flag); Unique traders (24h): 1 (fail); Volume (24h): $1.24 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: GnyxzkqxgsFYJXfDTMsmvsM8ZTz93KvGgpxm9Epdpump · Pool: CT2CxSpkt35ZyuxFLxHDWmoZvxfjMthf7aEZcW3maLBo

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.4k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 1 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $1.24 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.3× (FDV $1.8k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — HANS/SOL (score 42/100)

HANS/SOL — verdict AVOID (score 42/100). Liquidity $1.4k, 24h volume $9.21, 2 buys / 0 sells, 1 unique traders, pool age 2m. Watch-outs: Liquidity: $1.4k (fail); Pool age: 2m (flag); Unique traders (24h): 1 (fail); Volume (24h): $9.21 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: AdVRnMBKeo8qJNmb8oZitjCv7p47fE9ry8JxMDL5pump · Pool: GyKnrDWC2emMGYWjhwFAtvziej4db8wEJPrCaYuB3vc2

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.4k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 2 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $9.21 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 2.5× (FDV $3.5k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — profit/SOL (score 42/100)

profit/SOL — verdict AVOID (score 42/100). Liquidity $1.4k, 24h volume $0.00, 1 buys / 0 sells, 1 unique traders, pool age 2m. Watch-outs: Liquidity: $1.4k (fail); Pool age: 2m (flag); Unique traders (24h): 1 (fail); Volume (24h): $0.00 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: Aw7qiSmSM6GtXL6q5wmgRy5iTF78bUw8jeZjajmfw5FV · Pool: 5VhwPxF8bKzrKztcYUEF5ZTaCgTj4GBdUXNnbfwUdWJJ

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.4k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 1 buys / 0 sells (no sells yet) | buys exist and there is no sell pressure to measure against | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $0.00 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.3× (FDV $1.8k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — song/SOL (score 42/100)

song/SOL — verdict AVOID (score 42/100). Liquidity $1.0k, 24h volume $89.63, 13 buys / 11 sells, 5 unique traders, pool age 2m. Watch-outs: Liquidity: $1.0k (fail); Pool age: 2m (flag); Unique traders (24h): 5 (fail); Volume (24h): $89.63 (fail). Passing: Buy/sell balance (24h), FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: 5C1uhZMMux4iyAWUQ5nStamwWcvpXKggt2M9RyxWpump · Pool: 4bmqcxZUfQnGeitGkZqWkyECPkE5gXARNqkx3nGdsrdF

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.0k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ✅ pass | 13 buys / 11 sells (ratio 1.18) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 5 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $89.63 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 2.5× (FDV $2.6k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — MON/SOL (score 33/100)

MON/SOL — verdict AVOID (score 33/100). Liquidity $1.8k, 24h volume $41.90, 2 buys / 3 sells, 2 unique traders, pool age 1m. Watch-outs: Liquidity: $1.8k (fail); Pool age: 1m (flag); Buy/sell balance (24h): 2 buys / 3 sells (ratio 0.67) (flag); Unique traders (24h): 2 (fail); Volume (24h): $41.90 (fail). Passing: FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: 2uTZabupnWUCRKSWTDJN2AY3kwgBSPGuRFR1CtrCpump · Pool: 9HrvD7x6EPxsCZ9DNqg8Tu5KGdvGuaMGexFbGAqumGNd

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.8k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ⚠️ flag | 2 buys / 3 sells (ratio 0.67) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 2 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $41.90 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.9× (FDV $3.5k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — beer/SOL (score 33/100)

beer/SOL — verdict AVOID (score 33/100). Liquidity $1.3k, 24h volume $86.15, 13 buys / 24 sells, 5 unique traders, pool age 2m. Watch-outs: Liquidity: $1.3k (fail); Pool age: 2m (flag); Buy/sell balance (24h): 13 buys / 24 sells (ratio 0.54) (flag); Unique traders (24h): 5 (fail); Volume (24h): $86.15 (fail). Passing: FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: 9CfURgpBAUozijyFV47nrp9dKnpCorkbW4292GGTpump · Pool: GutjZavuN2pV6un7nNyiJGwNyaz7j2kqpqJ66MoVmboL

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.3k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ⚠️ flag | 13 buys / 24 sells (ratio 0.54) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 5 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $86.15 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 2.5× (FDV $3.4k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — COON/SOL (score 33/100)

COON/SOL — verdict AVOID (score 33/100). Liquidity $1.1k, 24h volume $23.76, 2 buys / 4 sells, 2 unique traders, pool age 2m. Watch-outs: Liquidity: $1.1k (fail); Pool age: 2m (flag); Buy/sell balance (24h): 2 buys / 4 sells (ratio 0.50) (flag); Unique traders (24h): 2 (fail); Volume (24h): $23.76 (fail). Passing: FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: DidpgH1ZMTCoz3Lum1yrPeGaC6UEitQCPeR3qewhpump · Pool: BfvH4vxXEA5s3xvwjN6eL1Vstsa3HWL88ooNEQuBeGF2

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.1k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 2m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ⚠️ flag | 2 buys / 4 sells (ratio 0.50) | pass ≥ 0.8, flag ≥ 0.4, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 2 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $23.76 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.9× (FDV $2.1k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

## 🔴 AVOID — [invalid]/SOL (score 25/100)

[invalid]/SOL — verdict AVOID (score 25/100). Liquidity $1.4k, 24h volume $0.63, 0 buys / 1 sells, 1 unique traders, pool age 1m. Watch-outs: Liquidity: $1.4k (fail); Pool age: 1m (flag); Buy/sell balance (24h): 0 buys / 1 sells (fail); Unique traders (24h): 1 (fail); Volume (24h): $0.63 (fail). Passing: FDV / liquidity. Pool-level screen only — run with a higher --limit for the Solana mint-authority and holder-concentration checks. Mint: BBC9urgRY5HicAuPZjb1SdnzxqRKFuX1KLiuN7Fxpump · Pool: 7fvn2aKG7vvDJ7Wpn1usmgatrLZmteBC1tiDxiEystia

| Rule | Result | Figure | Detail | Source |
|---|---|---|---|---|
| Liquidity | ⛔ fail | $1.4k | pass ≥ $50.0k, flag ≥ $10.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Pool age | ⚠️ flag | 1m | younger than 1h — almost no trading history yet | CoinGecko GET /onchain/networks/solana/new_pools |
| Buy/sell balance (24h) | ⛔ fail | 0 buys / 1 sells | no buy pressure at all in 24h | CoinGecko GET /onchain/networks/solana/new_pools |
| Unique traders (24h) | ⛔ fail | 1 | pass ≥ 100, flag ≥ 25, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| Volume (24h) | ⛔ fail | $0.63 | pass ≥ $50.0k, flag ≥ $5.0k, fail below | CoinGecko GET /onchain/networks/solana/new_pools |
| FDV / liquidity | ✅ pass | 1.3× (FDV $1.8k) | pass ≤ 20×, flag ≤ 50×, fail above | CoinGecko GET /onchain/networks/solana/new_pools |
| Holder concentration (top 10) | — unavailable | n/a | deep check not run for this pool (outside --limit) | CoinGecko token /info |
| Mint authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |
| Freeze authority (Solana) | — unavailable | n/a | deep check not run for this pool (outside --limit) | Solana RPC getAccountInfo |

---
*Data provided by CoinGecko — https://www.coingecko.com. Not financial advice — a screening aid only.*