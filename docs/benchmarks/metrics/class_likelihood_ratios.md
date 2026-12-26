---
schema: sanguine-bench/v1
case: class_likelihood_ratios
module: metrics
features: metrics.class_likelihood_ratios
workload: 100000 labels in 2 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6
heap_bytes_per_run: 4320
---

# class_likelihood_ratios

100000 labels in 2 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1069 | 0.275958 | 0.273209 | 0.292833 | 0.278251 | 99.1342 | 5.92414 | 1.11765 | 6.29688 | 0.15625 |
| sklearn | 155 | 1.919 | 1.90338 | 2.04492 | 1.35785 | 69.9436 | 41.666 | 6.26355 | 135.219 | 0 |
| sklearn_1t | 147 | 1.94362 | 1.90404 | 2.57679 | 1.96693 | 96.2291 | 42.0677 | 7.96363 | 135.875 | 0.59375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.95396 | 7.04319 |
| cpu_ms | 4.87995 | 7.06888 |
| minstructions | 7.03326 | 7.10107 |
| peak_rss_mib | 21.4739 | 21.5782 |
| work_rss_mib | 0 | 3.8 |
