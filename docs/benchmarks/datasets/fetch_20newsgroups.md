---
schema: sanguine-bench/v1
case: fetch_20newsgroups
module: datasets
features: datasets.fetch_20newsgroups
workload: 11314 messages, mixed, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 75363
heap_bytes_per_run: 161642028
---

# fetch_20newsgroups

11314 messages, mixed, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 41.3307 | 40.97 | 49.4188 | 54.3954 | 125.357 | 575.618 | 211.36 | 192.578 | 186.234 |
| sklearn | 7 | 49.71 | 49.4865 | 51.0536 | 45.6551 | 91.4712 | 531.43 | 191.428 | 276.922 | 0.140625 |
| sklearn_1t | 6 | 52.5169 | 51.0121 | 55.0394 | 43.4176 | 82.6326 | 511.529 | 182.213 | 276.75 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.20274 | 1.27065 |
| cpu_ms | 0.83932 | 0.798185 |
| minstructions | 0.923234 | 0.888661 |
| peak_rss_mib | 1.43797 | 1.43708 |
| work_rss_mib | 0.000755097 | 0 |
