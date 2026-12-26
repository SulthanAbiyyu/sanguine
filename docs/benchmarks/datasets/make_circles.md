---
schema: sanguine-bench/v1
case: make_circles
module: datasets
features: datasets.make_circles
workload: 1000000 rows, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 2.08e-16
heap_allocs_per_run: 534
heap_bytes_per_run: 105564256
---

# make_circles

1000000 rows, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 25.2548 | 24.8097 | 26.2487 | 25.5919 | 101.061 | 434.147 | 103.003 | 93.5938 | 87.5156 |
| sklearn | 7 | 45.9565 | 44.4884 | 46.74 | 35.7444 | 78.2742 | 649.672 | 156.51 | 235.531 | 90.4531 |
| sklearn_1t | 6 | 46.675 | 44.6208 | 87.1838 | 42.1604 | 76.9734 | 644.988 | 178.207 | 235.562 | 90.5312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.81971 | 1.84816 |
| cpu_ms | 1.39671 | 1.64741 |
| minstructions | 1.49643 | 1.48564 |
| peak_rss_mib | 2.51653 | 2.51686 |
| work_rss_mib | 1.03357 | 1.03446 |
