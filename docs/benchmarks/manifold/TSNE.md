---
schema: sanguine-bench/v1
case: TSNE
module: manifold
features: manifold.TSNE
workload: 2000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.005
max_abs_error: 6.88e-06
max_rel_error: 6.88e-06
heap_allocs_per_run: 120226
heap_bytes_per_run: 527165248
---

# TSNE

2000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 338.49 | 337.475 | 338.776 | 1308.08 | 386.801 | 21987.9 | 4563.52 | 23.5156 | 16.9688 |
| sklearn | 5 | 2214.67 | 2191.84 | 2245.47 | 21456.9 | 967.024 | 255902 | 64709.9 | 263.188 | 109.016 |
| sklearn_1t | 5 | 4415.82 | 4396.41 | 4465.28 | 4421.11 | 99.9676 | 90031.9 | 17773.9 | 261.281 | 107.031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.54281 | 13.0457 |
| cpu_ms | 16.4033 | 3.37984 |
| minstructions | 11.6383 | 4.09462 |
| peak_rss_mib | 11.192 | 11.111 |
| work_rss_mib | 6.42449 | 6.30755 |
