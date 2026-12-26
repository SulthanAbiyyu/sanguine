---
schema: sanguine-bench/v1
case: LeavePOut
module: model_selection
features: model_selection.LeavePOut
workload: 100 rows, every pair
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 34670
heap_bytes_per_run: 6683280
---

# LeavePOut

100 rows, every pair

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 253 | 1.177 | 1.13938 | 1.30121 | 1.18501 | 99.7163 | 32.3952 | 4.78952 | 6.6875 | 0.609375 |
| sklearn | 33 | 9.35271 | 9.12162 | 9.4685 | 7.89556 | 84.6716 | 204.17 | 34.0106 | 140.5 | 0 |
| sklearn_1t | 33 | 9.18337 | 9.02004 | 9.90133 | 7.73176 | 83.3642 | 202.282 | 33.1362 | 140.656 | 0.234375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.94623 | 7.80236 |
| cpu_ms | 6.66285 | 6.52463 |
| minstructions | 6.30249 | 6.2442 |
| peak_rss_mib | 21.0093 | 21.0327 |
| work_rss_mib | 0 | 0.384615 |
