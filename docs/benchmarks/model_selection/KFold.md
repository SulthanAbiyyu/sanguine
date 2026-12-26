---
schema: sanguine-bench/v1
case: KFold
module: model_selection
features: model_selection.KFold
workload: 200000 rows, 5 shuffled splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 110
heap_bytes_per_run: 15622944
---

# KFold

200000 rows, 5 shuffled splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 130 | 2.31767 | 2.27504 | 2.36796 | 2.32013 | 99.9311 | 45.1263 | 9.36152 | 10.4688 | 4.42188 |
| sklearn | 51 | 5.98417 | 5.92213 | 6.05833 | 5.04817 | 84.287 | 60.3915 | 21.7324 | 144.766 | 3.17188 |
| sklearn_1t | 51 | 5.95346 | 5.89704 | 6.03388 | 4.99669 | 83.8742 | 58.9258 | 21.5512 | 144.734 | 3.20312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.58198 | 2.56873 |
| cpu_ms | 2.17581 | 2.15363 |
| minstructions | 1.33828 | 1.3058 |
| peak_rss_mib | 13.8284 | 13.8254 |
| work_rss_mib | 0.717314 | 0.724382 |
