# SolNook — Unbiased Solana Pump.fun Tick Data, On-Chain X-Ray & Remote MCP

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/solnook_parquet_backtest.ipynb)

> **Auto-updated daily** (`2026-12-05 00:25 UTC`) from live Solana Shred + Yellowstone telemetry — **100% survivor-bias-free** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🧪 **Interactive Parquet Lab (Zero Install)**: [HF Space](https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer) | 🤗 **7-Day HF Dataset**: [fengwbd/solana-pumpfun-unbiased-ticks](https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks) | ⚡ **Pre-Trade Gate API & SSE**: [https://sol.ainook.app/developers](https://sol.ainook.app/developers) | 📦 **Full Archives ($9 Starter)**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 🌐 **Live X-Ray**: [https://sol.ainook.app](https://sol.ainook.app)

## Latest Unbiased Snapshot (`2026-12-05 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-12-05`) | **1,197** |
| Non-SOL CreateV2 Pools | **91** (7.6%) |
| Heavy Block-0 Bundled Launches | **142** (11.9%) |
| Dev Sold Within 60s | **792** (66.2%) |
| Fresh Tweets vs Recycled Tweets | **53** fresh / **41** recycled |
| Live Rolling Index | **25,000** tokens · **59,145** creator wallets |

## Quickstart 1 — Query Free 24h Unbiased Apache Parquet Sample in 1 Line (DuckDB, No Auth)

38 pre-engineered columns including live **Shred `lead_ms`**, launch-second **Tweet Snowflake forensics**, **CreateV2 Non-SOL pools** (`NVDAx`, `SPCXxc`, `USDC`), and **Dev `<60s` dump history**:

```bash
# Run 1-line DuckDB remote Parquet empirical comparison (Blind Buy vs SolNook Anti-Rug Filter):
pip install duckdb && python3 examples/duckdb_parquet_backtest.py

# Or download free daily samples directly (no login required):
curl -L -o latest-sample.parquet https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.parquet
curl -L -o latest-sample.jsonl.gz https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.jsonl.gz
python3 examples/load_unbiased_sample.py latest-sample.jsonl.gz
```

Need full daily unbiased Parquet archives (38,000+ pools/day) + runnable `x*y=k` slippage backtest engine & 3 baseline strategies (`solnook-quant-strategy-kit.zip`)? Start with the **`$9` One-Time Data & Strategy Starter Pack** (or `$19/mo` Daily / `$29/mo` All-in-One) via self-serve Solana Pay: [https://sol.ainook.app/datasets#pricing](https://sol.ainook.app/datasets#pricing)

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

Full API docs & interactive tester: [https://sol.ainook.app/developers](https://sol.ainook.app/developers)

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

Available MCP tools: `scan_token_xray`, `get_dev_reputation`, `get_daily_pump_stats`, `list_recent_clean_launches`.

## Top Fast-Exit Creators (`<60s` Dev Sell Objective Watch)

| Creator | Launches | `<60s` Sells | Rate | Block-0 Bundled | Live Profile |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `bwamJz...fSXa` | 3659 | 3580 | 97.8% | 154 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `GdTf8W...95Ws` | 2504 | 2310 | 92.3% | 65 | [View](https://sol.ainook.app/dev/GdTf8WxuDisy3J2u1tnTSzMXZjScJRibRq5QFupL95Ws) |
| `BubUyc...moyk` | 2459 | 1766 | 71.8% | 3 | [View](https://sol.ainook.app/dev/BubUycxuR8UrFGHPRKoYNNhZprqcJN2PoynyXBv4moyk) |
| `CSnQ1S...tbe5` | 1290 | 1073 | 83.2% | 23 | [View](https://sol.ainook.app/dev/CSnQ1SQNyJ9nCYiyfqXxPZuVvZ8rzA8NFUZdLubxtbe5) |
| `AqVTg9...wXLF` | 1310 | 994 | 75.9% | 15 | [View](https://sol.ainook.app/dev/AqVTg9fkFSFGB9nuapdGSHTpMp8pFFnE9FSPtHCJwXLF) |
| `HJRnXy...F9HW` | 1135 | 974 | 85.8% | 14 | [View](https://sol.ainook.app/dev/HJRnXyeHsFsHk5xCEwPjX8BFnkH9dcgqkmmcEn3HF9HW) |
| `7i6Lo6...sFzn` | 976 | 973 | 99.7% | 491 | [View](https://sol.ainook.app/dev/7i6Lo6YEEBxZno8rd3v9T7FedEzqinSG8AU1k9mDsFzn) |
| `bVXSGL...Y28R` | 1046 | 966 | 92.4% | 13 | [View](https://sol.ainook.app/dev/bVXSGLb26tcECrQzc4QGgFSMJthMe4TTb4MfVrnY28R) |

## Daily Telemetry Archive

- [2026-12-05 UTC Report](reports/2026-12-05.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-05)
- [2026-12-04 UTC Report](reports/2026-12-04.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-04)
- [2026-12-03 UTC Report](reports/2026-12-03.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-03)
- [2026-12-02 UTC Report](reports/2026-12-02.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-02)
- [2026-12-01 UTC Report](reports/2026-12-01.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-01)
- [2026-11-30 UTC Report](reports/2026-11-30.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-30)
- [2026-11-29 UTC Report](reports/2026-11-29.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-29)
- [2026-11-28 UTC Report](reports/2026-11-28.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-28)
- [2026-11-27 UTC Report](reports/2026-11-27.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-27)
- [2026-11-26 UTC Report](reports/2026-11-26.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-26)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
