---
schema: sanguine-bench/v1
case: make_sparse_coded_signal
module: datasets
features: datasets.make_sparse_coded_signal
workload: 5000 rows, 50 parts, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 30007
heap_bytes_per_run: 9221624
---

# make_sparse_coded_signal

5000 rows, 50 parts, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 150 | 2.0066 | 1.90187 | 2.06338 | 2.00464 | 99.7437 | 32.6914 | 8.08026 | 10.625 | 4.5 |
| sklearn | 43 | 7.11142 | 6.98346 | 7.20792 | 6.90657 | 97.0783 | 143.994 | 27.907 | 145.25 | 0.515625 |
| sklearn_1t | 39 | 7.43621 | 7.15025 | 9.14987 | 6.89317 | 89.4485 | 146.079 | 28.9339 | 144.703 | 0.140625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.54401 | 3.70587 |
| cpu_ms | 3.4453 | 3.43862 |
| minstructions | 4.40464 | 4.46843 |
| peak_rss_mib | 13.6706 | 13.6191 |
| work_rss_mib | 0.114583 | 0.03125 |
