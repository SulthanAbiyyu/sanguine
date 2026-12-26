---
schema: sanguine-bench/v1
case: RadiusNeighborsTransformer
module: neighbors
features: neighbors.RadiusNeighborsTransformer
workload: 20000 rows, 3 columns, radius 0.2
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 8e-11
max_rel_error: 1.76e-15
heap_allocs_per_run: 9460
heap_bytes_per_run: 40031912
---

# RadiusNeighborsTransformer

20000 rows, 3 columns, radius 0.2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 31 | 9.5335 | 9.16242 | 11.4429 | 45.6925 | 468.031 | 460.41 | 155.073 | 43.5156 | 36.8438 |
| sklearn | 6 | 51.3255 | 50.5887 | 51.7182 | 41.3143 | 80.6745 | 846.058 | 180.153 | 160.078 | 14.1562 |
| sklearn_1t | 6 | 50.9917 | 50.5624 | 51.3315 | 35.7261 | 70.0202 | 825.132 | 161.046 | 159.812 | 13.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.3837 | 5.34868 |
| cpu_ms | 0.90418 | 0.781881 |
| minstructions | 1.83762 | 1.79217 |
| peak_rss_mib | 3.67864 | 3.67253 |
| work_rss_mib | 0.384224 | 0.373198 |
