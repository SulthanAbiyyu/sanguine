---
schema: sanguine-bench/v1
case: DictVectorizer
module: feature_extraction
features: feature_extraction.DictVectorizer
workload: 10000 records with 5 texts and 5 numbers
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 100
heap_bytes_per_run: 6922676
---

# DictVectorizer

10000 records with 5 texts and 5 numbers

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 139 | 2.173 | 2.06862 | 2.26788 | 2.16134 | 99.5884 | 46.695 | 8.73208 | 25.3438 | 3.96875 |
| sklearn | 16 | 19.6909 | 19.4523 | 20.0524 | 14.9506 | 75.8491 | 488.446 | 65.9816 | 170.797 | 6.28125 |
| sklearn_1t | 16 | 19.6587 | 19.3065 | 20.1023 | 15.4616 | 78.5801 | 490.467 | 67.6945 | 170.734 | 6.20312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.06163 | 9.04679 |
| cpu_ms | 6.91732 | 7.15375 |
| minstructions | 10.4603 | 10.5036 |
| peak_rss_mib | 6.73921 | 6.73674 |
| work_rss_mib | 1.58268 | 1.56299 |
