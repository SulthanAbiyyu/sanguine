---
schema: sanguine-bench/v1
case: HistGradientBoostingClassifier
module: ensemble
features: ensemble.HistGradientBoostingClassifier
workload: 100000 rows, 20 columns, 3 classes, up to 300 trees with 31 leaves, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.28e-15
max_rel_error: 1.28e-15
heap_allocs_per_run: 122050
heap_bytes_per_run: 365226040
---

# HistGradientBoostingClassifier

100000 rows, 20 columns, 3 classes, up to 300 trees with 31 leaves, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 681.327 | 594.572 | 727.533 | 3546.53 | 529.215 | 39310.7 | 9361.36 | 101.516 | 77.25 |
| sklearn | 5 | 1760.46 | 1752.37 | 1849.13 | 12637.5 | 711.056 | 115752 | 33234.8 | 205.188 | 50.7812 |
| sklearn_1t | 5 | 2219.04 | 2058.15 | 2263.55 | 2173.85 | 99.2989 | 28288.2 | 7587.9 | 198 | 43.6719 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.58386 | 3.25694 |
| cpu_ms | 3.56334 | 0.612952 |
| minstructions | 2.94455 | 0.719605 |
| peak_rss_mib | 2.02124 | 1.95044 |
| work_rss_mib | 0.657362 | 0.565332 |
