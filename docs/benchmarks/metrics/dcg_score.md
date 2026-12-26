---
schema: sanguine-bench/v1
case: dcg_score
module: metrics
features: metrics.dcg_score
workload: 5000 queries with 20 documents, relevance 0 to 4
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.55e-14
max_rel_error: 2.46e-15
heap_allocs_per_run: 6
heap_bytes_per_run: 928
---

# dcg_score

5000 queries with 20 documents, relevance 0 to 4

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 275 | 1.05417 | 0.992167 | 1.35304 | 1.05586 | 96.614 | 10.1005 | 4.18752 | 4.14062 | 0.046875 |
| sklearn | 5 | 59.1407 | 58.7245 | 73.1826 | 27.3483 | 44.148 | 1092.9 | 156.941 | 134.109 | 0 |
| sklearn_1t | 6 | 58.047 | 57.5072 | 58.4351 | 26.055 | 44.9028 | 1101.4 | 149.87 | 133.938 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 56.1018 | 55.0644 |
| cpu_ms | 25.9016 | 24.6767 |
| minstructions | 108.203 | 109.044 |
| peak_rss_mib | 32.3887 | 32.3472 |
| work_rss_mib | 0 | 0 |
