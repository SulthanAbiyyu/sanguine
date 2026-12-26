---
schema: sanguine-bench/v1
case: VotingClassifier
module: ensemble
features: ensemble.VotingClassifier
workload: 20000 rows, 20 columns, 3 classes, logistic regression, naive Bayes and a tree
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.26e-09
max_rel_error: 2.26e-09
heap_allocs_per_run: 22025
heap_bytes_per_run: 24870228
---

# VotingClassifier

20000 rows, 20 columns, 3 classes, logistic regression, naive Bayes and a tree

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 18.9651 | 18.6105 | 34.4123 | 33.5998 | 160.644 | 316.22 | 84.8009 | 25.8125 | 15.7031 |
| sklearn | 5 | 101.326 | 99.5644 | 134.536 | 117.159 | 104.977 | 698.671 | 409.226 | 169.25 | 12.9219 |
| sklearn_1t | 5 | 74.1114 | 73.8543 | 78.5034 | 42.0388 | 55.7959 | 718.237 | 369.652 | 167.562 | 11.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.34276 | 3.90778 |
| cpu_ms | 3.48691 | 1.25117 |
| minstructions | 2.20944 | 2.27132 |
| peak_rss_mib | 6.5569 | 6.49153 |
| work_rss_mib | 0.822886 | 0.712438 |
