---
schema: sanguine-bench/v1
case: coverage_error
module: metrics
features: metrics.coverage_error
workload: 5000 samples with 20 labels
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# coverage_error

5000 samples with 20 labels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 792 | 0.357417 | 0.34475 | 0.526833 | 0.370474 | 97.7805 | 4.4781 | 1.44672 | 4.20312 | 0.078125 |
| sklearn | 469 | 0.623291 | 0.6115 | 0.698583 | 0.450377 | 70.4391 | 14.6421 | 2.04671 | 135.734 | 0.15625 |
| sklearn_1t | 455 | 0.64675 | 0.615167 | 0.702541 | 0.45843 | 69.5203 | 14.5933 | 2.11445 | 135.422 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.74388 | 1.80951 |
| cpu_ms | 1.21568 | 1.23741 |
| minstructions | 3.26971 | 3.25882 |
| peak_rss_mib | 32.2937 | 32.2193 |
| work_rss_mib | 2 | 0 |
