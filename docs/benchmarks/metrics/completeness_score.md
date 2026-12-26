---
schema: sanguine-bench/v1
case: completeness_score
module: metrics
features: metrics.completeness_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# completeness_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 463 | 0.601875 | 0.585875 | 0.997041 | 0.628651 | 97.016 | 10.3233 | 2.43482 | 7.46875 | 1.29688 |
| sklearn | 46 | 6.59248 | 6.37808 | 6.83908 | 6.91787 | 104.954 | 78.3595 | 27.4321 | 139.062 | 4.84375 |
| sklearn_1t | 48 | 6.29475 | 6.21729 | 6.61396 | 4.43967 | 69.9497 | 77.5849 | 20.4996 | 138.047 | 3.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.9532 | 10.4586 |
| cpu_ms | 11.0043 | 7.06222 |
| minstructions | 7.59059 | 7.51555 |
| peak_rss_mib | 18.6192 | 18.4833 |
| work_rss_mib | 3.73494 | 3.06024 |
