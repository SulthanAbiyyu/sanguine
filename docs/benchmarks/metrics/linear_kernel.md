---
schema: sanguine-bench/v1
case: linear_kernel
module: metrics
features: metrics.pairwise.linear_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.55e-15
max_rel_error: 1.33e-15
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# linear_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 891 | 0.311916 | 0.259667 | 0.46675 | 1.91749 | 569.603 | 21.2086 | 5.86785 | 18.4531 | 16.25 |
| sklearn | 1947 | 0.153083 | 0.147916 | 0.158792 | 0.146418 | 95.1352 | 2.22768 | 0.537832 | 149.062 | 15.3281 |
| sklearn_1t | 1953 | 0.152333 | 0.147792 | 0.158709 | 0.1267 | 82.5744 | 2.24422 | 0.528433 | 148.781 | 14.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.490783 | 0.488378 |
| cpu_ms | 0.076359 | 0.0660756 |
| minstructions | 0.105037 | 0.105817 |
| peak_rss_mib | 8.0779 | 8.06266 |
| work_rss_mib | 0.943269 | 0.916346 |
