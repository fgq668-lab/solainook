"""Compare SolNook's Dec 12 public sample with its daily report, or scan a local archive."""
import hashlib
import json
from pathlib import Path
import tempfile
from urllib.request import urlopen

import duckdb

DAY = "2026-12-12"
BASE = "https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks/resolve/"
SAMPLE = BASE + "69e9305333648ae3077bd8611caec2b532b78509/" + DAY + "-sample.parquet"
SHA = "22b6619f554110383f30795e8062deddecff78d2ae76287310a658ffb6fdf863"
REPORT = "https://sol.ainook.app/api/v1/daily/" + DAY


def summarize(path, buys=4, share=30):
    """The default flag matches the daily report. A flag does not prove coordination."""
    if not (isinstance(buys, int) and buys >= 1 and 0 < share <= 100):
        raise ValueError("Check the buy count and percentage thresholds")
    path = Path(path).resolve(strict=True)
    if not path.is_file() or any(x in str(path) for x in "*?[]"):
        raise ValueError("Select one local Parquet file")
    with duckdb.connect(":memory:") as db:
        rows = db.execute("""
            WITH launches AS (
              SELECT date_utc, mint, is_regular_sol, dev_sold_within_60s AS sold,
                     s0_buy_count >= ? OR s0_bundle_share_pct >= ? AS flagged
              FROM read_parquet(?)
            )
            SELECT date_utc, count(*), count(distinct mint), countif(not is_regular_sol),
                   countif(flagged), countif(sold), countif(flagged AND sold),
                   countif(flagged IS NULL OR sold IS NULL OR is_regular_sol IS NULL)
            FROM launches GROUP BY 1
        """, [buys, share, str(path)]).fetchall()
    if len(rows) != 1:
        raise ValueError("One UTC day required")
    date, n, unique, other, flagged, sold, both, missing = rows[0]
    if missing or unique != n or not date:
        raise ValueError("Incomplete or duplicate rows. Inspect the input before comparing.")
    return date, n, other, flagged, sold, both


def rate(hits, n):
    return f"{hits:,}/{n:,} ({hits/n:.2%})" if n else "no observations"


def show(result):
    date, n, other, flagged, sold, both = result
    print(f"{date} UTC | {n:,} launches")
    print("Non-SOL", rate(other, n), "| flagged", rate(flagged, n))
    print("Creator sold within 60 seconds")
    print("  All        ", rate(sold, n))
    print("  Flagged    ", rate(both, flagged))
    print("  Unflagged  ", rate(sold - both, n - flagged))


def demo():
    with urlopen(SAMPLE, timeout=40) as response:
        raw = response.read(2_000_000)
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Sample hash changed")
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "sample.parquet"
        file.write_bytes(raw)
        result = summarize(file)
    if result != (DAY, 500, 145, 100, 260, 70):
        raise ValueError("Unexpected sample totals")
    print("Curated free sample")
    show(result)
    with urlopen(REPORT, timeout=20) as response:
        daily = json.load(response)
    counts = tuple(daily[k] for k in ("date_utc", "total_launches", "non_sol_launches",
                                      "bundled_launches", "dev_dump_60s_count"))
    if counts != (DAY, 49034, 5160, 6536, 26951):
        raise ValueError("The public daily report has changed. Review the new counts.")
    _, total, other, flagged, sold = counts
    print("Daily report | non-SOL", rate(other, total), "| flagged", rate(flagged, total),
          "| creator sold", rate(sold, total))
    print("The report has no breakdown of creator sales by flag. Use launch rows for that question.")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", help="one local day of launch rows in Parquet")
    parser.add_argument("--buys", type=int, default=4)
    parser.add_argument("--share", type=float, default=30)
    args = parser.parse_args()
    if args.file:
        show(summarize(args.file, args.buys, args.share))
    elif (args.buys, args.share) == (4, 30):
        demo()
    else:
        parser.error("custom thresholds require a local file")
