# SolNook — Unbiased Solana Pump.fun Tick Data, On-Chain X-Ray & Remote MCP

> **Auto-updated daily** (`2026-11-28 00:25 UTC`) from live Solana Shred + Yellowstone telemetry — **100% survivor-bias-free** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🌐 **Live X-Ray Scanner**: [https://sol.ainook.app](https://sol.ainook.app) | 📦 **Datasets & Free Sample**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 📡 **TG Alerts**: [@SolNookAlerts](https://t.me/SolNookAlerts) | ➕ **Free Group Scanner**: [Add @SolNookBot](https://t.me/SolNookBot?startgroup=true)

## Latest Unbiased Snapshot (`2026-11-27 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-11-27`) | **38,821** |
| Non-SOL CreateV2 Pools | **4,974** (12.8%) |
| Heavy Block-0 Bundled Launches | **11,231** (28.9%) |
| Dev Sold Within 60s | **20,571** (53.0%) |
| Fresh Tweets vs Recycled Tweets | **3,199** fresh / **2,036** recycled |
| Live Rolling Index | **25,000** tokens · **13,843** creator wallets |

## Quickstart 1 — Download Free 24h Unbiased Sample (500 Pools, No Auth)

```bash
curl -L -o latest-sample.jsonl.gz https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.jsonl.gz
python3 examples/load_unbiased_sample.py latest-sample.jsonl.gz
```

## Quickstart 2 — Connect AI Agents via Official Remote MCP (`app.ainook/solnook`)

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
| `446fLN...cyqa` | 871 | 854 | 98.0% | 3 | [View](https://sol.ainook.app/dev/446fLN3oa8jHek5DzWY1VeCjermZr1kSoXR9NU4ccyqa) |
| `GdTf8W...95Ws` | 799 | 731 | 91.5% | 12 | [View](https://sol.ainook.app/dev/GdTf8WxuDisy3J2u1tnTSzMXZjScJRibRq5QFupL95Ws) |
| `bwamJz...fSXa` | 617 | 601 | 97.4% | 28 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `GQAYMx...VNvR` | 516 | 481 | 93.2% | 11 | [View](https://sol.ainook.app/dev/GQAYMxYMnxWjzFUSPxnDHTgAh9axvcfZ2UwqtMxNVNvR) |
| `CuDe51...pztL` | 458 | 374 | 81.7% | 5 | [View](https://sol.ainook.app/dev/CuDe51GPh5qGsmYBJDxSsufhQQhA618uDbkaXFZ4pztL) |
| `EojLkJ...AQNX` | 355 | 339 | 95.5% | 11 | [View](https://sol.ainook.app/dev/EojLkJadiHcxZu21gz1h1mdbCpKypd3EfBGXMUUxAQNX) |
| `CSnQ1S...tbe5` | 325 | 296 | 91.1% | 12 | [View](https://sol.ainook.app/dev/CSnQ1SQNyJ9nCYiyfqXxPZuVvZ8rzA8NFUZdLubxtbe5) |
| `HxUYfm...VgPS` | 454 | 248 | 54.6% | 16 | [View](https://sol.ainook.app/dev/HxUYfmeZzb49qxDBmhguc6yrcGe77zX6qocNp1xXVgPS) |

## Daily Telemetry Archive

- [2026-11-28 UTC Report](reports/2026-11-28.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-28)
- [2026-11-27 UTC Report](reports/2026-11-27.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-27)
- [2026-11-26 UTC Report](reports/2026-11-26.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-26)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
