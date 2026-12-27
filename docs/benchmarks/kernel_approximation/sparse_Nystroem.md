---
schema: sanguine-bench/v1
case: sparse_Nystroem
module: kernel_approximation
features: kernel_approximation.Nystroem
workload: 5000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 2.08e-15
max_rel_error: 2.08e-15
heap_allocs_per_run: 957
heap_bytes_per_run: 22454264
---

# sparse_Nystroem

5000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 185 | 1.60842 | 1.4995 | 1.81363 | 5.3694 | 329.917 | 64.9482 | 17.9248 | 33.4219 | 17.8906 |
| sklearn | 61 | 4.93042 | 4.86671 | 5.13308 | 4.41126 | 88.9779 | 70.5911 | 17.1141 | 160.688 | 12.25 |
| sklearn_1t | 61 | 4.93454 | 4.85083 | 5.18758 | 4.14455 | 83.6586 | 70.6801 | 17.3266 | 160.422 | 12.0156 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.06538 | 3.06795 |
| cpu_ms | 0.821555 | 0.771883 |
| minstructions | 1.08688 | 1.08825 |
| peak_rss_mib | 4.80785 | 4.79991 |
| work_rss_mib | 0.684716 | 0.671616 |
