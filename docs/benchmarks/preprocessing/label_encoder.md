---
schema: sanguine-bench/v1
case: label_encoder
module: preprocessing
features: preprocessing.LabelEncoder
workload: 100000 labels, 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 25
heap_bytes_per_run: 2501904
---

# label_encoder

100000 labels, 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2269 | 0.131041 | 0.130666 | 0.139417 | 0.132012 | 99.8857 | 3.60472 | 0.532977 | 9.71875 | 2 |
| sklearn | 129 | 2.307 | 2.24629 | 2.50692 | 1.89729 | 81.5572 | 23.9429 | 8.21229 | 136.062 | 0.40625 |
| sklearn_1t | 125 | 2.40367 | 2.31733 | 2.53563 | 1.98596 | 82.2488 | 24.7419 | 8.62222 | 136.25 | 1.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.6052 | 18.3429 |
| cpu_ms | 14.3721 | 15.0437 |
| minstructions | 6.64211 | 6.86376 |
| peak_rss_mib | 14 | 14.0193 |
| work_rss_mib | 0.203125 | 0.539062 |
