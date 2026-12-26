---
schema: sanguine-bench/v1
case: smacof
module: manifold
features: manifold.smacof
workload: 1000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8482
heap_bytes_per_run: 91900864
---

# smacof

1000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 18.9235 | 18.7156 | 19.5527 | 159.544 | 841.105 | 2494.16 | 503.808 | 30.7344 | 24.2344 |
| sklearn | 5 | 189.078 | 188.292 | 189.485 | 195.113 | 103.268 | 2732.49 | 761.461 | 205.375 | 51.4219 |
| sklearn_1t | 5 | 190.553 | 189.67 | 211.726 | 183.632 | 94.3432 | 2791.37 | 747.923 | 204.625 | 50.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.99169 | 10.0696 |
| cpu_ms | 1.22294 | 1.15098 |
| minstructions | 1.09556 | 1.11916 |
| peak_rss_mib | 6.68226 | 6.65785 |
| work_rss_mib | 2.12186 | 2.09413 |
