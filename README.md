# SolNook — Unbiased Solana Pump.fun Tick Data, On-Chain X-Ray & Remote MCP

> **Auto-updated daily** (`2026-11-27 09:55 UTC`) from live Solana Shred + Yellowstone telemetry — **100% survivor-bias-free** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🌐 **Live X-Ray Scanner**: [https://sol.ainook.app](https://sol.ainook.app) | 📦 **Datasets & Free Sample**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 📡 **TG Alerts**: [@SolNookAlerts](https://t.me/SolNookAlerts) | ➕ **Free Group Scanner**: [Add @SolNookBot](https://t.me/SolNookBot?startgroup=true)

## Latest Unbiased Snapshot (`2026-11-27 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-11-27`) | **13,262** |
| Non-SOL CreateV2 Pools | **1,467** (11.1%) |
| Heavy Block-0 Bundled Launches | **3,627** (27.3%) |
| Dev Sold Within 60s | **6,801** (51.3%) |
| Fresh Tweets vs Recycled Tweets | **895** fresh / **824** recycled |
| Live Rolling Index | **25,000** tokens · **8,534** creator wallets |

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
| `446fLN...cyqa` | 850 | 833 | 98.0% | 3 | [View](https://sol.ainook.app/dev/446fLN3oa8jHek5DzWY1VeCjermZr1kSoXR9NU4ccyqa) |
| `CuDe51...pztL` | 457 | 374 | 81.8% | 4 | [View](https://sol.ainook.app/dev/CuDe51GPh5qGsmYBJDxSsufhQQhA618uDbkaXFZ4pztL) |
| `bwamJz...fSXa` | 333 | 321 | 96.4% | 11 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `CSnQ1S...tbe5` | 312 | 284 | 91.0% | 11 | [View](https://sol.ainook.app/dev/CSnQ1SQNyJ9nCYiyfqXxPZuVvZ8rzA8NFUZdLubxtbe5) |
| `3bTp27...Ns3V` | 342 | 202 | 59.1% | 16 | [View](https://sol.ainook.app/dev/3bTp27XSojkUFPa79PeH9ic4ctVpRoNDVp4SHMdNNs3V) |
| `2oEB2e...wmDr` | 307 | 202 | 65.8% | 8 | [View](https://sol.ainook.app/dev/2oEB2euGMabmAjsTaZa5EjbjE96UEaHhkES3szE9wmDr) |
| `13XfHN...rZ8N` | 374 | 190 | 50.8% | 1 | [View](https://sol.ainook.app/dev/13XfHNQTeQ4yMkk7SX5rWTdfW8PDkYCB7hgkGCxJrZ8N) |
| `BjtswP...XaeG` | 202 | 183 | 90.6% | 30 | [View](https://sol.ainook.app/dev/BjtswPRqQBsvV5cAQ4qbNTdGkVkDioSdQayCNTYhXaeG) |

## Daily Telemetry Archive

- [2026-11-27 UTC Report](reports/2026-11-27.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-27)
- [2026-11-26 UTC Report](reports/2026-11-26.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-26)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
