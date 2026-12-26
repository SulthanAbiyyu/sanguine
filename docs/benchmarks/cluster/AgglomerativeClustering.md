---
schema: sanguine-bench/v1
case: AgglomerativeClustering
module: cluster
features: cluster.AgglomerativeClustering
workload: 3000 rows, 10 columns, average linkage
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 197
heap_bytes_per_run: 73436528
---

# AgglomerativeClustering

3000 rows, 10 columns, average linkage

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.6242 | 19.0909 | 20.3491 | 33.8144 | 171.532 | 510.859 | 123.799 | 76.5 | 70.0625 |
| sklearn | 6 | 50.7385 | 50.4885 | 51.0588 | 44.5057 | 87.6625 | 1006.47 | 190.481 | 223.375 | 73.4531 |
| sklearn_1t | 6 | 50.5879 | 50.3257 | 51.1048 | 45.2837 | 89.4454 | 997.027 | 195.101 | 223.625 | 73.8438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.5855 | 2.57783 |
| cpu_ms | 1.31618 | 1.33918 |
| minstructions | 1.97016 | 1.95167 |
| peak_rss_mib | 2.91993 | 2.9232 |
| work_rss_mib | 1.04839 | 1.05397 |
