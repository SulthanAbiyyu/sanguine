---
schema: sanguine-bench/v1
case: label_ranking_average_precision_score
module: metrics
features: metrics.label_ranking_average_precision_score
workload: 5000 samples with 20 labels
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 392
---

# label_ranking_average_precision_score

5000 samples with 20 labels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 286 | 1.04158 | 1.00917 | 1.10142 | 1.04724 | 99.6589 | 11.7773 | 4.23149 | 4.17188 | 0.0625 |
| sklearn | 5 | 208.022 | 206.649 | 209.185 | 208.172 | 100.118 | 3476.9 | 836.883 | 134.531 | 0.640625 |
| sklearn_1t | 5 | 205.931 | 205.23 | 206.321 | 196.577 | 95.4978 | 3483.65 | 804.717 | 134.453 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 199.717 | 197.709 |
| cpu_ms | 198.781 | 187.709 |
| minstructions | 295.221 | 295.794 |
| peak_rss_mib | 32.2472 | 32.2285 |
| work_rss_mib | 10.25 | 0.5 |
