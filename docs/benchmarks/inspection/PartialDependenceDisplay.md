---
schema: sanguine-bench/v1
case: PartialDependenceDisplay
module: inspection
features: inspection.PartialDependenceDisplay
workload: One column at 50 values and two at 15 by 15, 5000 rows; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 5.69e-16
max_rel_error: 5.69e-16
heap_allocs_per_run: 453
heap_bytes_per_run: 69178232
---

# PartialDependenceDisplay

One column at 50 values and two at 15 by 15, 5000 rows; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 23 | 13.1928 | 13.0675 | 13.8163 | 29.3838 | 221.766 | 526.173 | 103.793 | 42.6406 | 31.6406 |
| sklearn | 8 | 37.2603 | 36.8996 | 38.7476 | 30.4146 | 81.017 | 631.067 | 133.122 | 174.859 | 20.3906 |
| sklearn_1t | 8 | 37.8418 | 37.0768 | 38.8694 | 30.9684 | 81.7272 | 618.955 | 134.428 | 174.906 | 20.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.82428 | 2.86836 |
| cpu_ms | 1.03508 | 1.05393 |
| minstructions | 1.19935 | 1.17633 |
| peak_rss_mib | 4.10077 | 4.10187 |
| work_rss_mib | 0.644444 | 0.641481 |
