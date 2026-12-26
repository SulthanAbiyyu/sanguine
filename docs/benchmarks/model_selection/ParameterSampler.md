---
schema: sanguine-bench/v1
case: ParameterSampler
module: model_selection
features: model_selection.ParameterSampler
workload: 1000 of 8000 combinations
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2036
heap_bytes_per_run: 371120
---

# ParameterSampler

1000 of 8000 combinations

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 3801 | 0.077958 | 0.076625 | 0.08225 | 0.07892 | 100.01 | 2.08073 | 0.318082 | 6.75 | 0.6875 |
| sklearn | 159 | 1.88529 | 1.83858 | 1.97483 | 1.68573 | 88.9468 | 44.5238 | 7.05601 | 140.828 | 0.1875 |
| sklearn_1t | 163 | 1.84692 | 1.81242 | 1.90471 | 1.58632 | 85.6873 | 45.1021 | 6.83568 | 140.656 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 24.1834 | 23.6912 |
| cpu_ms | 21.36 | 20.1003 |
| minstructions | 21.3982 | 21.6761 |
| peak_rss_mib | 20.8634 | 20.838 |
| work_rss_mib | 0.272727 | 0 |
