---
schema: sanguine-bench/v1
case: load_sample_images
module: datasets
features: datasets.load_sample_images
workload: china.jpg and flower.jpg, 640 by 427
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 4119830
---

# load_sample_images

china.jpg and flower.jpg, 640 by 427

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 153 | 1.95129 | 1.90517 | 2.04133 | 2.93225 | 149.315 | 64.4346 | 11.6372 | 12.2969 | 5.95312 |
| sklearn | 95 | 3.139 | 3.08608 | 3.31808 | 3.13992 | 99.3028 | 52.7681 | 13.0976 | 147.891 | 12.2188 |
| sklearn_1t | 94 | 3.17304 | 3.11317 | 3.39312 | 3.23244 | 100.997 | 52.6324 | 13.4815 | 147.812 | 12.2656 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.60868 | 1.62612 |
| cpu_ms | 1.07082 | 1.10237 |
| minstructions | 0.81894 | 0.816835 |
| peak_rss_mib | 12.0267 | 12.0203 |
| work_rss_mib | 2.05249 | 2.06037 |
