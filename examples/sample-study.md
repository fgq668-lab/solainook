# Would your Pump.fun filter survive a different sample?

**70 out of 100** flagged launches had a creator-wallet sale within 60 seconds in the free sample. Among the other 400, it was **190 out of 400**. Does that gap hold for an entire day? The daily totals alone cannot answer it.

[Run the free check in Colab](https://colab.research.google.com/github/fgq668-lab/solainook/blob/main/examples/check_sample.ipynb) · [Read the Python](check_sample.py) · [Check your own mints](https://sol.ainook.app/?utm_source=github_case#check)

## Start with the denominators

December 12, 2026 UTC. SolNook flags a launch when the first slot has at least four buys **or** a bundle share of at least 30%. That rule does not establish common ownership or misconduct.

| Measure | Curated sample · 500 rows | [Daily report](https://sol.ainook.app/api/v1/daily/2026-12-12) · 49,034 launches |
|---|---:|---:|
| Non-SOL quote | 145 (29.00%) | 5,160 (10.52%) |
| First-slot flag | 100 (20.00%) | 6,536 (13.33%) |
| Creator sold within 60s | 260 (52.00%) | 26,951 (54.96%) |

Dates refer to the archive label. Two of the 500 rows have creation times just before midnight UTC on December 11. The daily report groups by creation time. We keep all 500 file rows for reproducibility. The sample favors non-SOL and social launches. Use it to test your pipeline. The creator measure counts the issuing wallet only. It is a historical outcome, and the first slot must finish before the flag is known. This comparison measures neither trading returns nor causation. The script ignores legacy creator-history snapshots.

The [free file](https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks/blob/69e9305333648ae3077bd8611caec2b532b78509/2026-12-12-sample.parquet) is pinned by SHA-256. The archive listing for this date reported 49,031 rows. That differs from the live counter by three. The reason is unconfirmed. The table uses the public report, and the script counts rows in each file independently.

## Try your own threshold

Run from the repository root with Python 3.10 or later. The demo downloads the free sample and the daily totals. No SolNook login or wallet required.

```sh
python -m pip install "duckdb>=1.4,<3"
python examples/check_sample.py
```

**Need the two groups for an entire day?** [Get the latest archived day for $2](https://sol.ainook.app/datasets?utm_source=github_case#pricing). Check the available date before buying. The pass follows the latest archive and does not reserve December 12. You can also use a compatible Parquet file you already have.

After downloading, save the single-day file as `day.parquet`. These commands work locally without uploading your data. Compare the original rule with a stricter one on the same file.

```sh
python examples/check_sample.py day.parquet
python examples/check_sample.py day.parquet --buys 6 --share 40
```

Compare the flagged and unflagged counts as well as their rates. If the date changes, the mix of launches can change too. Treat a thin group as a reason to collect more days.
