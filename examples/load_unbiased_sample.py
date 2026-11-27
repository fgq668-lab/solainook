#!/usr/bin/env python3
"""Load and inspect SolNook's free 24h survivor-bias-free Pump.fun sample."""
import gzip
import json
import sys
import urllib.request

SAMPLE_URL = "https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.jsonl.gz"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "latest-sample.jsonl.gz"
    try:
        open(path, "rb").close()
    except FileNotFoundError:
        print(f"Downloading free 24h sample to {path}...")
        urllib.request.urlretrieve(SAMPLE_URL, path)

    total = bundled = dev_dump = non_sol = 0
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            total += 1
            if not rec.get("is_regular_sol", True):
                non_sol += 1
            swaps = rec.get("swaps") or []
            s0_buys = sum(1 for s in swaps if s.get("slot") == rec.get("create_slot") and s.get("is_buy"))
            if s0_buys >= 4:
                bundled += 1
            if any(s.get("is_dev_sell") and s.get("rel_ms", 999999) <= 60000 for s in swaps):
                dev_dump += 1

    print(f"Loaded {total} unbiased Pump.fun pools:")
    print(f"  Non-SOL CreateV2 pools : {non_sol} ({non_sol*100/max(total,1):.1f}%)")
    print(f"  Block-0 >=4 buys       : {bundled} ({bundled*100/max(total,1):.1f}%)")
    print(f"  Dev sold within 60s    : {dev_dump} ({dev_dump*100/max(total,1):.1f}%)")

if __name__ == "__main__":
    main()
