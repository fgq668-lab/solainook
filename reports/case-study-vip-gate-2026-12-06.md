# Verified Pump.fun Tick-Simulation Case Study: From `-12.96 SOL` to `+1.08 SOL` Using SolNook Pre-Trade Gate API (`319,397` Consecutive Unbiased Pools)

![SolNook Case Study Benchmark](case_study_benchmark.png)

**Observation Window**: `2026-11-28` (Dev Reputation Warmup) → **`2026-11-29` to `2026-12-02`** (4-Day In-Sample) → **`2026-12-03` to `2026-12-05`** (3-Day Strict Out-of-Sample)  
**Total Pools Scanned**: **`319,397`** consecutive live Pump.fun launches (100% survivor-bias-free)  
**Execution Assumptions**: `0.25 SOL` per trade, **`500ms`–`1,500ms` external API/SSE + tx confirmation delay**, live constant-product (`x * y = k`) buy & sell slippage from exact pool reserves, **`1%` Pump.fun fee per leg (`2%` round-trip)**, and **`0.002 SOL`** round-trip priority/Jito tip.  
**Reproducible Script (`s4_vip_fresh_gate_case_study.py`)**: Included in `solnook-quant-strategy-kit.zip` (`$9` Starter Pack / `$19/mo` Daily at **[https://sol.ainook.app/datasets#pricing](https://sol.ainook.app/datasets#pricing)**).

> **Disclaimer**: Strictly objective historical tick simulation for quantitative research and software engineering. Not financial advice. Past simulated performance does not guarantee future live trading results.

---

## 1. Why 18 of 19 Textbook Pump.fun Bot Strategies Lost Money

Using SolNook's 100% survivor-bias-free full tick archives (`.jsonl.gz`), we backtested **19 common Pump.fun bot strategies** strictly causally (zero lookahead, zero cherry-picking):
- Chasing `5s`–`20s` organic buyer breadth & volume momentum (10 variants): **All 10 lost money** (`-1.55%` to `-10.55%` net EV/trade).
- Buying "CTO / Community Takeover" bounces after early Dev dumps (3 variants): **All 3 lost money** (`-4.99%` to `-7.18%` net EV/trade, `-13.7` to `-50.8 SOL`).
- Buying `25` / `35` / `45 SOL` bonding-curve graduation breakouts (3 variants): **All 3 lost money** (`-4.06%` to `-6.87%` net EV/trade).
- Following prior graduated Devs blindly: **Lost `-78.1 SOL`** across 4,310 trades (`-7.25%` EV/trade).
- **Blindly sniping every VIP-tweet Pump.fun coin** (`@elonmusk`, `@toly`, `@Polymarket`, etc. without SolNook's anti-rug gate): **Lost `-12.964 SOL` across `800` trades (`-6.48%` EV/trade)**.

---

## 2. Step-by-Step: How 4 Lines of SolNook Pre-Trade Gate Flipped EV From `-12.96 SOL` to `+1.08 SOL`

### Step 1 — Subscribe to Real-Time VIP Tweet Launches (SSE)
Connect to SolNook's filtered 1-to-N SSE stream:
```bash
curl -N -H "X-API-Key: snk_your_key" "https://sol.ainook.app/api/v1/stream?vip6=true&exclude_serial_dump_dev=true"
```

### Step 2 — Run the `<10ms` Pre-Trade Gate Check (`GET /api/v1/gate/{mint}`)
Before entering (`T + 2s` + `500ms`–`1,500ms` execution latency), require 4 objective checks:
1. **Verified Fresh Tweet (`tweet_status in ["FRESH", "VIP6_LIVE"]`, Snowflake `age <= 60s`)** — eliminates `~34.9%` recycled/fake catalyst tweets.
2. **Low Block-0 Bundling (`s0_bundle_share_pct <= 30%`)** — avoids insider slot-0 traps.
3. **Clean Causal Dev History (`dev_dump_60s_rate_pct <= 40%` for repeat creators)** — blocks industrial `<60s` serial-rug factories.
4. **Organic Confirmation (`>= 3` early buyers & `0` dev sells before entry)**.

### Step 3 — Apply Simple Textbook Risk Rules
- Hard stop-loss `-25%`, trailing take-profit (`18%` pullback once `>= +18%`), immediate exit on `is_dev_sell`, max hold `120s` (all exits also charged `500ms`–`1,500ms` latency + `x*y=k` slippage + `1%` fee + `0.002 SOL` tip).

### Step 4 — Verified Ablation Results (IS vs Strict Out-of-Sample)

| Strategy Configuration (`0.25 SOL`/trade, `500ms` latency) | In-Sample (`11-29`~`12-02`) | Out-of-Sample (`12-03`~`12-05`) | 7-Day Net PnL | Net EV / Trade |
| :--- | :--- | :--- | ---: | ---: |
| **Blind VIP Sniper (No SolNook Gate)** | `478` trades · `-6.503 SOL` (`-5.44%`) | `322` trades · `-6.461 SOL` (`-8.03%`) | **`-12.964 SOL`** | `-6.48%` |
| **With SolNook Gate (`bundle<=30%`, `dev<=40%`)** | `54` trades · **`+0.007 SOL`** (`+0.05%`) | `17` trades · **`+1.076 SOL`** (**`PF 4.13`**) | **`+1.083 SOL`** | **`+6.10%`** |
| **Strict SolNook Gate (`bundle<=15%`, `dev<=20%`)** | `51` trades · **`+0.306 SOL`** | `13` trades · **`+0.334 SOL`** | **`+0.640 SOL`** | **`+4.00%`** |

Filtering out **91% of junk launches** (`800` → `71` trades) produced a **`+14.05 SOL` net swing**!

---

## 3. Ruthless Robustness Stress Tests (All 9 Latency × Size Cells Positive)

Even if you do **not** run sub-50ms private Shred infrastructure and instead consume SolNook over standard HTTP SSE + RPC (`1,000ms`–`1,500ms` total latency), every single tested cell remained net profitable:

| Execution Latency | `0.10 SOL` / Trade | `0.25 SOL` / Trade | `0.50 SOL` / Trade |
| :--- | ---: | ---: | ---: |
| **`500 ms`** (`71` trades) | `+0.393 SOL` (`+5.54%`) | **`+1.083 SOL` (`+6.10%`)** | `+1.939 SOL` (`+5.46%`) |
| **`1,000 ms`** (`67` trades) | `+0.423 SOL` (`+6.32%`) | **`+1.154 SOL` (`+6.89%`)** | `+2.098 SOL` (`+6.26%`) |
| **`1,500 ms`** (`67` trades) | `+0.308 SOL` (`+4.60%`) | **`+0.869 SOL` (`+5.19%`)** | `+1.533 SOL` (`+4.58%`) |

- **Top-1 Outlier Removal Check**: Removing the single largest trade (`$BITCOIN`, `+0.831 SOL`) still leaves **`+0.253 SOL` net profit** across the remaining 70 trades.

---

## 4. Verifiable On-Chain Trade Log (Top Winners & Worst Losses — Zero Cherry-Picking)

### Top 8 Simulated Winners (`0.25 SOL`, `500ms`)
| Date (Split) | Token | Mint (SolNook X-Ray) | VIP Author | Tweet Age | S0 Bundle | Peak | Net Return | Net PnL |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `2026-12-03` `[OOS]` | `$BITCOIN` | [`2DgufBtB..pump`](https://sol.ainook.app/token/2DgufBtBXtDs3YkoFfvodGbHWMKgHMFSNyk8nYzEpump) | `@toly` | `15.4s` | `20.3%` | `4.38x` | **`+333.1%`** | `+0.8308 SOL` |
| `2026-12-03` `[OOS]` | `$007` | [`4cvxh9kJ..pump`](https://sol.ainook.app/token/4cvxh9kJkRKArdtBojFUpQK1gzS5DTp37xVYkxwGpump) | `@toly` | `14.0s` | `11.4%` | `3.69x` | **`+229.2%`** | `+0.5709 SOL` |
| `2026-11-29` `[IS]` | `$Bōlz` | [`2hHbmRWg..pump`](https://sol.ainook.app/token/2hHbmRWgm85DYdaEwPwmVaZhT9X4rwR31mV8iDyapump) | `@elonmusk` | `59.1s` | `12.1%` | `2.66x` | **`+136.7%`** | `+0.3397 SOL` |
| `2026-11-29` `[IS]` | `$RSA` | [`CxrUGDCP..pump`](https://sol.ainook.app/token/CxrUGDCPR1qj5hdsHUcB1E2BT3eGpRJAzYsvzbtJpump) | `@Polymarket` | `47.6s` | `9.5%` | `2.46x` | **`+129.3%`** | `+0.3213 SOL` |
| `2026-11-29` `[IS]` | `$BigCat` | [`F5Ddy9Cf..pump`](https://sol.ainook.app/token/F5Ddy9CfYdiqnnR8KHWxBtAPRUjuFGmAyzUWTZ9Hpump) | `@elonmusk` | `22.1s` | `3.2%` | `2.14x` | **`+92.7%`** | `+0.2298 SOL` |
| `2026-12-01` `[IS]` | `$DOOMER` | [`2CZpCriA..pump`](https://sol.ainook.app/token/2CZpCriAzHRRXQGnHorPuwubVAYqrQwPdCFSwkRrpump) | `@elonmusk` | `11.2s` | `13.0%` | `2.13x` | **`+88.7%`** | `+0.2197 SOL` |
| `2026-11-30` `[IS]` | `$HODL` | [`H47hg7si..pump`](https://sol.ainook.app/token/H47hg7sitV65NhXPLb9C5oXTbfjBDf7ySrKwgcbwpump) | `@toly` | `9.7s` | `9.3%` | `1.49x` | **`+47.4%`** | `+0.1165 SOL` |
| `2026-11-29` `[IS]` | `$Harry` | [`7c7HyW3u..pump`](https://sol.ainook.app/token/7c7HyW3u9U9JABKZNNtdo96g3ac6g7TcnjdmwqHZpump) | `@elonmusk` | `10.2s` | `3.3%` | `1.45x` | **`+43.2%`** | `+0.1060 SOL` |

### Worst 5 Simulated Losses (Full Transparency — Rapid Rug Slippage Happens!)
| Date (Split) | Token | Mint (SolNook X-Ray) | VIP Author | Tweet Age | S0 Bundle | Exit Trigger | Net Return | Net PnL |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | ---: | ---: |
| `2026-11-29` `[IS]` | `$RSA-2048` | [`B6skhbjq..pump`](https://sol.ainook.app/token/B6skhbjqN7um2VKtcKDDjSJ9wFpZKNopNqSZJQvKpump) | `@Polymarket` | `17.3s` | `5.9%` | `DEV_SELL` | `-66.1%` | `-0.1673 SOL` |
| `2026-12-01` `[IS]` | `$win` | [`HQ8CNAii..pump`](https://sol.ainook.app/token/HQ8CNAii5KyjFVn2Fo9pmuB22UxH4Uny2KyqZrKTpump) | `@a1lon9` | `11.1s` | `2.7%` | `TRAIL_TP` | `-67.7%` | `-0.1712 SOL` |
| `2026-11-29` `[IS]` | `$RSA` | [`28wfcUhd..pump`](https://sol.ainook.app/token/28wfcUhdKcSgCsFB2kZUztFySJzkyG8Efwwz8LeRpump) | `@Polymarket` | `35.7s` | `7.0%` | `TRAIL_TP` | `-67.9%` | `-0.1717 SOL` |
| `2026-12-02` `[IS]` | `$MAPLE` | [`BCCZuuP1..pump`](https://sol.ainook.app/token/BCCZuuP1xHZpCJTxxte47J4rDPJtTxq6gs1zQjwMpump) | `@grok` | `18.3s` | `17.3%` | `SL` | `-69.5%` | `-0.1757 SOL` |
| `2026-11-29` `[IS]` | `$Ani` | [`J91Jwrxp..pump`](https://sol.ainook.app/token/J91JwrxpckZR2UHT7QiVrdi1coM6mcbFqTjw5Soqpump) | `@elonmusk` | `20.7s` | `4.8%` | `SL` | `-70.7%` | `-0.1788 SOL` |

---

## 5. Reproduce This Case Study Yourself in 3 Minutes

1. **Try free in browser (zero install)**: [https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer](https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer)
2. **Download free 7-day sample on Hugging Face**: [https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks](https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks)
3. **Unlock full 7-day `.jsonl.gz` + `.parquet` archives (`300k+` pools) + `s4_vip_fresh_gate_case_study.py` (`$9` One-Time Starter Pack)**: [https://sol.ainook.app/datasets#pricing](https://sol.ainook.app/datasets#pricing)
4. **Run locally**:
   ```bash
   python3 strategies/s4_vip_fresh_gate_case_study.py --mode backtest --input 2026-11-28.jsonl.gz 2026-12-03.jsonl.gz
   SOLNOOK_API_KEY=snk_your_key python3 strategies/s4_vip_fresh_gate_case_study.py --mode live
   ```
