---
schema: sanguine-bench/v1
case: label_ranking_loss
module: metrics
features: metrics.label_ranking_loss
workload: 5000 samples with 20 labels
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.91e-15
max_rel_error: 2.91e-15
heap_allocs_per_run: 2
heap_bytes_per_run: 392
---

# label_ranking_loss

5000 samples with 20 labels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 281 | 1.06075 | 1.00988 | 1.16054 | 1.06925 | 100.048 | 11.7991 | 4.28145 | 4.15625 | 0.046875 |
| sklearn | 9 | 33.5785 | 32.9879 | 33.9517 | 25.8676 | 77.0214 | 631.889 | 116.01 | 133.891 | 0 |
| sklearn_1t | 6 | 52.4715 | 39.8302 | 87.2345 | 55.0951 | 98.0202 | 641.481 | 195.623 | 135.375 | 0.78125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 31.6554 | 49.4664 |
| cpu_ms | 24.1923 | 51.527 |
| minstructions | 53.5539 | 54.3669 |
| peak_rss_mib | 32.2143 | 32.5714 |
| work_rss_mib | 0 | 16.6667 |
