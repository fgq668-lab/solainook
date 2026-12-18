#!/usr/bin/env python3
"""
1-line DuckDB empirical comparison over SolNook's free 24h unbiased Apache Parquet sample:
Blind Buy benchmark vs SolNook Anti-Rug Filtered pools (low Block-0 bundle + no recycled tweet).
"""
import duckdb

PARQUET_URL = "https://pub-c0f93c25ef004ff599ef1c410eaf27f6.r2.dev/samples/latest-sample.parquet"

def main():
    print(f"Querying remote SolNook Parquet sample: {PARQUET_URL}\n")
    duckdb.sql(f"""
        WITH base AS (
            SELECT * FROM read_parquet('{PARQUET_URL}')
        ),
        cohorts AS (
            SELECT '1. Blind Buy (All Unbiased Pools)' AS cohort, * FROM base
            UNION ALL
            SELECT '2. SolNook Anti-Rug Filter' AS cohort, * FROM base
            WHERE TRUE
              AND create_open_usd >= 75
              AND s0_buy_count <= 3
              AND s0_bundle_share_pct <= 25
              AND tweet_status <> 'STALE_RECYCLED'
            UNION ALL
            SELECT '3. CreateV2 Non-SOL Quote Pools' AS cohort, * FROM base
            WHERE NOT is_regular_sol
        )
        SELECT
            cohort,
            COUNT(*) AS pools,
            ROUND(AVG(CASE WHEN dev_sold_within_60s THEN 100.0 ELSE 0.0 END), 1) AS dev_dump_60s_pct,
            ROUND(AVG(s0_bundle_share_pct), 1) AS avg_s0_bundle_pct,
            ROUND(PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY shred_lead_ms) FILTER (WHERE shred_detected), 0) AS shred_p50_ms,
            ROUND(PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY shred_lead_ms) FILTER (WHERE shred_detected), 0) AS shred_p95_ms,
            ROUND(AVG(max_return_x), 2) AS avg_max_x,
            ROUND(AVG(end_return_x), 2) AS avg_end_x
        FROM cohorts
        GROUP BY cohort
        ORDER BY cohort
    """).show()

if __name__ == "__main__":
    main()
