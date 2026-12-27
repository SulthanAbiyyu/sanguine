---
schema: sanguine-bench/v1
case: sparse_Normalizer
module: preprocessing
features: preprocessing.Normalizer
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 18
heap_bytes_per_run: 41448720
---

# sparse_Normalizer

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 96 | 3.08956 | 3.00671 | 3.41896 | 3.14885 | 100.175 | 67.9649 | 12.3974 | 133.859 | 19.7812 |
| sklearn | 84 | 3.41135 | 3.23567 | 4.55013 | 2.96072 | 82.522 | 65.5808 | 12.1128 | 250.625 | 0 |
| sklearn_1t | 91 | 3.28421 | 3.23029 | 3.39608 | 3.01353 | 91.4122 | 67.6427 | 12.5793 | 250.688 | 0.171875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.10415 | 1.063 |
| cpu_ms | 0.940255 | 0.957028 |
| minstructions | 0.964923 | 0.995259 |
| peak_rss_mib | 1.8723 | 1.87277 |
| work_rss_mib | 0 | 0.00868878 |
