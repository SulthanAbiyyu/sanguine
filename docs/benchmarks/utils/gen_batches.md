---
schema: sanguine-bench/v1
case: gen_batches
module: utils
features: utils.gen_batches
workload: 100000 batches
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 17
heap_bytes_per_run: 3697296
---

# gen_batches

100000 batches

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2906 | 0.101375 | 0.100833 | 0.10825 | 0.102844 | 99.6719 | 2.04471 | 0.415492 | 9.875 | 3.78125 |
| sklearn | 49 | 6.22892 | 6.18938 | 6.28258 | 5.11606 | 82.0562 | 190.174 | 22.0387 | 135.75 | 0.984375 |
| sklearn_1t | 49 | 6.20267 | 6.11538 | 6.25838 | 5.13946 | 82.8683 | 190.097 | 22.0921 | 135.594 | 0.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 61.4443 | 61.1854 |
| cpu_ms | 49.7457 | 49.9733 |
| minstructions | 93.0079 | 92.9702 |
| peak_rss_mib | 13.7468 | 13.731 |
| work_rss_mib | 0.260331 | 0.132231 |
