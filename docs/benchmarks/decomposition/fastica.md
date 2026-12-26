---
schema: sanguine-bench/v1
case: fastica
module: decomposition
features: decomposition.fastica
workload: 20000 rows, 10 signals
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.38e-13
max_rel_error: 9.38e-13
heap_allocs_per_run: 1234
heap_bytes_per_run: 64422288
---

# fastica

20000 rows, 10 signals

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 41 | 7.00638 | 6.55833 | 9.48021 | 19.5274 | 264.317 | 273.289 | 67.0095 | 23.7812 | 11.7812 |
| sklearn | 24 | 12.5072 | 12.2937 | 13.0585 | 10.7204 | 84.7913 | 194.58 | 44.6135 | 160.141 | 7.82812 |
| sklearn_1t | 25 | 12.4022 | 12.2216 | 12.681 | 10.392 | 83.6098 | 187.062 | 42.7774 | 159.969 | 7.42188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.78512 | 1.77013 |
| cpu_ms | 0.54899 | 0.532175 |
| minstructions | 0.711992 | 0.684484 |
| peak_rss_mib | 6.7339 | 6.72668 |
| work_rss_mib | 0.664456 | 0.629973 |
