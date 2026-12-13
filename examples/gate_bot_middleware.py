#!/usr/bin/env python3
"""3-Line SolNook Pre-Trade Anti-Rug Gate for Solana Pump.fun Trading Bots.
Free tier: 20 calls/day (no key). Unlock full 44k+/day Parquet + turnkey bots/solnook_antirug_bot.py ($2 / ~0.015 SOL Trial): https://sol.ainook.app/datasets?utm_source=github#pricing
"""
import json, os, sys, urllib.request

API_KEY = os.environ.get("SOLNOOK_API_KEY", "")

def should_buy(mint: str, max_risk: int = 35, max_bundle_pct: float = 25.0, max_dev_dump_pct: float = 40.0) -> tuple[bool, dict]:
    req = urllib.request.Request(
        f"https://sol.ainook.app/api/v1/gate/{mint}",
        headers={"X-API-Key": API_KEY} if API_KEY else {},
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        g = json.loads(resp.read().decode("utf-8"))
    ok = (
        g.get("verdict") in ("PASS", "WARN") and g.get("risk_score", 100) <= max_risk
        and (g.get("block0") or dict()).get("bundle_share_pct", 101) <= max_bundle_pct
        and (g.get("dev_history") or dict()).get("dump_60s_rate_pct", 101) <= max_dev_dump_pct
        and (g.get("tweet_forensics") or dict()).get("status") in ("NONE", "VIP6_LIVE", "FRESH")
    )
    return ok, g

if __name__ == "__main__":
    mint = sys.argv[1] if len(sys.argv) > 1 else ""
    if not mint:
        print("Usage: python3 examples/gate_bot_middleware.py <PUMPFUN_MINT>")
        sys.exit(1)
    ok, gate = should_buy(mint)
    print(f"PASS={ok} risk={gate.get('risk_score')} bundle={(gate.get('block0') or dict()).get('bundle_share_pct', 101)}% dev_dump_60s={(gate.get('dev_history') or dict()).get('dump_60s_rate_pct', 101)}% tweet={(gate.get('tweet_forensics') or dict()).get('status')}")
