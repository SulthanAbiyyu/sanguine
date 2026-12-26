---
schema: sanguine-bench/v1
case: resample
module: utils
features: utils.resample
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 4
heap_bytes_per_run: 1765600
---

# resample

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2107 | 0.140125 | 0.135042 | 0.152916 | 0.142422 | 100.074 | 3.44539 | 0.573981 | 11.2344 | 3.60938 |
| sklearn | 868 | 0.34025 | 0.324875 | 0.37125 | 0.31855 | 92.173 | 5.85228 | 1.30306 | 136.703 | 2.39062 |
| sklearn_1t | 858 | 0.344291 | 0.327917 | 0.37425 | 0.289043 | 82.6575 | 5.87326 | 1.24223 | 136.656 | 1.48438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.42819 | 2.45703 |
| cpu_ms | 2.23667 | 2.02949 |
| minstructions | 1.69858 | 1.70467 |
| peak_rss_mib | 12.1683 | 12.1641 |
| work_rss_mib | 0.662338 | 0.411255 |
