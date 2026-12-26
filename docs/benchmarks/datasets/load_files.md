---
schema: sanguine-bench/v1
case: load_files
module: datasets
features: datasets.load_files
workload: 4 folders of 100 files
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1313
heap_bytes_per_run: 2358168
---

# load_files

4 folders of 100 files

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 66 | 4.16829 | 4.145 | 6.1985 | 4.7459 | 104.202 | 73.1298 | 16.7137 | 9.57812 | 3.04688 |
| sklearn | 47 | 6.32217 | 6.13721 | 7.79458 | 0.890479 | 13.7336 | 106.058 | 19.0492 | 154.531 | 4.5 |
| sklearn_1t | 48 | 6.25519 | 6.14658 | 6.53704 | 0.365857 | 5.80657 | 104.075 | 17.1041 | 154.406 | 4.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.51673 | 1.50066 |
| cpu_ms | 0.187631 | 0.0770892 |
| minstructions | 1.45027 | 1.42315 |
| peak_rss_mib | 16.1338 | 16.1207 |
| work_rss_mib | 1.47692 | 1.42564 |
