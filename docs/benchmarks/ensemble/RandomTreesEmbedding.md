---
schema: sanguine-bench/v1
case: RandomTreesEmbedding
module: ensemble
features: ensemble.RandomTreesEmbedding
workload: 50000 rows, 20 columns, 100 trees of depth 5, fit and transform
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1910
heap_bytes_per_run: 264397958
---

# RandomTreesEmbedding

50000 rows, 20 columns, 100 trees of depth 5, fit and transform

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 51.331 | 47.6209 | 56.3357 | 321.914 | 626.043 | 4043.7 | 1072.67 | 231.719 | 216.797 |
| sklearn | 5 | 385.457 | 343.566 | 487.293 | 392.818 | 99.5538 | 5351.22 | 1504.16 | 430.875 | 270.094 |
| sklearn_1t | 5 | 334.321 | 332.708 | 349.024 | 335.644 | 99.5785 | 5349.74 | 1359.42 | 418.375 | 257.312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.50925 | 6.51305 |
| cpu_ms | 1.22025 | 1.04265 |
| minstructions | 1.32335 | 1.32298 |
| peak_rss_mib | 1.85947 | 1.80553 |
| work_rss_mib | 1.24584 | 1.18688 |
