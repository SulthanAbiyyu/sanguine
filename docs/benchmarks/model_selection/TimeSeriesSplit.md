---
schema: sanguine-bench/v1
case: TimeSeriesSplit
module: model_selection
features: model_selection.TimeSeriesSplit
workload: 200000 rows, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16
heap_bytes_per_run: 1656
---

# TimeSeriesSplit

200000 rows, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.000167 | 0.000125 | 0.000209 | 0.000184182 | 101.74 | 0.0054724 | 0.000619733 | 6.64062 | 0.578125 |
| sklearn | 9352 | 0.031709 | 0.029125 | 0.033292 | 0.0259826 | 81.4654 | 0.767727 | 0.113438 | 141.828 | 0.15625 |
| sklearn_1t | 9352 | 0.032042 | 0.029125 | 0.0345 | 0.0235441 | 73.8389 | 0.7633 | 0.105312 | 141.766 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 189.874 | 191.868 |
| cpu_ms | 141.07 | 127.831 |
| minstructions | 140.291 | 139.482 |
| peak_rss_mib | 21.3576 | 21.3482 |
| work_rss_mib | 0.27027 | 0 |
