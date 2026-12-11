# SolNook — Solana Pump.fun Anti-Rug Sniper Bot Gate, Unbiased Parquet Dataset & Remote MCP

> **Keywords**: Solana Pump.fun trading bot · Pump.fun anti-rug filter · Block-0 bundle detector · Dev `<60s` rug pull blacklist · Unbiased Apache Parquet backtest dataset · Streamable HTTP MCP server

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/solnook_parquet_backtest.ipynb)

> **Auto-updated daily** (`2026-12-11 09:38 UTC`) from live Solana Shred + Yellowstone telemetry — **100% survivor-bias-free** (includes dead pools, rugged launches, CreateV2 Non-SOL pools, and Block-0 bundles).

🧪 **Interactive Parquet Lab (EN | 中文)**: [HF Space](https://huggingface.co/spaces/fengwbd/solnook-pumpfun-explorer) | 🤗 **Rolling HF Dataset**: [fengwbd/solana-pumpfun-unbiased-ticks](https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks) | ⚡ **Pre-Trade Gate API & SSE**: [https://sol.ainook.app/developers](https://sol.ainook.app/developers?utm_source=github) | 📦 **Full 44k+/day Archives + Anti-Rug Bot (`$2` / ~0.015 SOL Trial)**: [https://sol.ainook.app/datasets](https://sol.ainook.app/datasets?utm_source=github#pricing) | 🤖 **Remote MCP**: [`https://sol.ainook.app/mcp`](https://sol.ainook.app/mcp) | 🌐 **Live X-Ray**: [https://sol.ainook.app](https://sol.ainook.app)

## Latest Unbiased Snapshot (`2026-12-11 UTC`)

| Metric | Value |
| :--- | ---: |
| Total Launches Recorded (`2026-12-11`) | **15,952** |
| Non-SOL CreateV2 Pools | **2,249** (14.1%) |
| Heavy Block-0 Bundled Launches | **2,435** (15.3%) |
| Dev Sold Within 60s | **7,705** (48.3%) |
| Fresh Tweets vs Recycled Tweets | **1,199** fresh / **590** recycled |
| Live Rolling Index | **25,000** tokens · **91,997** creator wallets |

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
| `bwamJz...fSXa` | 6402 | 6248 | 97.6% | 227 | [View](https://sol.ainook.app/dev/bwamJzztZsepfkteWRChggmXuiiCQvpLqPietdNfSXa) |
| `BubUyc...moyk` | 6563 | 5837 | 88.9% | 4 | [View](https://sol.ainook.app/dev/BubUycxuR8UrFGHPRKoYNNhZprqcJN2PoynyXBv4moyk) |
| `GdTf8W...95Ws` | 2504 | 2310 | 92.3% | 65 | [View](https://sol.ainook.app/dev/GdTf8WxuDisy3J2u1tnTSzMXZjScJRibRq5QFupL95Ws) |
| `sAhs4A...RsFS` | 2141 | 1916 | 89.5% | 2 | [View](https://sol.ainook.app/dev/sAhs4ASzJNXbXRmBjcn3ou8s8rn7feYtZJduBoJRsFS) |
| `BaAyx5...hXuY` | 1783 | 1737 | 97.4% | 92 | [View](https://sol.ainook.app/dev/BaAyx5cQAeLYmjkg5LwiNpZMkbyb5pjwvw1HHf4QhXuY) |
| `dtrzJP...edXy` | 1710 | 1687 | 98.7% | 38 | [View](https://sol.ainook.app/dev/dtrzJPj7yDdvm6eRqBAgxsK2sMJeD9HhBEBB3XMedXy) |
| `6KxXmN...8US9` | 1636 | 1636 | 100.0% | 2 | [View](https://sol.ainook.app/dev/6KxXmNV292EnY3rxJCKHxYHpiV8Gqv3QP8Xc3icY8US9) |
| `5KhMUK...a1WV` | 1600 | 1543 | 96.4% | 1225 | [View](https://sol.ainook.app/dev/5KhMUK6yK6FtDkXVmS5Tdy3Jnkd8yuRuUKWQKmGua1WV) |

## Daily Telemetry Archive

- [2026-12-11 UTC Report](reports/2026-12-11.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-11)
- [2026-12-10 UTC Report](reports/2026-12-10.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-10)
- [2026-12-09 UTC Report](reports/2026-12-09.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-09)
- [2026-12-08 UTC Report](reports/2026-12-08.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-08)
- [2026-12-07 UTC Report](reports/2026-12-07.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-07)
- [2026-12-06 UTC Report](reports/2026-12-06.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-06)
- [2026-12-05 UTC Report](reports/2026-12-05.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-05)
- [2026-12-04 UTC Report](reports/2026-12-04.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-04)
- [2026-12-03 UTC Report](reports/2026-12-03.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-03)
- [2026-12-02 UTC Report](reports/2026-12-02.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-02)
- [2026-12-01 UTC Report](reports/2026-12-01.md) · [Live Web View](https://sol.ainook.app/daily/2026-12-01)
- [2026-11-30 UTC Report](reports/2026-11-30.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-30)
- [2026-11-29 UTC Report](reports/2026-11-29.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-29)
- [2026-11-28 UTC Report](reports/2026-11-28.md) · [Live Web View](https://sol.ainook.app/daily/2026-11-28)

## Disclaimer
All metrics are strictly objective, deterministic on-chain Solana telemetry. Not financial advice.
