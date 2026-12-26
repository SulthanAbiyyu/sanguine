---
schema: sanguine-bench/v1
case: make_swiss_roll
module: datasets
features: datasets.make_swiss_roll
workload: 1000000 rows, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.78e-15
max_rel_error: 7.77e-16
heap_allocs_per_run: 86
heap_bytes_per_run: 179115088
---

# make_swiss_roll

1000000 rows, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 27.8894 | 27.6791 | 29.3295 | 28.5515 | 101.777 | 645.772 | 115.349 | 128.266 | 122.141 |
| sklearn | 7 | 47.6932 | 47.4123 | 49.202 | 41.7183 | 87.0899 | 700.226 | 178.622 | 243.031 | 98.3438 |
| sklearn_1t | 7 | 47.6545 | 47.483 | 49.2736 | 40.9517 | 85.5699 | 699.401 | 176.615 | 242.938 | 98.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.71009 | 1.7087 |
| cpu_ms | 1.46116 | 1.43431 |
| minstructions | 1.08432 | 1.08305 |
| peak_rss_mib | 1.89475 | 1.89402 |
| work_rss_mib | 0.805168 | 0.804784 |
