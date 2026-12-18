# What Actually Happens on Pump.fun in the First 200ms — An Empirical Latency Study of 359,908 Consecutive Launches

**Dataset**: 7 consecutive complete UTC archive days (`2026-12-11` → `2026-12-17`) · **359,908 unique Pump.fun launches** (`0` duplicate mints, `0` out-of-order swap pools) · **11,351,990 millisecond-timestamped swaps** (`596,386` same-millisecond swaps) · **954,910 total launches** across SolNook's 22-day live archive.
**Vantage**: Single-vantage Frankfurt collector running Solana ShredStream + Yellowstone gRPC side by side.
**Audit Source & Reproducibility**: Full verified aggregates are published in [`audit_7d_20261211_20261217.json`](audit_7d_20261211_20261217.json). Reproduce the latency-cutoff, Shred lead, and metadata-race metrics on any single archive file (free daily sample or full UTC archive day) with zero external dependencies using [`latency_replay.py`](latency_replay.py) (note: multi-day 7-day sums, S0→S1 SOL sub-group splits, and cumulative metadata readiness buckets require aggregating across the 7 daily files).

```bash
# Run your bot's exact latency (e.g. 237ms) on the free 500-row curated daily sample:
curl -sO https://raw.githubusercontent.com/fgq668-lab/solainook/main/examples/latency_replay.py
python3 latency_replay.py --sample --latency 237
```

