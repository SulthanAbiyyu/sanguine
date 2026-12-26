---
schema: sanguine-bench/v1
case: ordinal_encoder
module: preprocessing
features: preprocessing.OrdinalEncoder
workload: 20000 rows, 10 columns, 8 categories
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 213
heap_bytes_per_run: 6889448
---

# ordinal_encoder

20000 rows, 10 columns, 8 categories

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 636 | 0.46875 | 0.467 | 0.489209 | 0.470907 | 99.8086 | 13.8491 | 1.89993 | 11.0312 | 0.71875 |
| sklearn | 65 | 4.63333 | 4.50971 | 4.96146 | 3.6325 | 77.8603 | 48.9472 | 16.2639 | 139.75 | 2.4375 |
| sklearn_1t | 65 | 4.59492 | 4.46575 | 4.93171 | 3.52859 | 76.2302 | 50.0445 | 16.0166 | 139.828 | 2.54688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.88444 | 9.80249 |
| cpu_ms | 7.71383 | 7.49317 |
| minstructions | 3.53432 | 3.61355 |
| peak_rss_mib | 12.6686 | 12.6756 |
| work_rss_mib | 3.3913 | 3.54348 |
