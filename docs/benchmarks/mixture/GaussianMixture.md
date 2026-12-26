---
schema: sanguine-bench/v1
case: GaussianMixture
module: mixture
features: mixture.GaussianMixture
workload: 10000 rows, 10 columns, 4 clouds with own covariances, fit and score
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.24e-14
max_rel_error: 5.97e-15
heap_allocs_per_run: 11932
heap_bytes_per_run: 19151056
---

# GaussianMixture

10000 rows, 10 columns, 4 clouds with own covariances, fit and score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 68 | 4.53242 | 3.92171 | 4.73158 | 12.0984 | 270.108 | 173.241 | 40.6258 | 11.5156 | 4.5625 |
| sklearn | 27 | 11.0372 | 10.7295 | 12.4671 | 125.797 | 1102.78 | 1816.4 | 408.03 | 156.984 | 7.01562 |
| sklearn_1t | 29 | 10.5638 | 10.3861 | 11.4466 | 9.5311 | 89.2289 | 208.365 | 39.1641 | 153.578 | 3.65625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.43517 | 2.33072 |
| cpu_ms | 10.3978 | 0.787798 |
| minstructions | 10.4848 | 1.20274 |
| peak_rss_mib | 13.6323 | 13.3365 |
| work_rss_mib | 1.53767 | 0.80137 |
