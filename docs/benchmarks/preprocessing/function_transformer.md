---
schema: sanguine-bench/v1
case: function_transformer
module: preprocessing
features: preprocessing.FunctionTransformer
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 7.54e-16
heap_allocs_per_run: 18
heap_bytes_per_run: 5794440
---

# function_transformer

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2394 | 0.124708 | 0.124167 | 0.128542 | 0.12502 | 99.783 | 3.23375 | 0.505191 | 13.2031 | 5.53125 |
| sklearn | 2013 | 0.147875 | 0.1425 | 0.154916 | 0.121133 | 81.4049 | 3.04692 | 0.524782 | 138.109 | 2.92188 |
| sklearn_1t | 2045 | 0.145708 | 0.141167 | 0.151625 | 0.115441 | 78.7949 | 3.04866 | 0.504753 | 138.219 | 2.95312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.18577 | 1.16839 |
| cpu_ms | 0.968905 | 0.923379 |
| minstructions | 0.942224 | 0.942763 |
| peak_rss_mib | 10.4604 | 10.4686 |
| work_rss_mib | 0.528249 | 0.533898 |
