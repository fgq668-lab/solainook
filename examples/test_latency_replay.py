#!/usr/bin/env python3
"""Targeted unit tests for SolNook Latency Replay CLI & edge cases."""

import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import latency_replay as lr


class LatencyReplayTest(unittest.TestCase):
    def _write_lines(self, tmpdir: Path, name: str, lines: list[str]) -> Path:
        fp = tmpdir / name
        with gzip.open(fp, "wt", encoding="utf-8") as f:
            for ln in lines:
                f.write(ln + "\n")
        return fp

    def test_same_ms_order_and_out_of_order_sorting(self):
        with tempfile.TemporaryDirectory() as td:
            recs = [
                # Normal order with same-ms swaps: last same-ms swap (0.90) must win at 200ms
                {
                    "mint": "MintA",
                    "is_regular_sol": True,
                    "quote_name": "SOL",
                    "create_slot": 100,
                    "create_at_utc": "2026-12-17T01:00:00Z",
                    "create_price": 1.0,
                    "shred_detected": True,
                    "shred_lead_ms": 3,
                    "meta_res": {"done": True, "ready_ms": 250},
                    "swaps": [
                        {"slot": 100, "rel_ms": 50, "price": 1.02, "is_buy": True, "is_dev_sell": False, "signer": "S1"},
                        {"slot": 101, "rel_ms": 200, "price": 1.08, "is_buy": True, "is_dev_sell": False, "signer": "S2"},
                        {"slot": 101, "rel_ms": 200, "price": 0.90, "is_buy": False, "is_dev_sell": True, "signer": "DevA"},
                        {"slot": 102, "rel_ms": 500, "price": 0.85, "is_buy": False, "is_dev_sell": False, "signer": "S3"},
                    ],
                },
                # Out-of-order swaps: 600ms (2.20) appears before 300ms (2.05); create_price=2.0
                # After sorting: at 200ms, first_after is 300ms (move = +2.5%), wait=100ms.
                # At 600ms, last_before is 600ms (2.20 -> +10.0%).
                {
                    "mint": "MintB",
                    "is_regular_sol": False,
                    "quote_name": "USDC",
                    "create_slot": 200,
                    "create_at_utc": "2026-12-17T02:00:00Z",
                    "create_price": 2.0,
                    "shred_detected": True,
                    "shred_lead_ms": 5000,
                    "meta_res": {"done": True, "ready_ms": 300},
                    "swaps": [
                        {"slot": 202, "rel_ms": 600, "price": 2.20, "is_buy": True, "is_dev_sell": False, "signer": "S4"},
                        {"slot": 201, "rel_ms": 300, "price": 2.05, "is_buy": True, "is_dev_sell": True, "signer": "DevB"},
                    ],
                },
            ]
            fp = self._write_lines(Path(td), "ooo.jsonl.gz", [json.dumps(r) for r in recs])
            res = lr.analyze_file(fp, [200, 600], quote_filter="ALL")

            self.assertEqual(res["audit"]["matched_pools"], 2)
            self.assertEqual(res["audit"]["out_of_order_pools"], 1)
            self.assertEqual(res["audit"]["same_ms_swaps"], 1)

            # Metadata race: MintA dev=200 < meta=250 (dev_before); MintB dev=300 == meta=300 (tie!)
            mr = res["metadata_vs_creator_sell"]
            self.assertEqual(mr["both_observed_pools"], 2)
            self.assertEqual(mr["dev_sold_before_meta_ready"], 1)
            self.assertEqual(mr["dev_sold_same_ms_as_meta_ready"], 1)
            self.assertEqual(mr["meta_ready_before_dev_sold"], 0)
            self.assertEqual(mr["dev_sold_before_meta_ready_pct"], 50.0)
            self.assertEqual(mr["meta_ready_at_or_before_dev_sold_pct"], 50.0)

            b200, b600 = res["latency_buckets"]
            # At 200ms: MintA last_before=0.90 (-10% -> down_ge1=1), first_after=500ms (wait=300, paired_gap=300)
            # MintB has no swap <=200ms, first_after=300ms (price=2.05 -> +2.5% move, wait=100ms, not paired)
            self.assertEqual(b200["observed_swap_count"], 1)
            self.assertEqual(b200["down_ge1_count"], 1)
            self.assertEqual(b200["up_ge1_count"], 0)
            self.assertEqual(b200["before_abs_move_p50_pct"], 10.0)
            self.assertEqual(b200["paired_gap_count"], 1)
            self.assertEqual(b200["obs_gap_paired_p50_ms"], 300)
            self.assertEqual(b200["next_swap_count"], 2)
            self.assertEqual(b200["wait_to_next_p50_ms"], 100)  # sorted [100, 300], ceil(0.5*2)-1 = 0 -> 100

            # Isolate MintB alone to assert exact after-first move at 200ms (2.5%) & before move at 600ms (10.0%)
            res_ns = lr.analyze_file(fp, [200, 600], quote_filter="NONSOL")
            nb200, nb600 = res_ns["latency_buckets"]
            self.assertEqual(nb200["after_first_abs_move_p50_pct"], 2.5)
            self.assertIsNone(nb200["before_abs_move_p50_pct"])
            self.assertIsNone(nb200["obs_gap_paired_p50_ms"])
            self.assertEqual(nb200["wait_to_next_p50_ms"], 100)
            self.assertEqual(nb600["before_abs_move_p50_pct"], 10.0)
            self.assertIsNone(nb600["wait_to_next_p50_ms"])

    def test_missing_values_nonpositive_price_malformed_and_negative_rel_ms(self):
        with tempfile.TemporaryDirectory() as td:
            lines = [
                "{not valid json",
                "[1, 2, 3]",
                json.dumps({
                    "mint": "MintZeroPrice",
                    "is_regular_sol": True,
                    "create_price": 0.0,
                    "create_slot": 10,
                    "swaps": [
                        {"slot": 10, "rel_ms": None, "price": 1.0, "is_buy": True},
                        {"slot": 10, "rel_ms": -5, "price": 1.0, "is_dev_sell": True},
                        {"slot": 10, "rel_ms": 100, "price": 0.0, "is_buy": True},
                        "bad_swap_entry",
                    ],
                }),
                json.dumps({
                    "mint": "MintNoSwaps",
                    "is_regular_sol": True,
                    "create_price": 1.0,
                    "create_slot": 20,
                    "swaps": None,
                }),
            ]
            fp = self._write_lines(Path(td), "edge.jsonl.gz", lines)
            res = lr.analyze_file(fp, [200], quote_filter="ALL")

            aud = res["audit"]
            self.assertEqual(aud["malformed_lines"], 2)
            self.assertEqual(aud["malformed_swaps"], 1)
            self.assertEqual(aud["missing_rel_ms_swaps"], 1)
            self.assertEqual(aud["negative_rel_ms_swaps"], 1)
            self.assertEqual(aud["missing_create_price"], 1)
            self.assertEqual(aud["matched_pools"], 2)

            b = res["latency_buckets"][0]
            # MintZeroPrice had 1 valid-timestamp swap at 100ms, but price=0 & create_price=0 -> uncomputable move
            self.assertEqual(b["observed_swap_count"], 1)
            self.assertEqual(b["valid_price_count"], 0)
            self.assertEqual(b["valid_move_count"], 0)
            self.assertEqual(b["uncomputable_move_count"], 1)
            self.assertEqual(b["dev_sold_by_pct"], 0.0)  # negative rel_ms dev sell ignored!
            self.assertIsNone(b["before_abs_move_p50_pct"])
            self.assertIsNone(b["move_ge1_pct_valid_price"])
            self.assertIsNone(b["wait_to_next_p50_ms"])
            self.assertIsNone(b["obs_gap_paired_p50_ms"])

    def test_output_path_safety_guards(self):
        with tempfile.TemporaryDirectory() as td:
            in_fp = Path(td) / "input.jsonl.gz"
            in_fp.write_bytes(b"")
            existing_out = Path(td) / "out.json"
            existing_out.write_text("{}", encoding="utf-8")

            # Must refuse overwriting input even with force=True
            with self.assertRaises(ValueError):
                lr.validate_output_paths(in_fp, [in_fp], force=True)

            # Must refuse overwriting existing output unless force=True
            with self.assertRaises(FileExistsError):
                lr.validate_output_paths(in_fp, [existing_out], force=False)

            # Must allow with force=True
            lr.validate_output_paths(in_fp, [existing_out], force=True)

            # Must refuse duplicate output paths
            out2 = Path(td) / "same.out"
            with self.assertRaises(ValueError):
                lr.validate_output_paths(in_fp, [out2, out2], force=True)


if __name__ == "__main__":
    unittest.main()
