# 152 live trades. How much did one day matter?

We made 222 attempts across new Solana launches. The internal trading ledger finished up 0.2092 SOL. Remove the best day and the gain falls to 0.0173 SOL. **One day accounted for 91.7% of the result.**

We traded through a private system that looks at early buying activity and limits entry prices. We used SolNook afterwards to review outcomes. The records span December 7–13, 2026 (UTC+8), including pauses, partial days, and changes in both rules and order size. Figures are rounded and exclude infrastructure costs.

## Keep the losses and reverts

| Outcome | Count | Net SOL |
|---|---:|---:|
| Profitable trades | 84 | +1.1033 |
| Losing trades | 68 | −0.8910 |
| Reverted attempts | 70 | −0.0031 |
| All attempts | 222 | +0.2092 |

We counted each buy signature once. The net figure measures wallet balance changes after execution costs. We reconciled the total with the internal ledger. There was no independent chain audit.

Removing the three largest wins leaves +0.0652 SOL. Removing the best day leaves +0.0173 SOL. Each exercise starts from the original 222 attempts. The second question exposed how concentrated the result was.

## A question you can ask of your own trades

Did the issuing wallet sell within 60 seconds of launch? We matched the token addresses against local launch archives and used SolNook 1.9 to compute this field. The following comparison covers only the 152 completed trades.

| Creator wallet sale | Trades | Profitable | Net SOL |
|---|---:|---:|---:|
| Observed within 60 seconds | 117 | 63 | +0.0848 |
| No sale observed in that window | 35 | 21 | +0.1275 |

The smaller group contributed about 60% of the net gain on completed trades. The groups differ in trade size, market conditions and rules. More importantly, the next 60 seconds are unknown at launch. Using this outcome as an entry condition would leak future information into a backtest.

## Try the analysis locally

Prepare one CSV row per settled attempt. Use a local ID, token mint, status (filled or reverted) and the signed wallet change in lamports including costs. Leave out private keys and transaction signatures.

```csv
trade_id,mint,status,net_lamports
```

[Download review_fills.py](https://sol.ainook.app/research/review_fills.py) and use one Parquet file matching the dates of your trades.

```sh
python -m pip install duckdb
python review_fills.py trades.csv day.parquet
```

The script separates unmatched fills from launches with no observed sale. It prints aggregate counts and net changes on your computer. The [free sample](https://huggingface.co/datasets/fengwbd/solana-pumpfun-unbiased-ticks) is useful for checking the input format. If you need broader coverage, check the available date before buying a $2 day pass.

[Open the review and check the latest archive](https://sol.ainook.app/research/152-fills?utm_source=github_fills#review)

The data pass does not contain our trades, signals or private execution system. You can repeat the analysis on your own data. This short historical result cannot predict future gains.
