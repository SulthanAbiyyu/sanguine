---
schema: sanguine-bench/v1
case: ScoringMonitor
module: callback
features: callback.ScoringMonitor
workload: 10000 scores in one fit; the scores themselves cost nothing
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 70033
heap_bytes_per_run: 8835144
---

# ScoringMonitor

10000 scores in one fit; the scores themselves cost nothing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 202 | 1.48904 | 1.44471 | 1.54692 | 1.47953 | 99.1597 | 38.039 | 5.98792 | 11.0469 | 4.71875 |
| sklearn | 5 | 440.328 | 438.71 | 451.662 | 429.964 | 97.0988 | 8008.27 | 1752.21 | 169.984 | 15.5 |
| sklearn_1t | 5 | 442.314 | 439.274 | 449.376 | 432.74 | 97.7023 | 8027.79 | 1763.55 | 170.047 | 15.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 295.712 | 297.046 |
| cpu_ms | 290.608 | 292.484 |
| minstructions | 210.528 | 211.041 |
| peak_rss_mib | 15.3876 | 15.3932 |
| work_rss_mib | 3.28477 | 3.24834 |
