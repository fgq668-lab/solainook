# SolNook — Unbiased Solana Pump.fun Tick Data, On-Chain X-Ray & Remote MCP

> **Auto-updated daily** (`2026-11-28 13:35 UTC`) from live Solana Shred + Yellowstone telemetry — **100% survivor-bias-free** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🌐 **Live X-Ray Scanner**: [https://sol.ainook.app](https://sol.ainook.app) | ⚡ **Real-Time Stream & Gate API**: [https://sol.ainook.app/developers](https://sol.ainook.app/developers) | 📦 **Datasets & Free Sample**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 📡 **TG Alerts**: [@SolNookAlerts](https://t.me/SolNookAlerts) | ➕ **Free Group Scanner**: [Add @SolNookBot](https://t.me/SolNookBot?startgroup=true)

## Latest Unbiased Snapshot (`2026-11-28 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-11-28`) | **16,886** |
| Non-SOL CreateV2 Pools | **1,825** (10.8%) |
| Heavy Block-0 Bundled Launches | **4,288** (25.4%) |
| Dev Sold Within 60s | **8,809** (52.2%) |
| Fresh Tweets vs Recycled Tweets | **1,287** fresh / **604** recycled |
| Live Rolling Index | **25,000** tokens · **16,661** creator wallets |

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
| `GdTf8W...95Ws` | 1486 | 1367 | 92.0% | 22 | [View](https://sol.ainook.app/dev/GdTf8WxuDisy3J2u1tnTSzMXZjScJRibRq5QFupL95Ws) |
| `446fLN...cyqa` | 871 | 854 | 98.0% | 3 | [View](https://sol.ainook.app/dev/446fLN3oa8jHek5DzWY1VeCjermZr1kSoXR9NU4ccyqa) |
| `bwamJz...fSXa` | 671 | 655 | 97.6% | 28 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `GQAYMx...VNvR` | 658 | 615 | 93.5% | 11 | [View](https://sol.ainook.app/dev/GQAYMxYMnxWjzFUSPxnDHTgAh9axvcfZ2UwqtMxNVNvR) |
| `CSnQ1S...tbe5` | 577 | 503 | 87.2% | 12 | [View](https://sol.ainook.app/dev/CSnQ1SQNyJ9nCYiyfqXxPZuVvZ8rzA8NFUZdLubxtbe5) |
| `CuDe51...pztL` | 460 | 375 | 81.5% | 6 | [View](https://sol.ainook.app/dev/CuDe51GPh5qGsmYBJDxSsufhQQhA618uDbkaXFZ4pztL) |
| `EojLkJ...AQNX` | 402 | 375 | 93.3% | 11 | [View](https://sol.ainook.app/dev/EojLkJadiHcxZu21gz1h1mdbCpKypd3EfBGXMUUxAQNX) |
| `2TxT2A...AHau` | 383 | 364 | 95.0% | 10 | [View](https://sol.ainook.app/dev/2TxT2ATCbhTtGyiAcVKjfDF7rjqux99PW44BUX3uAHau) |

## Daily Telemetry Archive

- [2026-11-28 UTC Report](reports/2026-11-28.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-28)
- [2026-11-27 UTC Report](reports/2026-11-27.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-27)
- [2026-11-26 UTC Report](reports/2026-11-26.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-26)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
