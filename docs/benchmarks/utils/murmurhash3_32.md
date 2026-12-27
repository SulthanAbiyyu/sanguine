---
schema: sanguine-bench/v1
case: murmurhash3_32
module: utils
features: utils.murmurhash3_32
workload: 1000000 bytes
date: 2026-12-27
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

# murmurhash3_32

1000000 bytes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1162 | 0.254208 | 0.230083 | 0.308208 | 0.25785 | 99.7859 | 2.74849 | 1.02992 | 7.60938 | 0.125 |
| sklearn | 999 | 0.303167 | 0.281166 | 0.3155 | 0.24563 | 81.7941 | 2.77798 | 1.16034 | 136.062 | 0 |
| sklearn_1t | 1008 | 0.296666 | 0.281417 | 0.317541 | 0.225401 | 75.7036 | 2.61508 | 1.09252 | 136.156 | 0.109375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.19259 | 1.16702 |
| cpu_ms | 0.95261 | 0.874159 |
| minstructions | 1.01073 | 0.95146 |
| peak_rss_mib | 17.8809 | 17.8932 |
| work_rss_mib | 0 | 0.875 |
