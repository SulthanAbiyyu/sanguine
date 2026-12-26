---
schema: sanguine-bench/v1
case: gen_even_slices
module: utils
features: utils.gen_even_slices
workload: 100000 slices
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 17
heap_bytes_per_run: 3697280
---

# gen_even_slices

100000 slices

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 4964 | 0.061417 | 0.057167 | 0.064125 | 0.0602248 | 99.7418 | 1.75986 | 0.243146 | 9.875 | 3.78125 |
| sklearn | 38 | 7.7199 | 7.62883 | 9.18908 | 7.06721 | 89.0896 | 215.229 | 29.0177 | 137.219 | 1.82812 |
| sklearn_1t | 40 | 7.65312 | 7.55033 | 7.79167 | 6.14485 | 80.2736 | 215.31 | 26.6122 | 135.688 | 0.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 125.696 | 124.609 |
| cpu_ms | 117.347 | 102.032 |
| minstructions | 122.299 | 122.345 |
| peak_rss_mib | 13.8956 | 13.7405 |
| work_rss_mib | 0.483471 | 0.239669 |
