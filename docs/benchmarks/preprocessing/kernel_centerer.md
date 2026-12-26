---
schema: sanguine-bench/v1
case: kernel_centerer
module: preprocessing
features: preprocessing.KernelCenterer
workload: 500 x 500 kernel
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 10
heap_bytes_per_run: 2012264
---

# kernel_centerer

500 x 500 kernel

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1159 | 0.258042 | 0.254208 | 0.269042 | 0.258487 | 99.8205 | 9.07484 | 1.04324 | 12.2188 | 4.20312 |
| sklearn | 828 | 0.360313 | 0.344125 | 0.378084 | 0.269446 | 74.3504 | 7.17491 | 1.21553 | 139.578 | 3.76562 |
| sklearn_1t | 830 | 0.359 | 0.345125 | 0.374875 | 0.263974 | 73.0533 | 7.25009 | 1.20543 | 139.375 | 3.65625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.39633 | 1.39125 |
| cpu_ms | 1.0424 | 1.02123 |
| minstructions | 0.790638 | 0.798922 |
| peak_rss_mib | 11.4233 | 11.4066 |
| work_rss_mib | 0.895911 | 0.869888 |
