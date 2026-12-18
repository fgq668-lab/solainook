#!/usr/bin/env python3
"""SolNook Latency Replay — Measure what happens on Pump.fun while your bot waits.

Pure Python standard-library streaming JSONL reader (zero required dependencies;
optional DuckDB for --export-ticks). Works identically on SolNook's free 500-row
curated sample (samples/latest-sample.jsonl.gz) and full paid UTC archive files
(datasets/full/YYYY-MM-DD.jsonl.gz).

Examples:
    python3 latency_replay.py --sample --latency 237
    python3 latency_replay.py 2026-12-17.jsonl.gz --latencies 0,25,50,100,200,400,800,1500,3000
    python3 latency_replay.py 2026-12-17.jsonl.gz --latency 237 --quote SOL --json out.json
    python3 latency_replay.py 2026-12-17.jsonl.gz --export-ticks ticks.parquet

Scientific boundary:
    Timestamps (rel_ms, shred_lead_ms, meta_res.ready_ms) come from SolNook's
    single-vantage Frankfurt observation clock. This tool reports observed state
    changes before/after each cutoff — NOT guaranteed execution fill prices.
    Creator sells are observed within the recorded launch window (~33s capture
    horizon in this archive, capped at <=60s by the analysis).
"""

import argparse
import csv
import gzip
import json
import math
import sys
import tempfile
import urllib.request
from pathlib import Path

DEFAULT_SAMPLE_URL = "https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.jsonl.gz"
DEFAULT_LATENCIES = [0, 25, 50, 100, 200, 400, 800, 1500, 3000]


def open_jsonl(path: Path):
    if str(path).endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, "r", encoding="utf-8", errors="replace")


