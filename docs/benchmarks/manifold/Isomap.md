---
schema: sanguine-bench/v1
case: Isomap
module: manifold
features: manifold.Isomap
workload: 1000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.24e-14
max_rel_error: 2.09e-14
heap_allocs_per_run: 6484
heap_bytes_per_run: 20098232
---

# Isomap

1000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 23 | 13.118 | 12.8797 | 13.4443 | 97.7305 | 742.568 | 688.859 | 319.088 | 24.3906 | 17.8438 |
| sklearn | 5 | 103.631 | 101.97 | 104.644 | 92.2622 | 89.1684 | 1024.4 | 381.707 | 176.984 | 22.8125 |
| sklearn_1t | 5 | 100.919 | 100.527 | 101.824 | 89.8812 | 88.8791 | 1039.68 | 378.038 | 177.172 | 23.3594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.89988 | 7.69314 |
| cpu_ms | 0.944047 | 0.919684 |
| minstructions | 1.48709 | 1.50928 |
| peak_rss_mib | 7.25625 | 7.26393 |
| work_rss_mib | 1.27846 | 1.30911 |
