---
schema: sanguine-bench/v1
case: fetch_20newsgroups_stripped
module: datasets
features: datasets.fetch_20newsgroups
workload: both halves of three groups without headers, footers and quotes, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 89489
heap_bytes_per_run: 177398440
---

# fetch_20newsgroups_stripped

both halves of three groups without headers, footers and quotes, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 41.68 | 41.3903 | 47.3567 | 56.1148 | 132.419 | 730.695 | 216.337 | 181.797 | 175.453 |
| sklearn | 5 | 814.981 | 805.457 | 822.414 | 809.027 | 99.3202 | 14629.5 | 3274.38 | 350.156 | 73.3438 |
| sklearn_1t | 5 | 801.15 | 798.891 | 812.029 | 802.649 | 99.9335 | 14656.9 | 3254.65 | 349.953 | 73.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.5533 | 19.2215 |
| cpu_ms | 14.4174 | 14.3037 |
| minstructions | 20.0214 | 20.0588 |
| peak_rss_mib | 1.92609 | 1.92497 |
| work_rss_mib | 0.418025 | 0.416689 |
