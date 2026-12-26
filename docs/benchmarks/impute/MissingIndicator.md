---
schema: sanguine-bench/v1
case: MissingIndicator
module: impute
features: impute.MissingIndicator
workload: 100000 rows, 20 columns, a tenth missing
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 16006748
---

# MissingIndicator

100000 rows, 20 columns, a tenth missing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 110 | 2.7954 | 2.3685 | 2.89763 | 6.94888 | 252.461 | 114.424 | 20.4618 | 53.7344 | 16.0156 |
| sklearn | 64 | 4.71444 | 4.65913 | 4.82146 | 3.95066 | 83.2896 | 106.534 | 14.9515 | 199.969 | 17.4688 |
| sklearn_1t | 64 | 4.66238 | 4.59896 | 4.83408 | 3.31731 | 70.6369 | 105.101 | 15.0711 | 199.906 | 17.1406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.6865 | 1.66788 |
| cpu_ms | 0.568532 | 0.477387 |
| minstructions | 0.931044 | 0.918522 |
| peak_rss_mib | 3.72143 | 3.72027 |
| work_rss_mib | 1.09073 | 1.07024 |
