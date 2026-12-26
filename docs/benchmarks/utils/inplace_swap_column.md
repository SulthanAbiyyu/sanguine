---
schema: sanguine-bench/v1
case: inplace_swap_column
module: utils
features: utils.sparsefuncs.inplace_swap_column
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14
heap_bytes_per_run: 524392
---

# inplace_swap_column

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2031 | 0.146666 | 0.111875 | 0.163167 | 0.662254 | 448.68 | 6.41046 | 2.1189 | 54.0938 | 1.14062 |
| sklearn | 679 | 0.431417 | 0.424917 | 0.481 | 0.356244 | 80.6225 | 10.1824 | 1.49857 | 229.422 | 2.75 |
| sklearn_1t | 692 | 0.430375 | 0.421041 | 0.469125 | 0.312772 | 72.1665 | 10.2268 | 1.41099 | 229.453 | 2.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.94149 | 2.93439 |
| cpu_ms | 0.537927 | 0.472284 |
| minstructions | 1.5884 | 1.59532 |
| peak_rss_mib | 4.24119 | 4.24177 |
| work_rss_mib | 2.41096 | 2.47945 |
