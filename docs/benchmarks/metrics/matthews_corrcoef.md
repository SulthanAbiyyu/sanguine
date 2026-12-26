---
schema: sanguine-bench/v1
case: matthews_corrcoef
module: metrics
features: metrics.matthews_corrcoef
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16
heap_bytes_per_run: 6024
---

# matthews_corrcoef

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1392 | 0.212916 | 0.212458 | 0.226875 | 0.215245 | 99.8214 | 5.93273 | 0.865673 | 6.3125 | 0.1875 |
| sklearn | 91 | 3.27583 | 3.23513 | 3.45487 | 2.36288 | 71.5315 | 77.584 | 10.8512 | 137.031 | 1.79688 |
| sklearn_1t | 60 | 4.03956 | 3.28171 | 9.89046 | 5.18392 | 103.587 | 77.8932 | 18.1822 | 140.047 | 4.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.3856 | 18.9726 |
| cpu_ms | 10.9776 | 24.0838 |
| minstructions | 13.0773 | 13.1294 |
| peak_rss_mib | 21.7079 | 22.1856 |
| work_rss_mib | 9.58333 | 24.5833 |