def download_sample(dest: Path, url: str = DEFAULT_SAMPLE_URL) -> Path:
    req = urllib.request.Request(url, headers={"User-Agent": "SolNook-LatencyReplay/1.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    dest.write_bytes(data)
    return dest


def parse_latencies(single, multi):
    vals = []
    if single is not None:
        if single < 0:
            raise ValueError("--latency must be >= 0")
        vals.append(int(single))
    if multi:
        for part in str(multi).split(","):
            part = part.strip()
            if not part:
                continue
            v = int(part)
            if v < 0:
                raise ValueError("--latencies values must be >= 0")
            vals.append(v)
    if not vals:
        vals = list(DEFAULT_LATENCIES)
    return sorted(set(vals))


def safe_int(val):
    if val is None or isinstance(val, bool):
        return None
    try:
        return int(val)
    except (TypeError, ValueError):
        return None


def safe_float(val):
    if val is None or isinstance(val, bool):
        return None
    try:
        f = float(val)
        return f if math.isfinite(f) else None
    except (TypeError, ValueError):
        return None


def pct_summary(values, ps=(50, 75, 90, 95, 99)):
    if not values:
        return {"n": 0}
    s = sorted(values)
    n = len(s)
    out = {"n": n, "min": s[0], "max": s[-1], "mean": round(sum(s) / n, 3)}
    for p in ps:
        idx = min(n - 1, max(0, int(math.ceil(p / 100.0 * n)) - 1))
        out[f"p{p}"] = s[idx]
    return out


def validate_output_paths(in_path: Path, output_paths: list[Path], force: bool):
    resolved_in = in_path.resolve()
    in_exists = resolved_in.exists()
    seen = set()
    for p in output_paths:
        rp = p.expanduser().resolve()
        if rp == resolved_in or (in_exists and rp.exists() and rp.samefile(resolved_in)):
            raise ValueError(f"Refusing to overwrite input archive: {rp}")
        if rp in seen:
            raise ValueError(f"Duplicate output path specified: {rp}")
        seen.add(rp)
        if rp.exists() and not force:
            raise FileExistsError(f"Output file already exists (pass --force to overwrite): {rp}")


def analyze_file(path: Path, latencies, quote_filter="ALL"):
    quote_filter = quote_filter.upper().strip()
    total_lines = 0
    malformed_lines = 0
    malformed_swaps = 0
    missing_rel_ms_swaps = 0
    negative_rel_ms_swaps = 0
    matched_pools = 0
    unique_mints = set()
    duplicate_mints = 0
    dates_seen = set()
    pools_with_swaps = 0
    total_swaps = 0
    out_of_order_pools = 0
    same_ms_swaps = 0
    missing_create_price = 0

    shred_detected = 0
    shred_leads = []
    shred_outliers_gt1s = 0

    meta_done = 0
    meta_ready_ms = []
    dev_sell_window = 0
    dev_first_sell_ms = []
    race_both = 0
    race_dev_before_meta = 0
    race_tie_same_ms = 0
    race_meta_before_dev = 0

    buckets = {
        c: {
            "observed_swap_count": 0,
            "valid_price_count": 0,
            "valid_move_count": 0,
            "uncomputable_move_count": 0,
            "no_swaps_yet": 0,
            "next_swap_count": 0,
            "paired_gap_count": 0,
            "abs_move_ge1": 0,
            "abs_move_ge5": 0,
            "abs_move_ge10": 0,
            "up_ge1": 0,
            "down_ge1": 0,
            "dev_sold_by": 0,
            "crossed_slot": 0,
            "swaps_before_sum": 0,
            "traders_before_sum": 0,
            "abs_moves": [],
            "after_moves": [],
            "wait_to_next_ms": [],
            "obs_gap_paired_ms": [],
            "obs_gap_from_create_ms": [],
        }
        for c in latencies
    }

    with open_jsonl(path) as fh:
        for raw_line in fh:
            line = raw_line.strip()
            if not line:
                continue
            total_lines += 1
            try:
                rec = json.loads(line)
            except Exception:
                malformed_lines += 1
                continue
            if not isinstance(rec, dict):
                malformed_lines += 1
                continue

            is_sol = bool(rec.get("is_regular_sol"))
            if quote_filter == "SOL" and not is_sol:
                continue
            if quote_filter == "NONSOL" and is_sol:
                continue

            matched_pools += 1
            mint = rec.get("mint") if isinstance(rec.get("mint"), str) else ""
            if mint in unique_mints:
                duplicate_mints += 1
            elif mint:
                unique_mints.add(mint)

            cat = rec.get("create_at_utc") if isinstance(rec.get("create_at_utc"), str) else ""
            if len(cat) >= 10:
                dates_seen.add(cat[:10])

            cp_raw = safe_float(rec.get("create_price"))
            cp = cp_raw if (cp_raw is not None and cp_raw > 0) else None
            if cp is None:
                missing_create_price += 1

            cslot = safe_int(rec.get("create_slot")) or 0
            raw_swaps = rec.get("swaps")
            if raw_swaps is None:
                raw_swaps = []
            elif not isinstance(raw_swaps, list):
                malformed_swaps += 1
                raw_swaps = []

            parsed_swaps = []
            prev_ms = None
            ooo = False
            dev_sell_ms = None

            for seq, sw in enumerate(raw_swaps):
                if not isinstance(sw, dict):
                    malformed_swaps += 1
                    continue
                rms = safe_int(sw.get("rel_ms"))
                if rms is None:
                    missing_rel_ms_swaps += 1
                    continue
                if rms < 0:
                    negative_rel_ms_swaps += 1
                    continue
                if prev_ms is not None:
                    if rms < prev_ms:
                        ooo = True
                    elif rms == prev_ms:
                        same_ms_swaps += 1
                prev_ms = rms
                p = safe_float(sw.get("price"))
                sl = safe_int(sw.get("slot")) or 0
                sg = sw.get("signer") if isinstance(sw.get("signer"), str) else ""
                is_dev = bool(sw.get("is_dev_sell"))
                parsed_swaps.append((rms, seq, p, sl, sg, is_dev))
                if is_dev and 0 <= rms <= 60000:
                    if dev_sell_ms is None or rms < dev_sell_ms:
                        dev_sell_ms = rms

            if parsed_swaps:
                pools_with_swaps += 1
                total_swaps += len(parsed_swaps)
                if ooo:
                    out_of_order_pools += 1
                    # Preserve original sequence order for ties while restoring chronological rel_ms
                    parsed_swaps.sort(key=lambda item: (item[0], item[1]))

            if rec.get("shred_detected"):
                lead = safe_int(rec.get("shred_lead_ms"))
                if lead is not None:
                    shred_detected += 1
                    shred_leads.append(lead)
                    if lead > 1000:
                        shred_outliers_gt1s += 1

            mr = rec.get("meta_res") if isinstance(rec.get("meta_res"), dict) else {}
            rm = safe_int(mr.get("ready_ms")) if mr.get("done") else None
            if mr.get("done"):
                meta_done += 1
                if rm is not None and rm > 0:
                    meta_ready_ms.append(rm)
            if dev_sell_ms is not None:
                dev_sell_window += 1
                dev_first_sell_ms.append(dev_sell_ms)
                if rm is not None and rm > 0:
                    race_both += 1
                    if dev_sell_ms < rm:
                        race_dev_before_meta += 1
                    elif dev_sell_ms == rm:
                        race_tie_same_ms += 1
                    else:
                        race_meta_before_dev += 1

            for c in latencies:
                bs = buckets[c]
                observed_before = False
                last_before_ms = None
                last_valid_p = None
                first_after_ms = None
                first_after_p = None
                cnt_before = 0
                traders = set()
                crossed = False

                for rms, _seq, p, sl, sg, _is_dev in parsed_swaps:
                    if rms <= c:
                        observed_before = True
                        last_before_ms = rms
                        cnt_before += 1
                        if sg:
                            traders.add(sg)
                        if p is not None and p > 0:
                            last_valid_p = p
                        if cslot > 0 and sl > cslot:
                            crossed = True
                    else:
                        if first_after_ms is None:
                            first_after_ms = rms
                            first_after_p = p if (p is not None and p > 0) else None
                        break

                if observed_before:
                    bs["observed_swap_count"] += 1
                else:
                    bs["no_swaps_yet"] += 1

                if last_valid_p is not None:
                    bs["valid_price_count"] += 1

                if first_after_ms is not None:
                    bs["next_swap_count"] += 1
                    bs["wait_to_next_ms"].append(first_after_ms - c)
                    bs["obs_gap_from_create_ms"].append(first_after_ms - (last_before_ms if last_before_ms is not None else 0))
                    if last_before_ms is not None:
                        bs["paired_gap_count"] += 1
                        bs["obs_gap_paired_ms"].append(first_after_ms - last_before_ms)
                    if cp is not None and first_after_p is not None:
                        bs["after_moves"].append(round(abs((first_after_p - cp) / cp * 100.0), 4))

                bs["swaps_before_sum"] += cnt_before
                bs["traders_before_sum"] += len(traders)
                if crossed:
                    bs["crossed_slot"] += 1
                if dev_sell_ms is not None and dev_sell_ms <= c:
                    bs["dev_sold_by"] += 1

                if observed_before:
                    if cp is not None and last_valid_p is not None:
                        bs["valid_move_count"] += 1
                        rel = (last_valid_p - cp) / cp * 100.0
                        ab = abs(rel)
                        bs["abs_moves"].append(round(ab, 4))
                        if ab >= 1.0:
                            bs["abs_move_ge1"] += 1
                            if rel >= 1.0:
                                bs["up_ge1"] += 1
                            else:
                                bs["down_ge1"] += 1
                        if ab >= 5.0:
                            bs["abs_move_ge5"] += 1
                        if ab >= 10.0:
                            bs["abs_move_ge10"] += 1
                    else:
                        bs["uncomputable_move_count"] += 1

    rows_out = []
    for c in latencies:
        bs = buckets[c]
        am = pct_summary(bs["abs_moves"], (50, 75, 90, 95))
        af = pct_summary(bs["after_moves"], (50, 90))
        wt = pct_summary(bs["wait_to_next_ms"], (50, 90))
        gp = pct_summary(bs["obs_gap_paired_ms"], (50, 90))
        gc = pct_summary(bs["obs_gap_from_create_ms"], (50, 90))

        def ratio_pct(num, den):
            return round(num * 100.0 / den, 2) if den > 0 else None

        rows_out.append(
            {
                "latency_ms": c,
                "observed_swap_count": bs["observed_swap_count"],
                "active_pools": bs["observed_swap_count"],
                "active_pct": ratio_pct(bs["observed_swap_count"], matched_pools),
                "no_swaps_yet_pct": ratio_pct(bs["no_swaps_yet"], matched_pools),
                "valid_price_count": bs["valid_price_count"],
                "valid_move_count": bs["valid_move_count"],
                "uncomputable_move_count": bs["uncomputable_move_count"],
                "next_swap_count": bs["next_swap_count"],
                "paired_gap_count": bs["paired_gap_count"],
                "avg_swaps_before": round(bs["swaps_before_sum"] / matched_pools, 3) if matched_pools > 0 else None,
                "avg_traders_before": round(bs["traders_before_sum"] / matched_pools, 3) if matched_pools > 0 else None,
                "crossed_slot_pct": ratio_pct(bs["crossed_slot"], matched_pools),
                "dev_sold_by_pct": ratio_pct(bs["dev_sold_by"], matched_pools),
                "move_ge1_pct_all": ratio_pct(bs["abs_move_ge1"], matched_pools),
                "move_ge5_pct_all": ratio_pct(bs["abs_move_ge5"], matched_pools),
                "move_ge10_pct_all": ratio_pct(bs["abs_move_ge10"], matched_pools),
                "move_ge1_pct_valid_price": ratio_pct(bs["abs_move_ge1"], bs["valid_move_count"]),
                "move_ge5_pct_valid_price": ratio_pct(bs["abs_move_ge5"], bs["valid_move_count"]),
                "up_ge1_count": bs["up_ge1"],
                "down_ge1_count": bs["down_ge1"],
                "before_abs_move_p50_pct": am.get("p50"),
                "before_abs_move_p90_pct": am.get("p90"),
                "after_first_abs_move_p50_pct": af.get("p50"),
                "wait_to_next_p50_ms": wt.get("p50"),
                "wait_to_next_p90_ms": wt.get("p90"),
                "obs_gap_paired_p50_ms": gp.get("p50"),
                "obs_gap_paired_p90_ms": gp.get("p90"),
                "obs_gap_from_create_p50_ms": gc.get("p50"),
            }
        )

    shred_trimmed = [x for x in shred_leads if 0 <= x <= 1000]
    meta_at_or_before = race_meta_before_dev + race_tie_same_ms
    return {
        "input_file": str(path),
        "quote_filter": quote_filter,
        "dates_seen": sorted(dates_seen),
        "audit": {
            "total_lines": total_lines,
            "malformed_lines": malformed_lines,
            "malformed_swaps": malformed_swaps,
            "missing_rel_ms_swaps": missing_rel_ms_swaps,
            "negative_rel_ms_swaps": negative_rel_ms_swaps,
            "matched_pools": matched_pools,
            "unique_mints": len(unique_mints),
            "duplicate_mints": duplicate_mints,
            "pools_with_swaps": pools_with_swaps,
            "total_swaps": total_swaps,
            "out_of_order_pools": out_of_order_pools,
            "same_ms_swaps": same_ms_swaps,
            "missing_create_price": missing_create_price,
        },
        "shred_lead": {
            "detected_pools": shred_detected,
            "coverage_pct": round(shred_detected * 100.0 / matched_pools, 2) if matched_pools > 0 else None,
            "raw_ms": pct_summary(shred_leads),
            "trimmed_0_1000ms": pct_summary(shred_trimmed),
            "outliers_gt_1000ms": shred_outliers_gt1s,
        },
        "metadata_vs_creator_sell": {
            "window_note": "Observed within the recorded launch window (~33s capture horizon in this archive, capped at <=60s by the analysis). Absence of a recorded sale does not establish that the creator held for 60 seconds.",
            "meta_done_pools": meta_done,
            "meta_ready_ms": pct_summary(meta_ready_ms),
            "dev_sold_in_window_pools": dev_sell_window,
            "dev_first_sell_ms": pct_summary(dev_first_sell_ms),
            "both_observed_pools": race_both,
            "dev_sold_before_meta_ready": race_dev_before_meta,
            "dev_sold_same_ms_as_meta_ready": race_tie_same_ms,
            "meta_ready_before_dev_sold": race_meta_before_dev,
            "dev_sold_before_meta_ready_pct": round(race_dev_before_meta * 100.0 / race_both, 2) if race_both > 0 else None,
            "meta_ready_at_or_before_dev_sold_pct": round(meta_at_or_before * 100.0 / race_both, 2) if race_both > 0 else None,
        },
        "latency_buckets": rows_out,
    }


def export_ticks_parquet(in_path: Path, out_parquet: Path, quote_filter="ALL"):
    """Convert nested JSONL.GZ swaps into a flat tick-level Parquet file using optional DuckDB.

    Honors --quote filtering and preserves shred_detected to distinguish unmatched pools from 0ms lead.
    """
    try:
        import duckdb
    except ImportError as exc:
        raise RuntimeError("DuckDB is required for --export-ticks: pip install duckdb") from exc

    quote_filter = quote_filter.upper().strip()
    out_parquet.parent.mkdir(parents=True, exist_ok=True)
    rows_written = 0
    with tempfile.TemporaryDirectory(prefix="solnook_ticks_") as tmpdir:
        tmp_ndjson = Path(tmpdir) / "ticks.ndjson"
        with open_jsonl(in_path) as fin, open(tmp_ndjson, "w", encoding="utf-8") as fout:
            for line in fin:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except Exception:
                    continue
                if not isinstance(rec, dict):
                    continue
                is_sol = bool(rec.get("is_regular_sol"))
                if quote_filter == "SOL" and not is_sol:
                    continue
                if quote_filter == "NONSOL" and is_sol:
                    continue
                mint = rec.get("mint") if isinstance(rec.get("mint"), str) else ""
                cslot = safe_int(rec.get("create_slot")) or 0
                quote = rec.get("quote_name") if isinstance(rec.get("quote_name"), str) else ("SOL" if is_sol else "OTHER")
                shred_det = bool(rec.get("shred_detected"))
                shred_lead = safe_int(rec.get("shred_lead_ms")) if shred_det else None
                raw_swaps = rec.get("swaps")
                if not isinstance(raw_swaps, list):
                    continue
                for seq, sw in enumerate(raw_swaps):
                    if not isinstance(sw, dict):
                        continue
                    rms = safe_int(sw.get("rel_ms"))
                    if rms is None or rms < 0:
                        continue
                    row = {
                        "mint": mint,
                        "event_seq": seq,
                        "create_slot": cslot,
                        "swap_slot": safe_int(sw.get("slot")) or 0,
                        "rel_ms": rms,
                        "price": safe_float(sw.get("price")),
                        "quote_after": safe_int(sw.get("quote_after")) or 0,
                        "post_base": safe_int(sw.get("post_base")) or 0,
                        "is_buy": bool(sw.get("is_buy")),
                        "is_dev_sell": bool(sw.get("is_dev_sell")),
                        "signer": sw.get("signer") if isinstance(sw.get("signer"), str) else "",
                        "quote_name": quote,
                        "is_regular_sol": is_sol,
                        "shred_detected": shred_det,
                        "shred_lead_ms": shred_lead,
                    }
                    fout.write(json.dumps(row, separators=(",", ":")) + "\n")
                    rows_written += 1

        if rows_written == 0:
            raise RuntimeError("No valid tick rows matched for Parquet export.")
        with duckdb.connect(":memory:") as db:
            db.execute(
                "COPY (SELECT * FROM read_json_auto(?)) TO ? (FORMAT PARQUET, COMPRESSION ZSTD)",
                [str(tmp_ndjson), str(out_parquet)],
            )
    return rows_written


def fmt_pct(val, width=7):
    return f"{val:>{width - 1}.2f}%" if val is not None else f"{'N/A':>{width}}"


def fmt_ms(val, width=7):
    return f"{val:>{width - 2}}ms" if val is not None else f"{'N/A':>{width}}"


def print_report(res: dict, used_sample: bool = False, orig_latencies=None):
    aud = res["audit"]
    sh = res["shred_lead"]
    mr = res["metadata_vs_creator_sell"]
    dates_str = ",".join(res["dates_seen"]) if res["dates_seen"] else "unknown"
    print("=" * 104)
    print(f"SolNook Latency Replay | File: {res['input_file']} | Dates: {dates_str} | Quote: {res['quote_filter']}")
    print(
        f"Pools: {aud['matched_pools']:,} (unique: {aud['unique_mints']:,}, dups: {aud['duplicate_mints']}) | "
        f"Swaps: {aud['total_swaps']:,} | OOO pools: {aud['out_of_order_pools']} | Same-ms swaps: {aud['same_ms_swaps']:,} | "
        f"Malformed lines/swaps: {aud['malformed_lines']}/{aud['malformed_swaps']}"
    )
    print("=" * 104)
    print(
        f"{'Latency':>8} | {'Active':>7} | {'NoSwap':>7} | {'CrossS0':>7} | {'Dev<=t':>7} | "
        f"{'dP>=1%':>8} | {'dP>=5%':>8} | {'Med dP':>8} | {'WaitP50':>8} | {'PairGap':>8}"
    )
    print("-" * 104)
    for r in res["latency_buckets"]:
        print(
            f"{r['latency_ms']:>6}ms | {fmt_pct(r['active_pct'], 7)} | {fmt_pct(r['no_swaps_yet_pct'], 7)} | "
            f"{fmt_pct(r['crossed_slot_pct'], 7)} | {fmt_pct(r['dev_sold_by_pct'], 7)} | "
            f"{fmt_pct(r['move_ge1_pct_all'], 8)} | {fmt_pct(r['move_ge5_pct_all'], 8)} | "
            f"{fmt_pct(r['before_abs_move_p50_pct'], 8)} | {fmt_ms(r['wait_to_next_p50_ms'], 8)} | "
            f"{fmt_ms(r['obs_gap_paired_p50_ms'], 8)}"
        )
    print("-" * 104)
    raw = sh["raw_ms"]
    tr = sh["trimmed_0_1000ms"]
    if raw.get("n"):
        print(
            f"ShredStream Lead ({sh['detected_pools']:,} pools, {sh['coverage_pct']:.1f}% coverage): "
            f"P50={raw.get('p50')}ms | P90={raw.get('p90')}ms | P95={raw.get('p95')}ms | P99={raw.get('p99')}ms | "
            f"RawMean={raw.get('mean')}ms vs <=1s Mean={tr.get('mean')}ms (outliers>1s: {sh['outliers_gt_1000ms']})"
        )
    if mr["meta_ready_ms"].get("n"):
        print(
            f"Metadata Readiness (completed fetches, n={mr['meta_ready_ms']['n']:,}): "
            f"P50={mr['meta_ready_ms'].get('p50')}ms | P95={mr['meta_ready_ms'].get('p95')}ms"
        )
    if mr["dev_first_sell_ms"].get("n"):
        print(
            f"Creator First Sell (~33s capture window, n={mr['dev_first_sell_ms']['n']:,}): "
            f"P50={mr['dev_first_sell_ms'].get('p50')}ms | P10={mr['dev_first_sell_ms'].get('p10')}ms"
        )
    if mr["both_observed_pools"]:
        print(
            f"Head-to-Head Race (both observed, n={mr['both_observed_pools']:,}): "
            f"Dev<Meta: {mr['dev_sold_before_meta_ready']:,} ({mr['dev_sold_before_meta_ready_pct']:.2f}%), "
            f"Tie: {mr['dev_sold_same_ms_as_meta_ready']:,}, Meta<Dev: {mr['meta_ready_before_dev_sold']:,}"
        )
    print()
    print("Boundary: Observed Frankfurt clock state <= cutoff (not guaranteed execution fill price).")
    print("WaitP50 = first_after_ms - cutoff; PairGap = first_after_ms - last_before_ms (paired pools only).")
    if used_sample:
        if orig_latencies and len(orig_latencies) == 1:
            lat_arg = f"--latency {orig_latencies[0]}"
        elif orig_latencies:
            lat_arg = f"--latencies {','.join(str(x) for x in orig_latencies)}"
        else:
            lat_arg = "--latency 237"
        quote_arg = f" --quote {res['quote_filter']}" if res["quote_filter"] != "ALL" else ""
        print()
        print(f"You tested on the curated daily sample ({aud['matched_pools']:,} launches, dates: {dates_str}).")
        print("Replay the exact same command on the latest complete UTC archive day:")
        print("  One Full UTC Archive Day ($2 · SOL or USDC · No wallet connect):")
        print("  https://sol.ainook.app/day-pass?utm_source=github")
        print("After download, re-run with zero code changes:")
        print(f"  python3 latency_replay.py day.jsonl.gz {lat_arg}{quote_arg}")


def main():
    parser = argparse.ArgumentParser(description="SolNook Latency Replay for Pump.fun raw tick JSONL.GZ files.")
    parser.add_argument("file", nargs="?", help="Path to local .jsonl.gz or .jsonl tick archive")
    parser.add_argument("--sample", action="store_true", help="Use SolNook free daily latest-sample.jsonl.gz")
    parser.add_argument("--refresh-sample", action="store_true", help="Re-download latest-sample.jsonl.gz even if cached locally")
    parser.add_argument("--latency", type=int, default=None, help="Single bot latency cutoff in ms (e.g. 237)")
    parser.add_argument("--latencies", type=str, default=None, help="Comma-separated latency cutoffs in ms")
    parser.add_argument("--quote", choices=["ALL", "SOL", "NONSOL"], default="ALL", help="Quote asset filter")
    parser.add_argument("--json", dest="json_out", help="Write full JSON results to path")
    parser.add_argument("--csv", dest="csv_out", help="Write latency bucket table CSV to path")
    parser.add_argument("--export-ticks", dest="ticks_out", help="Export flat tick-level Parquet (requires duckdb)")
    parser.add_argument("--force", action="store_true", help="Allow overwriting existing output files (never overwrites input)")
    args = parser.parse_args()

    try:
        latencies = parse_latencies(args.latency, args.latencies)
    except ValueError as exc:
        parser.error(str(exc))

    used_sample = False
    if args.file:
        in_path = Path(args.file).expanduser().resolve(strict=True)
    elif args.sample:
        used_sample = True
        in_path = Path("latest-sample.jsonl.gz").resolve()
    else:
        parser.error("Provide a local .jsonl.gz file or pass --sample to fetch the free daily sample.")

    out_paths = []
    if args.json_out:
        out_paths.append(Path(args.json_out))
    if args.csv_out:
        out_paths.append(Path(args.csv_out))
    if args.ticks_out:
        out_paths.append(Path(args.ticks_out))
    try:
        validate_output_paths(in_path, out_paths, force=args.force)
    except (ValueError, FileExistsError) as exc:
        parser.error(str(exc))

    if used_sample and (args.refresh_sample or not in_path.exists()):
        print(f"Downloading free daily sample -> {in_path} ...", file=sys.stderr)
        download_sample(in_path)

    if args.ticks_out:
        out_pq = Path(args.ticks_out).expanduser().resolve()
        n = export_ticks_parquet(in_path, out_pq, quote_filter=args.quote)
        print(f"Exported {n:,} tick rows (quote={args.quote}) -> {out_pq}")

    res = analyze_file(in_path, latencies, quote_filter=args.quote)
    print_report(res, used_sample=used_sample, orig_latencies=latencies)

    if args.json_out:
        Path(args.json_out).expanduser().resolve().write_text(json.dumps(res, indent=2), encoding="utf-8")
    if args.csv_out:
        rows = res["latency_buckets"]
        if rows:
            with open(Path(args.csv_out).expanduser().resolve(), "w", newline="", encoding="utf-8") as cf:
                w = csv.DictWriter(cf, fieldnames=list(rows[0].keys()))
                w.writeheader()
                w.writerows(rows)


if __name__ == "__main__":
    main()
