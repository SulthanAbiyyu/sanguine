---
schema: sanguine-bench/v1
case: ndcg_score
module: metrics
features: metrics.ndcg_score
workload: 5000 queries with 20 documents, relevance 0 to 4
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2e-15
max_rel_error: 2e-15
heap_allocs_per_run: 20006
heap_bytes_per_run: 2680928
---

# ndcg_score

5000 queries with 20 documents, relevance 0 to 4

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 156 | 1.90781 | 1.853 | 2.01512 | 1.91984 | 99.7137 | 30.7499 | 7.76112 | 4.14062 | 0.03125 |
| sklearn | 5 | 61.5532 | 61.4444 | 103.726 | 56.1347 | 77.7583 | 1106.34 | 231.304 | 136.266 | 2.03125 |
| sklearn_1t | 5 | 61.0102 | 60.742 | 61.6868 | 61.4535 | 100.446 | 1136.56 | 247.578 | 136.828 | 1.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 32.2638 | 31.9792 |
| cpu_ms | 29.2392 | 32.0097 |
| minstructions | 35.9785 | 36.9613 |
| peak_rss_mib | 32.9094 | 33.0453 |
| work_rss_mib | 65 | 60 |
