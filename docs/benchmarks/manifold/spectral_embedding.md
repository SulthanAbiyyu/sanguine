---
schema: sanguine-bench/v1
case: spectral_embedding
module: manifold
features: manifold.spectral_embedding
workload: A full graph of 2000 rows, 4 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.43e-17
max_rel_error: 3.43e-17
heap_allocs_per_run: 510
heap_bytes_per_run: 36606288
---

# spectral_embedding

A full graph of 2000 rows, 4 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 18.888 | 18.6042 | 19.3775 | 108.558 | 573.739 | 441.009 | 359.317 | 69.75 | 32.125 |
| sklearn | 5 | 93.7013 | 93.2491 | 94.6099 | 85.7508 | 91.416 | 809.783 | 326.402 | 280.266 | 100.047 |
| sklearn_1t | 5 | 93.3241 | 92.9522 | 94.7762 | 81.0253 | 86.5497 | 802.143 | 310.316 | 279.781 | 99.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.96089 | 4.94091 |
| cpu_ms | 0.78991 | 0.74638 |
| minstructions | 1.83621 | 1.81888 |
| peak_rss_mib | 4.01815 | 4.0112 |
| work_rss_mib | 3.1143 | 3.10311 |
