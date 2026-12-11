#!/usr/bin/env python3
"""SolNook 3-Second Pump.fun Anti-Rug Quickstart (Zero API Key Required).
Compares Blind Launch Buying vs SolNook Pre-Trade Gate on the free 500-pool (~1%) daily sample,
then shows how to unlock 100% full daily Parquet (44,000+ pools/day) + turnkey bots/solnook_antirug_bot.py
for $2 (~0.015 SOL) via Zero-Wallet-Connect Solana Pay.
"""
import json, urllib.request

API_BASE = "https://sol.ainook.app"

def main():
    print("[1/2] Fetching live top serial <60s rug-dump deployers from SolNook...")
    req = urllib.request.Request(f"{API_BASE}/api/v1/devs/leaderboard?sort=dump_60s&min_launches=5&limit=5", headers={"User-Agent": "SolNook-Quickstart/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    for d in (data.get("items") or [])[:5]:
        cr = d.get("creator", "")
        print(f"  BLOCKLIST DEV {cr[:6]}..{cr[-4:]} | launches={d.get('total_launches')} | <60s_dumps={d.get('dump_60s_count')} ({d.get('dump_60s_rate_pct',0):.0f}%)")

    print("\n[2/2] Need 100% full daily Parquet (44,000+ pools/day, not just 1% sample) + turnkey bots/solnook_antirug_bot.py?")
    print("  Web Checkout ($2 / ~0.015 SOL Trial, Zero Wallet Connect):")
    print("    https://sol.ainook.app/datasets?utm_source=script#pricing")
    print("  Or create a headless Solana Pay checkout order directly from terminal:")
    print("    curl -s -X POST https://sol.ainook.app/api/v1/orders -H \"Content-Type: application/json\" -d '{\"sku\":\"day_pass\",\"currency\":\"SOL\"}'")

if __name__ == "__main__":
    main()
