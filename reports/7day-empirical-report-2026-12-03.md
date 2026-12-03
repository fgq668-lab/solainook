# 7 Days of 100% Survivor-Bias-Free Pump.fun On-Chain Telemetry (260,968 Pools)

**Observation Window**: `2026-11-26 00:00 UTC` — `2026-12-02 23:59 UTC` (7 full UTC days)  
**Data Source**: Live Frankfurt dual **Shred + Yellowstone** recording by **SolNook** (`https://sol.ainook.app/datasets`)  
**Free Reproducible 7-Day Sample (3,500 rows, 38 cols)**: `https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks`  
**Interactive Browser Backtest Explorer**: `https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer`  
**Public Telemetry & Code**: `https://github.com/fgq668-lab/solainook`

---

## Executive Summary (Full 7-Day Census: `260,968` Pools · `48,058` Dev Wallets)

Most public Solana memecoin datasets suffer from severe **survivor bias** (omitting zero-volume dead pools and instant rugs) and retroactive block scraping (losing launch-moment network latency and tweet provenance). Over 7 uninterrupted days, SolNook recorded **every single Pump.fun pool creation**:

| Metric | 7-Day Full Census (`N = 260,968`) | Share / Rate |
| :--- | ---: | ---: |
| **Total Pools Recorded** | **260,968** | 100.00% |
| **Regular SOL Pools** | 227,001 | 86.98% |
| **CreateV2 Non-SOL Multi-Asset Pools** (`SPCXxc`, `USDC`, `NVDAx`, etc.) | **33,967** | **13.02%** |
| **Dev Dumped Within `<60s`** | **137,085** | **52.53%** |
| **Heavy Block-0 Bundled Launches** (`s0_buys >= 4` or `bundle >= 35%`) | **76,387** | **29.27%** |
| **Instant Dead Pools** (`<= 1` swap / zero follow-through) | **41,551** | **15.92%** |
| **Graduated Pools (Bonding Curve Completed)** | **443** | **0.17%** (~1 in 589) |
| **Pools With Linked Tweet at Launch** | 34,666 | 13.28% |
| — Verified Fresh Tweets (`Snowflake age <= 60s`) | 22,577 | 65.13% of tweeted |
| — **Recycled / Stale Tweets (Fake Catalysts)** | **12,089** | **34.87% of tweeted** |
| **Distinct Creator Wallets Indexed** | **48,058** | — |

---

## 1. Daily Volume & Archive Footprint (7 Full Days)

