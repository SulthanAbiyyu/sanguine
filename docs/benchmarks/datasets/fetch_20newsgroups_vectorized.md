---
schema: sanguine-bench/v1
case: fetch_20newsgroups_vectorized
module: datasets
features: datasets.fetch_20newsgroups_vectorized
workload: 18846 messages, 130107 words, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.82e-12
max_rel_error: 4.01e-16
heap_allocs_per_run: 107991
heap_bytes_per_run: 399057475
---

# fetch_20newsgroups_vectorized

18846 messages, 130107 words, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 126.685 | 125.396 | 131.3 | 406.639 | 319.406 | 3556.89 | 1418.42 | 455.953 | 449.625 |
| sklearn | 5 | 220.344 | 219.498 | 224.506 | 213.405 | 96.5383 | 2746.48 | 867.028 | 366.047 | 26.5469 |
| sklearn_1t | 5 | 220.121 | 219.472 | 224.438 | 212.061 | 95.964 | 2776.36 | 868.669 | 365.984 | 26.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.73931 | 1.73755 |
| cpu_ms | 0.524802 | 0.521497 |
| minstructions | 0.772158 | 0.780559 |
| peak_rss_mib | 0.802817 | 0.80268 |
| work_rss_mib | 0.0590423 | 0.059216 |
