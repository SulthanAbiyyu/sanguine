---
schema: sanguine-bench/v1
case: cosine_similarity
module: metrics
features: metrics.pairwise.cosine_similarity
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 41
heap_bytes_per_run: 8350792
---

# cosine_similarity

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1000 | 0.297542 | 0.261125 | 0.326666 | 1.9156 | 638.694 | 21.507 | 5.80483 | 18.5 | 16.2969 |
| sklearn | 1204 | 0.248167 | 0.23675 | 0.25875 | 0.260708 | 104.726 | 3.6253 | 0.946913 | 148.844 | 14.9062 |
| sklearn_1t | 1191 | 0.250125 | 0.242125 | 0.260292 | 0.225025 | 89.3936 | 3.59399 | 0.916984 | 148.891 | 14.9219 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.834057 | 0.840638 |
| cpu_ms | 0.136098 | 0.11747 |
| minstructions | 0.168563 | 0.167108 |
| peak_rss_mib | 8.04561 | 8.04814 |
| work_rss_mib | 0.914669 | 0.915628 |
