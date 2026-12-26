---
schema: sanguine-bench/v1
case: sample_without_replacement
module: utils
features: utils.random.sample_without_replacement
workload: 5000 of 1000000
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 45
heap_bytes_per_run: 332064
---

# sample_without_replacement

5000 of 1000000

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.02625 | 0.025125 | 0.026875 | 0.0264275 | 100.121 | 0.690297 | 0.106534 | 7.04688 | 0.96875 |
| sklearn | 77 | 3.90529 | 3.73442 | 4.0325 | 3.26421 | 83.5277 | 91.3087 | 14.1441 | 134.281 | 0 |
| sklearn_1t | 78 | 3.8436 | 3.72917 | 3.94833 | 3.22003 | 83.6574 | 91.8865 | 13.8244 | 134.984 | 0.578125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 148.773 | 146.423 |
| cpu_ms | 123.516 | 121.844 |
| minstructions | 132.275 | 133.112 |
| peak_rss_mib | 19.0554 | 19.1552 |
| work_rss_mib | 0 | 0.596774 |
