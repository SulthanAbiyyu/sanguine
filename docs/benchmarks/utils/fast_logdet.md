---
schema: sanguine-bench/v1
case: fast_logdet
module: utils
features: utils.extmath.fast_logdet
workload: 200 x 200
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 17
heap_bytes_per_run: 329168
---

# fast_logdet

200 x 200

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 4016 | 0.074791 | 0.06725 | 0.07725 | 0.0746166 | 99.9146 | 1.05676 | 0.244624 | 7.67188 | 0.828125 |
| sklearn | 3477 | 0.085708 | 0.080916 | 0.088583 | 0.0717726 | 83.4106 | 1.28099 | 0.252182 | 136.062 | 0 |
| sklearn_1t | 3480 | 0.085834 | 0.080916 | 0.088458 | 0.0753304 | 87.5971 | 1.33354 | 0.26126 | 136 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.14597 | 1.14765 |
| cpu_ms | 0.961884 | 1.00957 |
| minstructions | 1.21219 | 1.26191 |
| peak_rss_mib | 17.7352 | 17.7271 |
| work_rss_mib | 0 | 0 |
