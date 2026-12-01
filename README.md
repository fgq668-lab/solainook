# SolNook — Unbiased Solana Pump.fun Tick Data, On-Chain X-Ray & Remote MCP

> **Auto-updated daily** (`2026-12-01 00:25 UTC`) from live Solana Shred + Yellowstone telemetry — **100% survivor-bias-free** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🌐 **Live X-Ray Scanner**: [https://sol.ainook.app](https://sol.ainook.app) | ⚡ **Real-Time Stream & Gate API**: [https://sol.ainook.app/developers](https://sol.ainook.app/developers) | 📦 **Datasets & Free Sample**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 📡 **TG Alerts**: [@SolNookAlerts](https://t.me/SolNookAlerts) | ➕ **Free Group Scanner**: [Add @SolNookBot](https://t.me/SolNookBot?startgroup=true)

## Latest Unbiased Snapshot (`2026-11-30 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-11-30`) | **40,939** |
| Non-SOL CreateV2 Pools | **6,184** (15.1%) |
| Heavy Block-0 Bundled Launches | **12,890** (31.5%) |
| Dev Sold Within 60s | **21,198** (51.8%) |
| Fresh Tweets vs Recycled Tweets | **4,081** fresh / **1,926** recycled |
| Live Rolling Index | **25,000** tokens · **34,323** creator wallets |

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
| `GdTf8W...95Ws` | 2504 | 2310 | 92.3% | 65 | [View](https://sol.ainook.app/dev/GdTf8WxuDisy3J2u1tnTSzMXZjScJRibRq5QFupL95Ws) |
| `bwamJz...fSXa` | 1828 | 1791 | 98.0% | 88 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `CSnQ1S...tbe5` | 1144 | 965 | 84.4% | 22 | [View](https://sol.ainook.app/dev/CSnQ1SQNyJ9nCYiyfqXxPZuVvZ8rzA8NFUZdLubxtbe5) |
| `446fLN...cyqa` | 871 | 854 | 98.0% | 3 | [View](https://sol.ainook.app/dev/446fLN3oa8jHek5DzWY1VeCjermZr1kSoXR9NU4ccyqa) |
| `AqVTg9...wXLF` | 1086 | 830 | 76.4% | 15 | [View](https://sol.ainook.app/dev/AqVTg9fkFSFGB9nuapdGSHTpMp8pFFnE9FSPtHCJwXLF) |
| `13XfHN...rZ8N` | 1254 | 819 | 65.3% | 19 | [View](https://sol.ainook.app/dev/13XfHNQTeQ4yMkk7SX5rWTdfW8PDkYCB7hgkGCxJrZ8N) |
| `GQAYMx...VNvR` | 818 | 768 | 93.9% | 15 | [View](https://sol.ainook.app/dev/GQAYMxYMnxWjzFUSPxnDHTgAh9axvcfZ2UwqtMxNVNvR) |
| `5FqUo9...y17z` | 527 | 517 | 98.1% | 464 | [View](https://sol.ainook.app/dev/5FqUo9aBjsp7QeeyN6Vi2ZmF2fjS4H5EU7wnAQwPy17z) |

## Daily Telemetry Archive

- [2026-12-01 UTC Report](reports/2026-12-01.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-01)
- [2026-11-30 UTC Report](reports/2026-11-30.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-30)
- [2026-11-29 UTC Report](reports/2026-11-29.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-29)
- [2026-11-28 UTC Report](reports/2026-11-28.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-28)
- [2026-11-27 UTC Report](reports/2026-11-27.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-27)
- [2026-11-26 UTC Report](reports/2026-11-26.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-26)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
