---
schema: sanguine-bench/v1
case: label_binarize
module: preprocessing
features: preprocessing.label_binarize
workload: 100000 labels, 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8
heap_bytes_per_run: 8000528
---

# label_binarize

100000 labels, 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2311 | 0.128708 | 0.128084 | 0.13575 | 0.130058 | 100.25 | 2.61225 | 0.52459 | 23.25 | 15.5312 |
| sklearn | 109 | 2.73021 | 2.65858 | 2.95038 | 2.33725 | 84.7019 | 28.8419 | 10.0184 | 150.547 | 15.2969 |
| sklearn_1t | 106 | 2.77025 | 2.69571 | 3.05488 | 2.50356 | 88.3103 | 28.4052 | 10.6644 | 152.938 | 17.7031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 21.2124 | 21.5235 |
| cpu_ms | 17.9709 | 19.2496 |
| minstructions | 11.041 | 10.8738 |
| peak_rss_mib | 6.47513 | 6.57796 |
| work_rss_mib | 0.984909 | 1.13984 |
