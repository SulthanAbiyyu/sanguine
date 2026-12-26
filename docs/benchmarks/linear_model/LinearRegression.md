---
schema: sanguine-bench/v1
case: LinearRegression
module: linear_model
features: linear_model.LinearRegression
workload: 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.01e-13
max_rel_error: 6.89e-14
heap_allocs_per_run: 45
heap_bytes_per_run: 9415992
---

# LinearRegression

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 167 | 1.76238 | 1.73979 | 1.86017 | 1.79294 | 99.3094 | 51.0873 | 7.06302 | 22.8594 | 8.82812 |
| sklearn | 38 | 7.81954 | 7.32071 | 8.984 | 13.7963 | 173.242 | 148.295 | 48.6014 | 164.203 | 16.3281 |
| sklearn_1t | 32 | 8.78917 | 8.6795 | 16.7489 | 7.21142 | 76.6468 | 123.399 | 29.3356 | 164.312 | 14.7812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.43693 | 4.98711 |
| cpu_ms | 7.69478 | 4.02212 |
| minstructions | 2.90278 | 2.41545 |
| peak_rss_mib | 7.18319 | 7.18797 |
| work_rss_mib | 1.84956 | 1.67434 |
