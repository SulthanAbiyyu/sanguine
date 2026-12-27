---
schema: sanguine-bench/v1
case: sparse_AdaBoostClassifier
module: ensemble
features: ensemble.AdaBoostClassifier
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.35e-14
max_rel_error: 3.35e-14
heap_allocs_per_run: 21210
heap_bytes_per_run: 618665808
---

# sparse_AdaBoostClassifier

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 97.9273 | 97.6277 | 104.517 | 433.095 | 436.697 | 5704.88 | 1435.1 | 22.7969 | 8.48438 |
| sklearn | 5 | 263.902 | 262.723 | 264.061 | 255.239 | 96.853 | 2942.03 | 1041.28 | 148.562 | 1.625 |
| sklearn_1t | 5 | 263.323 | 262.062 | 266.241 | 259.035 | 98.2357 | 2944.46 | 1053.65 | 148.578 | 1.65625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.69488 | 2.68896 |
| cpu_ms | 0.589337 | 0.598103 |
| minstructions | 0.515704 | 0.516131 |
| peak_rss_mib | 6.51679 | 6.51748 |
| work_rss_mib | 0.191529 | 0.195212 |
