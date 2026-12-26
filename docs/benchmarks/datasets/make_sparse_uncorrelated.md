---
schema: sanguine-bench/v1
case: make_sparse_uncorrelated
module: datasets
features: datasets.make_sparse_uncorrelated
workload: 100000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.55e-15
max_rel_error: 1.9e-15
heap_allocs_per_run: 30
heap_bytes_per_run: 10405808
---

# make_sparse_uncorrelated

100000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 52 | 5.81998 | 5.70212 | 6.09187 | 5.82762 | 99.6777 | 112.699 | 23.5008 | 16.2188 | 10.1094 |
| sklearn | 27 | 11.5038 | 11.2964 | 11.7137 | 7.85054 | 68.1864 | 163.24 | 36.6985 | 151.422 | 7.46875 |
| sklearn_1t | 27 | 11.3474 | 11.2683 | 12.0388 | 7.79736 | 68.1774 | 165.92 | 37.2039 | 151.188 | 7.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.97661 | 1.94974 |
| cpu_ms | 1.34712 | 1.338 |
| minstructions | 1.44846 | 1.47224 |
| peak_rss_mib | 9.33622 | 9.32177 |
| work_rss_mib | 0.738794 | 0.731066 |