| UTC Date | Total Pools | SOL Pools | Non-SOL CreateV2 | Dev `<60s` Dump | Block-0 Bundled | Graduated | Dead Pools | Full Parquet |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2026-11-26` | 24,195 | 19,847 | 4,348 (18.0%) | 12,448 (51.4%) | 7,775 (32.1%) | 71 (0.29%) | 5,129 | 4.61 MB |
| `2026-11-27` | 38,821 | 33,847 | 4,974 (12.8%) | 20,571 (53.0%) | 11,231 (28.9%) | 72 (0.19%) | 6,034 | 7.37 MB |
| `2026-11-28` | 37,583 | 32,707 | 4,876 (13.0%) | 20,059 (53.4%) | 10,318 (27.5%) | 82 (0.22%) | 5,032 | 7.14 MB |
| `2026-11-29` | 35,883 | 31,832 | 4,051 (11.3%) | 18,364 (51.2%) | 10,208 (28.4%) | 52 (0.14%) | 5,617 | 6.80 MB |
| `2026-11-30` | 40,939 | 34,755 | 6,184 (15.1%) | 21,198 (51.8%) | 12,890 (31.5%) | 62 (0.15%) | 6,709 | 7.85 MB |
| `2026-12-01` | 42,871 | 37,981 | 4,890 (11.4%) | 22,660 (52.9%) | 12,847 (30.0%) | 58 (0.14%) | 7,164 | 8.11 MB |
| `2026-12-02` | 40,676 | 36,032 | 4,644 (11.4%) | 21,785 (53.6%) | 11,118 (27.3%) | 46 (0.11%) | 5,866 | 7.68 MB |
| **7-Day Total** | **260,968** | **227,001** | **33,967 (13.0%)** | **137,085 (52.5%)** | **76,387 (29.3%)** | **443 (0.17%)** | **41,551** | **49.56 MB** |

*(Archived Apache Parquet totals `260,960` pools across 7 daily files; 8 boundary-tick pools rolled across midnight UTC.)*

---

## 2. Industrial-Scale Serial Rug Factories (`48,058` Dev Wallets)

Across 7 days, **8,387 wallets** launched `>= 3` pools, **3,197 wallets** launched `>= 10` pools, and **1,035 high-frequency wallets** launched `>= 10` pools while dumping `<60s` on **`>= 80%`** of their launches.

Top 10 high-frequency `<60s` fast-exit creator wallets observed during `2026-11-26` to `2026-12-02`:

| Creator Wallet | 7d Launches | Sold `<60s` | `<60s` Rate | Avg Time to First Sell | Block-0 Bundled | Graduated |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `bwamJz..fSXa` | **2,735** | 2,686 | **98.2%** | **3.49 s** | 133 | 5 |
| `GdTf8W..95Ws` | **2,504** | 2,310 | **92.3%** | 13.71 s | 65 | **0** |
| `CSnQ1S..tbe5` | 1,179 | 983 | 83.4% | 17.82 s | 22 | 1 |
| `bVXSGL..Y28R` | 995 | 927 | **93.2%** | 10.59 s | 13 | **0** |
| `13XfHN..rZ8N` | 1,434 | 926 | 64.6% | 18.02 s | 19 | **0** |
| `AqVTg9..wXLF` | 1,156 | 888 | 76.8% | 18.68 s | 15 | **0** |
| `446fLN..cyqa` | 871 | 854 | **98.0%** | 8.65 s | 3 | 3 |
| `GQAYMx..VNvR` | 818 | 768 | **93.9%** | 8.52 s | 15 | **0** |
| `5FqUo9..y17z` | 710 | 696 | **98.0%** | **5.10 s** | **640 (90.1%)** | **0** |
| `dtrzJP..edXy` | 701 | 691 | **98.6%** | **1.57 s** | 24 | 7 |

**Takeaway for Bot Builders**: Checking `dev_dump_60s_rate_pct` before submitting a buy via `GET /api/v1/gate/{mint}` eliminates thousands of automated sub-10-second rug factories in `<10ms`.

---

## 3. Why Naive Zero-Slippage Backtests Lie (Reproducible on Free 3,500-Row HF Sample)

The free 7-day Hugging Face sample (`3,500` stratified rows = `500/day`) lets any researcher reproduce constant-product (`x * y = k`) execution costs directly in DuckDB:
- **Live Shred Detection**: `85.0%` detected via Shred before Yellowstone (`p50 = 3.0 ms`, `p90 = 7.0 ms`, `p99 = 24.0 ms`).
- **Execution Simulation** (`$100` position, `1%` Pump.fun fee per leg, constant-product slippage `pos / (depth + pos)`, `$0.20` priority/Jito tip):

| Strategy Bucket (Free 3,500-Row Sample) | Pools (`n`) | Dev `<60s` Dump | Avg Block-0 Bundle | Graduated | Gross `avgEndX` | Net Slippage-Adjusted EV / `$100` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Blind Buy (All Sample)** | 3,500 | 56.0% | 24.7% | 0.26% | `1.00x` *(illusion!)* | **`-$8.04`** |
| **High Risk (`risk_score >= 70`)** | 978 | **92.4%** | **52.5%** | 0.20% | `0.95x` | **`-$11.96`** |
| **SolNook `clean_launch = true`** | 154 | **0.0%** | **2.5%** | **0.65%** *(2.5×)* | `1.04x` | **`-$2.88`** |
| **Strict Anti-Rug (`risk <= 30`, `bundle <= 25%`, `dev_dump <= 40%`)** | 497 | **0.0%** | **1.1%** | 0.20% | **`1.06x`** | **`-$2.03`** *(75% loss reduction)* |

**Key Lesson**: A zero-slippage backtest makes blind buying look breakeven (`1.00x`). Realistic constant-product slippage + 2% round-trip fees turn it into `-8.04%` per trade. Filtering out high-risk bundles & repeat dumpers cuts expected execution drag by **75%** and boosts graduation odds **2.5×** — before even adding exit timing or momentum alpha.

---

## 4. CreateV2 Non-SOL Multi-Asset Pools (`13.02%` of All Launches)

`33,967` pools launched against non-SOL quote mints over the 7-day window — a segment routinely dropped or mispriced by legacy SOL-only Pump.fun parsers:
- Top Non-SOL quotes: `SPCXxc` (`4,007`), `pumpCm` (`3,074`), `USDC` (`2,441`), `3NZ9JM` (`1,390`), `NVDAx` (`1,153`).

---

## Reproduce & Access Full 7-Day Archives (`260,960` Pools)

- **Free Interactive Explorer (Zero Install, Drag & Drop Local Parquet)**: `https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer`
- **Free 7-Day Sample on Hugging Face (`3,500` rows)**: `https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks`
- **Full 7-Day Unbiased Parquet + Tick `.jsonl.gz` + Slippage Backtest Strategy Kit (`$9` One-Time Starter Pack)**: `https://sol.ainook.app/datasets#pricing`
- **Live `<10ms` Pre-Trade Gate API, SSE Stream & Remote MCP (`app.ainook/solnook`)**: `https://sol.ainook.app/developers`

*Disclaimer: Strictly objective on-chain Solana telemetry for quantitative research and software engineering. Not financial advice.*
