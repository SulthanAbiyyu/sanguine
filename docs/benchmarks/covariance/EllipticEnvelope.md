---
schema: sanguine-bench/v1
case: EllipticEnvelope
module: covariance
features: covariance.EllipticEnvelope
workload: 400 rows, 10 columns, a tenth of the rows far away
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.65e-12
max_rel_error: 1.38e-14
heap_allocs_per_run: 2353
heap_bytes_per_run: 2426408
---

# EllipticEnvelope

400 rows, 10 columns, a tenth of the rows far away

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 618 | 0.491958 | 0.404625 | 0.505834 | 1.79995 | 370.741 | 30.2509 | 6.07474 | 8.9375 | 2.6875 |
| sklearn | 27 | 11.2484 | 11.1711 | 11.785 | 9.9125 | 87.4784 | 148.332 | 37.2116 | 150.422 | 0.390625 |
| sklearn_1t | 27 | 11.4515 | 11.3049 | 11.7057 | 9.39279 | 81.8276 | 146.443 | 36.8561 | 150.266 | 0.328125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.8646 | 23.2773 |
| cpu_ms | 5.50709 | 5.21835 |
| minstructions | 4.90341 | 4.84097 |
| peak_rss_mib | 16.8304 | 16.8129 |
| work_rss_mib | 0.145349 | 0.122093 |
