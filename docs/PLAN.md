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
| Models take any `sanguine.Table`, which is a `Matrix` or a `Sparse` | One algorithm for both, so the answers are the same up to rounding. The compiler makes a version for each. scikit-learn has separate code for sparse tables in many places |
| `SparseTransformer` is a trait of its own | It gives a `Sparse` for a `Sparse`. `Pipeline`, `FeatureUnion` and `ColumnTransformer` have it when their parts do |
| Transformers are composed by generics | Blood has no trait objects. `Pipeline<A, B>` resolves at compile time |
| The `*Display` classes give SVG | scikit-learn wraps matplotlib. `sanguine.plot` needs no other library |
| `sanguine.random.State` reproduces NumPy's `RandomState` | Seeded algorithms can be compared with scikit-learn exactly, and both sides of a benchmark build the same data |
| Loops over pairs of rows say `needs { std.tasks.Tasks }` | They run on all cores, and the program decides how many by choosing the task layer in `main`. This replaces `n_jobs` |
| Models are plain structs, and model selection takes closures | Blood traits cannot use threads or BLAS, but a closure can use the services of its caller. Only `Table`, `Transformer`, `SparseTransformer` and `FitCallback` are traits |
| Matrix products say `needs { sanguine.linalg.Products }` | `main` picks `sanguine.linalg.Pure`, which is Blood, or `native.Blas`, which calls Accelerate or OpenBLAS. `native.Blas` also hands LU factors to LAPACK: on Apple chips only Accelerate reaches the matrix coprocessor, and `fast_logdet` is about twice as slow without it |
| `caps: [.Env, .Fs, .Scheduler]` | `.Scheduler` lets models use the threads that `main` provides. Only the readers and writers in `datasets` use files, and they say so with `needs { std.sys.Fs }`. The library cannot touch the network or the clock |
| The `fetch_*` functions and the two sample pictures are in the package `data` | Only programs that download need the network, `tar`, `zip` and `image`. `main` brings the network with `http.Client.Host` |

## Downloaded datasets

- Every archive is checked against the SHA-256 that scikit-learn has for it, and again each time it is read. OpenML only gives an MD5, so that is what `fetch_openml` checks.
- Blood calls its own TLS client pre-alpha and unaudited, and it only speaks TLS 1.3. The hashes catch a changed file, but not a changed answer from OpenML about which file to load.
- The archives stay in the data folder, and there is no second copy of the result. Only the faces of `fetch_lfw_*` are kept decoded, one file for each size.
- `fetch_species_distributions` gives the same maps as scikit-learn, which overwrites row 1464 of two of them by accident. `mend: true` gives the right ones.
- `fetch_openml` also reads datasets with columns of free text, which scikit-learn only does with pandas.
- If a sparse dataset leaves out a target, `fetch_openml` gives 0. scikit-learn gives whatever was in memory there.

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

## What is left

All waves are done, and so are the datasets to download. These names stay unticked in [FEATURES.md](FEATURES.md).

**Only makes sense in Python.** These have no honest counterpart here:

| Names | What Blood does instead |
|---|---|
| `BaseEstimator`, `clone`, `utils.Bunch`, `estimator_html_repr` | Models are plain structs. The compiler gives them copies and fields |
| The other mixins of `base`, `is_classifier` and its siblings, `get_tags` and the `Tags` classes | The type says what a model is. Nothing asks at run time |
| `available_if`, `has_fit_parameter`, `deprecated` | The compiler knows which functions a type has |
| `metadata_routing` | Weights and groups are arguments, and closures take along whatever else a model needs |
| `utils.parallel.Parallel`, `delayed` | `needs { std.tasks.Tasks }`, and `main` chooses the layer |
| `config_context`, `get_config`, `set_config` | No global settings. What can be chosen is a field, an argument or a layer |
| The warning classes of `exceptions` | No warnings. Failures are `sanguine.Error`, and models keep how many rounds they took |
| `discovery`, `estimator_checks` | Nothing lists types at run time. Each model has its own tests |
| `as_float_array`, `indexable`, `check_is_fitted`, `check_memory`, `validate_data` | Types rule out what these look for, or the model checks it itself |
| `enable_halving_search_cv`, `show_versions`, `make_column_selector` | Nothing to switch on, no other libraries to list, no data frames to select from |

## Ticked, but with fewer options

A tick means that the feature works and matches scikit-learn on what it covers. These options are still missing:

| Where | Missing |
|---|---|
| `FunctionTransformer` | Sparse input. Your function can take a `Sparse` itself |
| `scale`, `maxabs_scale`, `robust_scale`, `add_dummy_feature`, `safe_sqr`, and `partial_fit` and `inverse_transform` of the scalers | Sparse input. The scalers themselves take it in `fit_sparse` and `transform_sparse` |
| Sparse input | `f32` values and 32-bit column numbers |
| Trees, forests, boosting | Several targets, monotonic limits and warm starts. Only histogram boosting takes columns with categories, and it has no separate validation set |
| SVM | Kernels of your own |
| Gaussian processes | Several targets, optimizers of your own, warm starts |
| Neural networks | Several targets |
| Mixture, NMF, dictionary learning | Given starting values |
| Cluster | `algorithm="elkan"` in `KMeans`, sparse distances in `HDBSCAN` |
| Covariance | `mode="lars"` in `GraphicalLasso` |
| Manifold | Distances of your own. t-SNE reaches the same quality along another path |
| Text features | Regular expressions. A function can cut words instead |
| Callbacks | Only `LogisticRegression` reports its steps |
| Charts | Choice of colors and styles |
| `load_svmlight_file` and friends | Compressed files |

## Still slower than scikit-learn

Speed is a goal for every feature, so these are open work, not accepted results.

| Case | Speed | Why |
|---|---|---|
| Eigenvectors of a 1000 x 1000 matrix | about 0.9x | Not a feature of its own. Smaller ones are faster than LAPACK |
| `fetch_file` | about 1.1x | Nearly all of the time is the SHA-256 of the file, which only one core can work on. It takes 19 times less memory |
| `train_test_split`, `utils.shuffle` and `utils.resample` for sparse tables | 0.6x to 1.0x | They only copy rows. Column numbers take 64 bits here and 32 bits in SciPy, so there is a third more to copy, and only one core does it |
| `SGDOneClassSVM`, `Normalizer` and `LinearSVR` for sparse tables | about 1.0x to 1.1x | The same steps as in scikit-learn, on one core |
| `clear_data_home` | about 1.0x | Nearly all of the time is the system deleting files |

Two more are faster, but take more memory:

| Case | Memory | Why |
|---|---|---|
| `fetch_rcv1` | about 2x | Column numbers take 64 bits here and 32 bits in SciPy |
| `fetch_20newsgroups_vectorized` | about 1.2x | It counts the words each time, where scikit-learn reads the counts that it kept |
