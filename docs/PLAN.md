# Plan

The goal is every public name in scikit-learn's API reference: 582 names in 41 modules, listed in [features.tsv](features.tsv) from scikit-learn commit `d7914e80`. Outputs are checked against the released scikit-learn 1.10.0.

## What counts as done

One feature is one commit, holding:

1. **Code** marked with `/// sklearn: <module>.<name>` above the definition.
2. **Tests** in the sibling `*_tests.blood`: values from scikit-learn, edge cases, and a property test where a law exists.
3. **A benchmark** in `bench/<module>.blood` and `tools/cases/<module>.py`, plus the report it writes in `docs/benchmarks/<module>/`.

`tools/features.py` reads these three things and ticks the box in [FEATURES.md](FEATURES.md). Nobody ticks it by hand.

## Loop

```sh
blood test                                                        # while editing
uv run --project tools python tools/bench.py run CASE             # writes the report, fails if outputs differ
python3 -I tools/features.py                                      # updates FEATURES.md
git commit                                                        # the hook runs check, lint, test and features --check
```

- **Every commit:** the full test suite. Blood skips tests whose inputs have not changed.
- **Every push:** the same on Linux x86-64, Linux arm64 and macOS, in dev and release builds, plus output parity for every benchmark case. CI does not time anything, because shared runners are too noisy.
- **Every night:** 200 seeds for each property test.

## Design

| Decision | Reason |
|---|---|
| Native Blood library, not Python bindings | The request is a rewrite in Blood |
| `f64` only, row-major `Matrix` | One numeric path to test. `f32` can come later as a separate kernel |
| Targets and class labels are `[f64]` | One estimator interface for regression and classification, as in NumPy |
| Estimators are structs: parameters are fields with defaults, `fit` fills the rest | Closest to scikit-learn, and `clone` is built in |
| `Estimator`, `Predictor` and `Transformer` traits, composed by generics | Blood has no trait objects. `Pipeline<A, B>` resolves at compile time |
| `sanguine.random.State` reproduces NumPy's `RandomState` | Seeded algorithms can be compared with scikit-learn exactly, and both sides of a benchmark build the same data |
| Loops over pairs of rows say `needs { std.tasks.Tasks }` | They run on all cores, and the program decides how many by choosing the task layer in `main`. This replaces `n_jobs` |
| Models are plain structs, and model selection takes closures | Blood traits cannot use threads or BLAS, but a closure can use the services of its caller. Only `Transformer` is a trait |
| Matrix products say `needs { sanguine.linalg.Products }` | `main` picks `sanguine.linalg.Pure`, which is Blood, or `native.Blas`, which calls Accelerate or OpenBLAS |
| `caps: [.Env, .Fs]` | Only the readers and writers in `datasets` use files, and they say so with `needs { std.sys.Fs }`. The library cannot touch the network or the clock |

## Order of work

Each wave uses only what earlier waves built.

| Wave | Modules |
|---|---|
| 1 | base, utils, exceptions, metrics, preprocessing, dummy, and the linear algebra they need |
| 2 | linear_model, model_selection, pipeline, compose, isotonic, kernel_ridge |
| 3 | neighbors, tree, naive_bayes, discriminant_analysis, cluster, decomposition, datasets |
| 4 | ensemble, svm, mixture, covariance, feature_selection, impute, random_projection |
| 5 | gaussian_process, manifold, neural_network, semi_supervised, kernel_approximation, cross_decomposition, calibration, multiclass, multioutput |
| 6 | feature_extraction, inspection, frozen, callback, experimental, top-level config |

## Open questions

- **Python-only names.** `estimator_html_repr`, `deprecated`, `delayed`, `parametrize_with_checks` and similar have no direct meaning outside Python. They stay in the list, unticked, until each has a Blood equivalent or a decision to drop it.
- **Dataset downloads.** The `fetch_*` functions need network access, which the library does not have. They will go in a separate package.
- **Plots.** The `*Display` classes wrap matplotlib. The plan is to compute the same data and render SVG.

## Still slower than scikit-learn

Speed is a goal for every feature, so these are open work, not accepted results.

| Case | Speed | Why |
|---|---|---|
| `fast_logdet`, 200 x 200 | about 0.5x | NumPy calls Apple's LAPACK. Ours is Blood around BLAS products, and the copies and small triangles around them cost more than the products |
| `safe_sqr`, `murmurhash3_32` | about 1.0x | Even, not faster |
| `clear_data_home` | about 1.0x | Nearly all of the time is the system deleting files |
