# SolNook · Pump.fun launch data for developers

**[152 live trades and 70 reverts](https://sol.ainook.app/research/152-fills?utm_source=github_fills)** · One day accounted for 91.7% of the net gain in our short, mixed-version trading record before infrastructure costs. Review your own fills locally with the free Python script. [Source](examples/review_fills.py)

[Check 10 recent mints and export CSV for free](https://sol.ainook.app/?utm_source=github#check)
**Can a 500-row sample answer your question?** On Dec 12, non-SOL launches accounted for 29.00% of the sample and 10.52% of the daily report.

[Reproduce the comparison](examples/sample-study.md) · [Run in Colab](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/check_sample.ipynb) · [Test your own rule on the latest archived day for $2](https://sol.ainook.app/datasets?utm_source=github_case#pricing)

## SolNook Latency Lab — What Happens on Pump.fun While Your Bot Waits?

Empirical audit of **359,908 consecutive Pump.fun launches** (`11,351,990` millisecond swaps, Dec 11–17, 2026 UTC, Frankfurt ShredStream + Yellowstone gRPC telemetry):

- **ShredStream Latency Trap (`n = 294,094`)**: Median lead is **`3 ms`** (`P95 = 12 ms`, `P99 = 31 ms`, `<=1s` trimmed mean **`5.26 ms`**), while just `843` extreme records `>1s` (`0.29%`) inflate the raw mean to **`733.66 ms` (`139.5x`)**.
- **At `200 ms`**: **`23.38%`** (`84,134`) already have `>=1` swap, **`16.41%`** moved `>=1%` (**`58,373` up vs `703` down = 83:1**), **`11.59%`** crossed Slot 0. Among `52,305` SOL pools with Slot-0 buys, **`54.78%`** changed price by Slot 1.
- **Metadata vs. Creator-Sell Race (~33s capture horizon)**: Completed metadata fetches (`n = 43,425`) have `P50 = 202 ms` (`1–456 ms` observed); in the head-to-head overlap (`n = 26,976`), creator sell was observed strictly before metadata became available in **`6.91%`** (`1,863`) of launches.

![The Latency Tax: What Changes While Your Solana Bot Waits](reports/chart_1_latency_tax.png)

```bash
# Test YOUR bot's exact latency (e.g. 237ms) on the free daily sample (pure Python stdlib, no login):
python3 examples/latency_replay.py --sample --latency 237
```

[Read the full 359,908-launch study](examples/first_200ms_study.md) · [Open Latency Replay in Colab](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/latency_replay.ipynb) · [Audit JSON](examples/audit_7d_20261211_20261217.json) · [Replay the latest complete UTC archive day for $2](https://sol.ainook.app/day-pass?utm_source=github)

> **Keywords**: Solana Pump.fun trading bot · Pump.fun anti-rug filter · Block-0 bundle detector · Dev `<60s` rug pull blacklist · Pump.fun Parquet launch archive · Streamable HTTP MCP server

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/solnook_parquet_backtest.ipynb)

> **Auto-updated daily** (`2026-12-19 00:25 UTC`) from live Solana Shred + Yellowstone telemetry — **Daily launch coverage** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🧪 **Interactive Parquet Lab (EN | 中文)**: [HF Space](https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer) | 🤗 **Rolling HF Dataset**: [fengwbd/solana-pumpfun-unbiased-ticks](https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks) | 🚫 **Free Top-100 Rugger CSV**: [top100.csv](https://sol.ainook.app/api/v1/blacklist/top100.csv) | ⚡ **Pre-Trade Gate API & SSE**: [https://sol.ainook.app/developers](https://sol.ainook.app/developers?utm_source=github) | 📦 **Full 44k+/day Archives + Anti-Rug Bot (`$2` / ~0.015 SOL Trial)**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets?utm_source=github#pricing) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 🌐 **Live X-Ray**: [https://sol.ainook.app](https://sol.ainook.app)

## Latest Unbiased Snapshot (`2026-12-18 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-12-18`) | **65,960** |
| Non-SOL CreateV2 Pools | **15,262** (23.1%) |
| Heavy Block-0 Bundled Launches | **6,331** (9.6%) |
| Dev Sold Within 60s | **29,525** (44.8%) |
| Fresh Tweets vs Recycled Tweets | **3,969** fresh / **3,559** recycled |
| Live Rolling Index | **25,000** tokens · **154,072** creator wallets |

## Quickstart 1 — Query Free 24h Curated Apache Parquet Sample in 1 Line (DuckDB, No Auth)

38 pre-engineered columns including live **Shred `lead_ms`**, launch-second **Tweet Snowflake forensics**, **CreateV2 Non-SOL pools** (`NVDAx`, `SPCXxc`, `USDC`), and **Dev `<60s` dump history**:

```bash
# Run 1-line DuckDB remote Parquet empirical comparison (Blind Buy vs SolNook Anti-Rug Filter):
pip install duckdb && python3 examples/duckdb_parquet_backtest.py

# Or download free daily samples directly (no login required):
curl -L -o latest-sample.parquet https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.parquet
curl -L -o latest-sample.jsonl.gz https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.jsonl.gz
python3 examples/load_unbiased_sample.py latest-sample.jsonl.gz
```

Need **100% full daily unbiased Parquet archives (44,000+ pools/day)** + turnkey **`bots/solnook_antirug_bot.py`** + runnable `x*y=k` slippage backtest (`s4_vip_fresh_gate_case_study.py`, `-12.96 SOL -> +1.08 SOL` sim)? Verify quality first with the **`$2` (~0.015 SOL) 24h Full-Day Trial** or **`$9` 7d Starter Pack** (Zero Wallet Connect Solana Pay, instant key in ~5s): [https://sol.ainook.app/datasets#pricing](https://sol.ainook.app/datasets?utm_source=github#pricing)

## Quickstart 2 — Real-Time SSE Launch Stream & Sub-10ms Pre-Trade Gate API

Skip `$99+/mo` raw gRPC subscriptions and weeks of Pump.fun binary parsing — connect in 1 line:

```bash
# 1. Live SSE stream (90s free preview; add -H "X-API-Key: snk_..." for persistent stream)
curl -N "https://sol.ainook.app/api/v1/stream?exclude_serial_dump_dev=true&max_risk=45"

# 2. Sub-10ms Pre-Trade Risk Gate (PASS / WARN / BLOCK + reasons)
curl "https://sol.ainook.app/api/v1/gate/<MINT_ADDRESS>"

# 3. Industrial Serial-Dumper Dev Blacklist & Non-SOL CreateV2 Alpha
curl "https://sol.ainook.app/api/v1/devs/leaderboard?sort=dump_60s&min_launches=5&limit=20"
curl "https://sol.ainook.app/api/v1/alpha/nonsol?min_open_usd=100&limit=20"
```

Full API docs & interactive `<10ms` tester: [https://sol.ainook.app/developers](https://sol.ainook.app/developers?utm_source=github)

## Quickstart 3 — Connect AI Agents via Official Remote MCP (`app.ainook/solnook`)

SolNook is published on the **Official Model Context Protocol Registry** (`app.ainook/solnook`). Zero local install required — **20 free calls/day per IP**:

```json
{
  "mcpServers": {
    "solnook": {
      "type": "streamable-http",
      "url": "https://sol.ainook.app/mcp"
    }
  }
}
```

Available MCP tools: `scan_token_xray`, `get_dev_reputation`, `get_daily_pump_stats`, `list_recent_clean_launches`, `get_s4_case_study_blueprint`, `create_solnook_starter_order`, `check_solnook_order_status`.

## Top Fast-Exit Creators (`<60s` Dev Sell Objective Watch)

| Creator | Launches | `<60s` Sells | Rate | Block-0 Bundled | Live Profile |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `bwamJz...fSXa` | 9136 | 8905 | 97.5% | 273 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `BubUyc...moyk` | 8768 | 8008 | 91.3% | 4 | [View](https://sol.ainook.app/dev/BubUycxuR8UrFGHPRKoYNNhZprqcJN2PoynyXBv4moyk) |
| `riEn5E...Boj4` | 3534 | 3461 | 97.9% | 1 | [View](https://sol.ainook.app/dev/riEn5EXYULFcRGyBxEh1rsw6dkVojnmpZ1oa8oyBoj4) |
| `7JXZxe...MxZs` | 10305 | 3375 | 32.8% | 87 | [View](https://sol.ainook.app/dev/7JXZxeQ2TUjJyZw1mdME2GYNeWvyUE6SmiSw39NJMxZs) |
| `EYpRpc...oGTh` | 2617 | 2610 | 99.7% | 28 | [View](https://sol.ainook.app/dev/EYpRpc2qqqenLQ8zK7uU9c5ZJeQS7dPBGiHtcbgfoGTh) |
| `3vTgWK...pHk7` | 2395 | 2395 | 100.0% | 0 | [View](https://sol.ainook.app/dev/3vTgWK9vvq8kZt9UyU1ZxX465ejEdKDDovfQfN1JpHk7) |
| `dtrzJP...edXy` | 2375 | 2341 | 98.6% | 57 | [View](https://sol.ainook.app/dev/dtrzJPj7yDdvm6eRqBAgxsK2sMJeD9HhBEBB3XMedXy) |
| `GdTf8W...95Ws` | 2506 | 2312 | 92.3% | 65 | [View](https://sol.ainook.app/dev/GdTf8WxuDisy3J2u1tnTSzMXZjScJRibRq5QFupL95Ws) |

## Daily Telemetry Archive

- [2026-12-18 UTC Report](reports/2026-12-18.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-18)
- [2026-12-17 UTC Report](reports/2026-12-17.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-17)
- [2026-12-16 UTC Report](reports/2026-12-16.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-16)
- [2026-12-15 UTC Report](reports/2026-12-15.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-15)
- [2026-12-14 UTC Report](reports/2026-12-14.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-14)
- [2026-12-13 UTC Report](reports/2026-12-13.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-13)
- [2026-12-12 UTC Report](reports/2026-12-12.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-12)
- [2026-12-11 UTC Report](reports/2026-12-11.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-11)
- [2026-12-10 UTC Report](reports/2026-12-10.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-10)
- [2026-12-09 UTC Report](reports/2026-12-09.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-09)
- [2026-12-08 UTC Report](reports/2026-12-08.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-08)
- [2026-12-07 UTC Report](reports/2026-12-07.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-07)
- [2026-12-06 UTC Report](reports/2026-12-06.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-06)
- [2026-12-05 UTC Report](reports/2026-12-05.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-05)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
