"""Local post-trade review. CSV header: trade_id,mint,status,net_lamports
Example: python review_fills.py trades.csv day.parquet
Use one final result per attempt. net_lamports is the signed net cash change
after all execution costs. Do not enter private keys, signatures or API keys.
"""
import argparse
import csv
from pathlib import Path
import duckdb


def review(trades, archive):
    archive = Path(archive).resolve(strict=True)
    if not archive.is_file() or any(c in str(archive) for c in "*?[]"):
        raise ValueError("Select one local Parquet file")
    with duckdb.connect(":memory:", config={"autoinstall_known_extensions": "false",
                                           "autoload_known_extensions": "false"}) as db:
        rows = db.execute("""
            SELECT mint, dev_sold_within_60s FROM read_parquet(?)
        """, [str(archive)]).fetchall()
    labels = dict(rows)
    if len(labels) != len(rows) or not labels or not all(k and type(v) is bool for k,v in rows):
        raise ValueError("Each mint requires a single, non-null creator-sale label")
    attempts = {}
    with open(trades, encoding="utf-8-sig", newline="") as f:
        data = csv.DictReader(f)
        if data.fieldnames != ["trade_id","mint","status","net_lamports"]:
            raise ValueError("Expected trade_id,mint,status,net_lamports")
        for r in data:
            uid = r["trade_id"].strip()
            mint = r["mint"].strip()
            status = r["status"].strip()
            if not uid or not mint or status not in ("filled","reverted"):
                raise ValueError("Provide final results only, including reverts")
            entry = (mint,status,int(r["net_lamports"]))
            if attempts.setdefault(uid,entry) != entry:
                raise ValueError("Conflicting attempts share an ID")
    if not attempts:
        raise ValueError("No trade rows supplied")
    groups = {key:[] for key in ("creator_sale_60s","no_sale_observed","unmatched_fill","reverted")}
    for mint,status,net in attempts.values():
        if status == "reverted":
            key = "reverted"
        elif mint not in labels:
            key = "unmatched_fill"
        else:
            key = "creator_sale_60s" if labels[mint] else "no_sale_observed"
        groups[key].append(net)
    groups["all_attempts"] = [item[2] for item in attempts.values()]
    return {k:(len(vals),sum(x>0 for x in vals),sum(vals)) for k,vals in groups.items()}


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trades")
    parser.add_argument("archive")
    args = parser.parse_args()
    print("group,attempts,positive_net,net_lamports")
    for key,values in review(args.trades,args.archive).items():
        print(key,*values,sep=",")
