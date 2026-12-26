---
schema: sanguine-bench/v1
case: add_dummy_feature
module: preprocessing
features: preprocessing.add_dummy_feature
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 3360008
---

# add_dummy_feature

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1742 | 0.17225 | 0.168417 | 0.178667 | 0.172033 | 99.9511 | 5.32556 | 0.694771 | 15.9531 | 6.76562 |
| sklearn | 1557 | 0.190958 | 0.18675 | 0.201208 | 0.171005 | 88.8387 | 3.94265 | 0.719627 | 144.5 | 6.67188 |
| sklearn_1t | 1552 | 0.191833 | 0.1875 | 0.200583 | 0.156218 | 80.8749 | 3.87786 | 0.681798 | 144.5 | 6.70312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.10861 | 1.11369 |
| cpu_ms | 0.994027 | 0.908073 |
| minstructions | 0.740327 | 0.72816 |
| peak_rss_mib | 9.05779 | 9.05779 |
| work_rss_mib | 0.986143 | 0.990762 |