> **Want to replay the exact same script on a full, uncurated UTC archive day (45,960–67,460 launches/day across this 7-day study)?**
> Get the latest complete UTC archive day for **`$2`** (SOL or USDC, no wallet connect, instant download): [https://sol.ainook.app/day-pass?utm_source=github](https://sol.ainook.app/day-pass?utm_source=github)

---

## Executive Summary (5 Empirical Findings)

1. **The ShredStream Latency Trap (`139.5x` Mean Distortion)**: Across **294,094** Shred-matched launches (`81.71%` coverage), ShredStream leads Yellowstone gRPC by a median (`P50`) of **`3 ms`** (`P90 = 10 ms`, `P95 = 12 ms`, `P99 = 31 ms`) and a trimmed `0–1000 ms` mean of **`5.261 ms`** (`n = 293,251`). Yet just **`843` unexplained extreme lead observations `>1s` (`0.29%`)** inflate the raw arithmetic mean to **`733.663 ms`** — a **139.5x** distortion.
2. **At `200 ms`, the Early Book Has Already Moved**: Across all **359,908** launches, by `200 ms` after launch detection **`23.38%`** (`84,134`) already have at least one swap, **`11.59%`** have crossed Slot 0, **`16.41%`** have already moved `abs(ΔP) >= 1%` (**`58,373` up vs `703` down — an 83:1 early upward skew**), and **`0.79%`** already show a creator sell.
3. **From Slot 0 to Slot 1, `54.78%` of SOL Pools With Slot-0 Buys Changed Price**: Among the **`52,305`** regular SOL pools with Slot-0 buy activity, **`54.78%`** (`28,652`) changed price by Slot 1.
4. **Waiting from `200 ms` to `800 ms` Flips Risk Sharply**: Active pools double (`23.38%` → `51.16%`), Slot-0 crossings nearly quadruple (`11.59%` → `45.88%`), `>=1%` downward moves jump **11.8x** (`703` → `8,307`), and observed creator exits more than triple (`0.79%` → `2.71%`).
5. **The Metadata vs. Creator-Sell Race (~33s Capture Horizon)**: Among **`43,425`** completed metadata fetches (`12.07%` of launches; observed `MetaRes.ReadyMs` range `1–456 ms`, `P50 = 202 ms`, `P95 = 377 ms`) and **`183,600`** launches with an observed creator sell within the recorded launch window (~33s archive capture horizon, capped at `<=60s` by the analysis), **`26,976`** launches had both events recorded. In **`1,863` (`6.91%`)** of those launches, a creator sell was observed strictly **before** metadata became available at this collector (`4` launches tied at the exact same millisecond; `25,109` or `93.08%` had metadata ready strictly before the creator sell).

---

## 1. The Latency Tax Curve (`0 ms → 3,000 ms`)

![The Latency Tax: What Changes While Your Solana Bot Waits](../reports/chart_1_latency_tax.png)

*Table 1: Observed on-chain state at each millisecond cutoff across `359,908` consecutive Pump.fun launches (`2026-12-11` → `2026-12-17` UTC). All percentages use `359,908` as denominator unless marked `(active)`. `Gap P50 (from create)` measures `first_after_ms - (last_before_ms or 0)` across pools with a post-cutoff swap; see Section 1.1 for the 200ms breakdown separating post-cutoff wait (`first_after_ms - cutoff`) from paired-observation gaps.*

| Latency Cutoff | Active Pools (`>=1` swap) | Crossed Slot 0 | Creator Sold `<= t` | `abs(ΔP) >= 1%` (all) | `abs(ΔP) >= 5%` (all) | `Up >=1%` vs `Down >=1%` | Active Median `abs(ΔP)` | Gap P50 (from create) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **0 ms** | 7.56% (27,204) | 0.00% | 0.36% | 6.72% | 6.15% | 24,179 vs 0 | 14.59% | 575 ms |
| **25 ms** | 12.31% (44,305) | 0.25% | 0.43% | 10.88% | 9.83% | 39,159 vs 10 | 21.19% | 608 ms |
| **50 ms** | 15.59% (56,123) | 1.24% | 0.45% | 13.03% | 11.04% | 46,806 vs 74 | 17.51% | 642 ms |
| **100 ms** | 19.08% (68,673) | 4.10% | 0.53% | 14.79% | 12.00% | 52,944 vs 274 | 12.41% | 697 ms |
| **200 ms** | **23.38% (84,134)** | **11.59%** | **0.79%** | **16.41%** | **12.93%** | **58,373 vs 703** | **7.23%** | **790 ms** |
| **400 ms** | 30.87% (111,106) | 22.76% | 1.53% | 18.19% | 13.80% | 63,208 vs 2,253 | 2.56% | 932 ms |
| **800 ms** | **51.16% (184,119)** | **45.88%** | **2.71%** | **21.85%** | **15.05%** | **70,337 vs 8,307** | **0.48%** | **1,294 ms** |
| **1,500 ms** | 63.86% (229,829) | 60.30% | 5.12% | 24.93% | 16.27% | 74,425 vs 15,289 | 0.38% | 1,650 ms |
| **3,000 ms** | 74.31% (267,440) | 72.19% | 11.26% | 29.54% | 18.52% | 78,661 vs 27,668 | 0.46% | 1,748 ms |

### 1.1 Dissecting the `200 ms` Gap Metric (Wait Time vs. Paired Gap)
Because mixing pools with and without a pre-cutoff swap can blur gap timing, we decomposed the `200 ms` cutoff (`n = 302,946` pools with a post-cutoff swap):
- **Post-cutoff wait (`first_after_ms - 200 ms`, `n = 302,946`)**: `P50 = 606 ms`, `P90 = 4,222 ms`
- **Paired observation gap (`first_after_ms - last_before_ms`, pools with swaps both before & after `200 ms`, `n = 80,787`)**: `P50 = 448 ms`, `P90 = 2,651 ms`
- **Gap from create baseline (`first_after_ms - (last_before_ms or 0)`, `n = 302,946`)**: `P50 = 790 ms`, `P90 = 4,414 ms`

### Why does active median `abs(ΔP)` drop from `21.19%` (25ms) to `0.48%` (800ms)?
The active cohort expanded from `44,305` launches at `25 ms` to `184,119` at `800 ms`. Its median absolute price change fell from `21.19%` to `0.48%`. Both changing cohort composition and subsequent price movements may contribute; these aggregates alone cannot distinguish their effects or identify trader types.

---

## 2. The ShredStream Latency Trap (`3 ms` Median vs. `733 ms` Mean)

![The ShredStream Latency Trap](../reports/chart_2_shred_trap.png)

Out of `359,908` launches, **`294,094` (`81.71%`)** were matched across both ShredStream and Yellowstone gRPC (`0` negative lead records).

*Table 2a: Overall ShredStream lead distribution (`n = 294,094` matched pools).*

| Metric | All Matched (`n = 294,094`) | Trimmed `0–1,000 ms` (`n = 293,251`, `99.71%`) |
| :--- | ---: | ---: |
| **P10 / P25** | 1 ms / 2 ms | 1 ms / 2 ms |
| **Median (P50)** | **3 ms** | **3 ms** |
| **P75 / P90** | 6 ms / 10 ms | 6 ms / 9 ms |
| **P95 / P99** | **12 ms / 31 ms** | **12 ms / 25 ms** |
| **Arithmetic Mean** | **733.663 ms** | **5.261 ms** |
| **Max Observed** | 40,096,726 ms | 1,000 ms |

*Table 2b: Quote-type breakdown (raw matched pools, unfiltered).*

| Cohort | Matched Pools (`n`) | P50 | P95 | P99 |
| :--- | ---: | ---: | ---: | ---: |
| **Regular SOL Pools** | 264,251 | 3 ms | 12 ms | 32 ms |
| **CreateV2 Non-SOL Pools** | 29,843 | 3 ms | 12 ms | 25 ms |

**Takeaway**: `843` unexplained extreme lead observations `>1s` (`0.29%` of matched records) inflate the arithmetic mean by **139.5x**. Any RPC or ShredStream benchmark that reports average lead time instead of `P50 / P90 / P95 / P99` can overstate real-world speed advantages by two orders of magnitude.

---

## 3. The Metadata vs. Creator-Sell Race (~33s Capture Horizon)

![The Metadata vs. Creator-Sell Race](../reports/chart_3_metadata_race.png)

- **Metadata readiness (`MetaRes.ReadyMs`)**: `43,425` completed fetches (`12.07%` of all launches; incomplete/unavailable `Done=false` fetches excluded). Among completed fetches, observed metadata readiness ranged from `1` to `456 ms` (`P10 = 63 ms`, `P25 = 126 ms`, **`P50 = 202 ms`**, `P75 = 276 ms`, `P90 = 341 ms`, **`P95 = 377 ms`**, `P99 = 430 ms`). Only **`13.54%`** are ready by `100 ms` and **`49.78%`** by `200 ms`.
- **Creator first sell timing**: Creator first sell observed within the recorded launch window (approximately **33 seconds** in this archive — `max_swap_rel_ms = 33,323 ms`, `max_dev_first_sell_ms = 33,043 ms`, capped at `<=60s` by the analysis). Across `183,600` launches with a recorded creator sell: `P10 = 1,496 ms`, `P25 = 3,345 ms`, **`P50 = 8,159 ms`**, `P75 = 16,728 ms`, `P90 = 24,923 ms`, `P95 = 28,851 ms`. Later creator sales may be unobserved; absence of a recorded sale does not establish that the creator held for 60 seconds.
- **Head-to-head race (`n = 26,976` launches with both metadata resolved and a recorded creator sell)**:
  - Creator sell observed **strictly before** metadata became available at this collector (`dev < meta`): **`1,863` (`6.91%`)**
  - Exact same-millisecond tie (`dev == meta`): **`4` (`0.01%`)**
  - Metadata ready **strictly before** observed creator sell (`meta < dev`): **`25,109` (`93.08%`)**
  - Metadata ready **at or before** observed creator sell (`meta <= dev`): **`25,113` (`93.09%`)**

---

## 4. Apples-to-Apples Proof: Why Free 500-Row Samples Distort Latency Backtests

To isolate curated-sample bias without mixing dates or cutoffs, we ran the exact same analysis on the **`2026-12-17` curated 500-row public sample** (`latest-sample.jsonl.gz`, SHA-256 `26e33cf1734c2d10f91d8fc82824175d46f812198bee44150c0bf24a3e9fc594`) versus the **full `2026-12-17` UTC archive** (`52,463` launches), holding date, quote filter (`ALL`), and cutoffs (`200 ms` and `237 ms`) strictly identical:

| Metric (`2026-12-17`, `ALL`) | Free 500-Row Curated Sample (`n = 500`) | Full `2026-12-17` Archive (`n = 52,463`) | 7-Day Background (`n = 359,908`) | Same-Day Distortion |
| :--- | ---: | ---: | ---: | ---: |
| Non-SOL CreateV2 share | 25.80% (`129/500`) | 9.32% (`4,892/52,463`) | 10.25% (`36,880/359,908`) | **2.77x** |
| Active pools `<= 237 ms` | 31.80% (`159/500`) | 23.56% (`12,360/52,463`) | — | **1.35x** |
| Creator sold `<= 237 ms` | **9.40%** (`47/500`) | **0.91%** (`478/52,463`) | — | **10.3x** |
| Creator sold `<= 200 ms` | **9.40%** (`47/500`) | **0.82%** (`432/52,463`) | **0.79%** | **11.4x** |
| Creator sold `<` metadata ready | **41.59%** (`47/113`) | **7.31%** (`307/4,198`) | **6.91%** (`1,863/26,976`) | **5.7x** |

Use the free 500-row sample to verify schema and test `latency_replay.py` locally; use a complete uncurated UTC archive day before calibrating real production thresholds.

---

## 5. Methodology, Audit Scope & Scientific Boundaries

- **7-day daily launch counts**: `2026-12-11` (`48,038`), `2026-12-12` (`49,031`), `2026-12-13` (`45,960`), `2026-12-14` (`47,701`), `2026-12-15` (`67,460`), `2026-12-16` (`49,255`), `2026-12-17` (`52,463`). Total: `359,908` (`323,028` SOL, `36,880` Non-SOL; `306,293` pools with swaps = `85.10%`).
- **Single-vantage clock**: All millisecond timestamps (`RelMs`, `ShredLeadMs`, `MetaRes.ReadyMs`) are measured from SolNook's Frankfurt observation host. Bots running in US-East, Tokyo, or co-located validator racks will observe different propagation delays.
- **Observed state != guaranteed fill price**: `latency_replay.py` measures observed on-chain state before and after each cutoff. It does not model Jito tip auctions, priority-fee competition, sandwiching, failed transactions, or your own trade's price impact.
- **Creator-wallet lower bound & ~33s capture horizon**: `IsDevSell` tracks sells by the pool's recorded creator wallet within the ~33-second launch capture window (`max_swap_rel_ms = 33,323 ms`). It does not link side wallets, funded snipers, or sells occurring after capture closes.
- **Metadata fetch boundary**: `MetaRes.ReadyMs` reflects completed metadata fetches observed between `1` and `456 ms` (incomplete/unavailable `Done=false` fetches are excluded).

---

## Reproduce on Your Own Bot Latency (Zero Dependencies)

```bash
# 1. Free 500-row curated daily sample (verify script + schema in 5 seconds):
curl -sO https://raw.githubusercontent.com/fgq668-lab/solainook/main/examples/latency_replay.py
python3 latency_replay.py --sample --latency 237

# 2. Same script on the latest full uncurated UTC archive day ($2 · SOL or USDC · no wallet connect):
#    Download at: https://sol.ainook.app/day-pass?utm_source=github
python3 latency_replay.py day.jsonl.gz --latencies 0,25,50,100,200,400,800,1500,3000 --json replay.json
```

- **Run in Google Colab (1-click, no install)**: [latency_replay.ipynb](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/latency_replay.ipynb)
- **Raw verified 7-day audit JSON**: [audit_7d_20261211_20261217.json](audit_7d_20261211_20261217.json)
- **Unit tests**: [test_latency_replay.py](test_latency_replay.py)
- **Download Latest Full UTC Archive Day (`$2`)**: [https://sol.ainook.app/day-pass?utm_source=github](https://sol.ainook.app/day-pass?utm_source=github)
