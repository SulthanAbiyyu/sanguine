<div align="center">

# sanguine

A machine learning library for [Blood](https://github.com/anomalyco/blood), based on scikit-learn.

[Get started](#get-started) · [Benchmarks](#benchmarks) · [Features](#features) · [FAQ](#faq)

</div>

<p align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/pictures/race-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="docs/pictures/race-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/race-dark.svg">
  <img src="docs/pictures/race-light.svg" width="100%" alt="Machine learning benchmark, sanguine against scikit-learn. Gradient boosting: 290 ms against 11.6 s. Random forest: 349 ms against 9.2 s. Mean shift: 9 ms against 2.4 s. t-SNE: 338 ms against 2.2 s.">
</picture>
</p>

<p align="center"><sub>Time to run the same workload with the same settings, on an Apple M4. The bars run in real time.</sub></p>

sanguine is a native rewrite of scikit-learn. It has the same models, parameters and defaults, and its results are checked against scikit-learn's.

- **4.4× faster** at the median, across 716 benchmarks against scikit-learn 1.10
- **8.2× less memory** at the median, for the whole process
- **Matching results**, checked against scikit-learn in every benchmark
- **Compiles to a native program** that does not need Python

> [!NOTE]
> sanguine is young, and so is Blood, which is pre-alpha. Expect breaking changes, and keep it out of production for now.

## Get started

On macOS (Apple Silicon) or Linux, this makes a new project, and installs [Blood](https://github.com/anomalyco/blood) if you do not have it:

```sh
curl -fsSL https://raw.githubusercontent.com/SulthanAbiyyu/sanguine/main/install.sh | sh -s my_project
```

```sh
cd my_project
blood run
```

It trains a random forest on the iris flowers and prints `accuracy: 0.9736842105263158`. The program is in `main.blood`:

```blood
pub fn main() -> u8 fails { sanguine.Error, std.sys.IoError } {
    provide { std.sys.Host, std.tasks.PoolTasks } {
        let iris = sanguine.datasets.load_iris()
        let parts = sanguine.model_selection.train_test_split(iris.x, iris.y, .Rest, .Share(0.25), .Shuffled(0))?

        let forest = sanguine.ensemble.RandomForestClassifier { count: 200 }
        forest.fit(parts.x_train, parts.y_train, [])?

        let accuracy = forest.score(parts.x_test, parts.y_test)?
        std.sys.Stdio.write_out("accuracy: ${accuracy}\n")?
        0
    }
}
```

scikit-learn gives the same accuracy for this data and seed. CI runs this program on every change.

To add sanguine to a project that you already have:

```sh
blood pkg add https://github.com/SulthanAbiyyu/sanguine --path=sanguine --branch=main --caps=.Env,.Fs,.Scheduler
```

Your own `package.blood` also needs these in its `caps`.

## Compared with the scikit-learn API

| scikit-learn (Python) | sanguine (Blood) |
|---|---|
| `Ridge(alpha=0.5)` | `Ridge { alpha: 0.5 }` |
| `model.fit(X, y)` | `model.fit(x, y)?` |
| `model.predict(X)` | `model.predict(x)?` |
| `random_state=0` | `seed: 0` |

Parameters are fields with scikit-learn's defaults, and `fit` fills in what the model learned. Seeds draw the same random numbers as NumPy, so a seeded forest grows the same trees. The compiler catches a misspelled parameter before anything runs.

## Benchmarks

Every feature has a benchmark against scikit-learn 1.10. So do most models on sparse tables. sanguine is faster in 713 of the 716. Some examples:

| Model | scikit-learn | sanguine | Speedup |
|---|--:|--:|--:|
| Mean shift | 2,370 ms | 9.3 ms | **255×** |
| Gradient boosting classifier | 11,607 ms | 290 ms | **40×** |
| Random forest classifier | 2,094 ms | 85 ms | **25×** |
| Support vector classifier (SVC) | 323 ms | 21.7 ms | **15×** |
| Decision tree classifier | 279 ms | 24.6 ms | **11×** |
| TF-IDF vectorizer | 90.1 ms | 9.1 ms | **9.9×** |
| t-SNE | 2,215 ms | 338 ms | **6.5×** |
| Linear regression | 7.8 ms | 1.8 ms | **4.4×** |
| Histogram gradient boosting classifier | 4,367 ms | 1,224 ms | **3.6×** |
| K-means | 15.9 ms | 8.0 ms | **2.0×** |
| Ridge regression | 1.6 ms | 0.9 ms | **1.7×** |

[See all 716 reports](docs/benchmarks/README.md), with time, CPU, memory and the largest difference in the results.

Measured on an Apple M4 with 10 cores. sanguine uses all cores where that helps, while scikit-learn runs with its defaults, which for some models means one core. Counted in total CPU time, sanguine uses 2.3× less at the median, and more in about one of five cases. Memory is for the whole process, so scikit-learn's side includes Python and NumPy. A few things come out close to even, and [the plan lists them](docs/PLAN.md#still-slower-than-scikit-learn).

## Features

sanguine has 523 of scikit-learn's 582 public names. The other 59 only make sense in Python, such as `BaseEstimator` and the warning classes. [Every name is on the feature map](docs/FEATURES.md).

| | |
|---|---|
| **Classification and regression** | Linear and logistic regression, ridge, lasso, elastic net, SGD, SVM, nearest neighbours, naive Bayes, Gaussian processes, neural networks |
| **Trees and ensembles** | Decision trees, random forests, extra trees, gradient boosting, histogram gradient boosting, AdaBoost, bagging, stacking, isolation forest |
| **Clustering** | K-means, DBSCAN, HDBSCAN, OPTICS, mean shift, spectral, agglomerative, Birch, Gaussian mixtures |
| **Dimensionality reduction** | PCA, truncated SVD, NMF, ICA, LDA, t-SNE, Isomap, locally linear embedding |
| **Preparing data** | Scalers, encoders, imputers, polynomial and spline features, feature selection, text vectorizers, pipelines |
| **Choosing a model** | Cross-validation, grid, random and halving search, calibration, more than 100 metrics, plots as SVG |

Models that take sparse tables in scikit-learn take them here too, all but `FunctionTransformer`, and give the same answers as for full tables. Some models still lack other options that scikit-learn has. [The plan](docs/PLAN.md#ticked-but-with-fewer-options) lists what is missing.

## Testing

- **Checked against scikit-learn.** Each benchmark compares the results with scikit-learn's and fails when they differ by more than the tolerance in its report.
- **Tested on every change**, on Linux and macOS, in development and release builds. New random seeds go through the property tests every night.
- **No foreign code in the library.** It is pure Blood. If you want your system's BLAS and LAPACK, add the optional `native` package. The benchmarks use it.
- **Limited by the compiler.** The library cannot reach the network. Dataset downloads are in the separate `data` package.

## FAQ

### Is sanguine a drop-in replacement for scikit-learn?

No. It has the same models, parameters and defaults, but you call it from Blood, not from Python.

### Why is it faster than scikit-learn?

There is no interpreter between the steps, the inner loops work on several numbers at once, and most of the heavy work spreads over all cores. Many algorithms were also reworked to do less.

### Does it need Python or NumPy?

No. Python only runs the benchmarks, because they compare with scikit-learn.

### Does it run on a GPU?

No. All numbers here are from the CPU.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) explains the setup, the tests and how a change gets merged. [The plan](docs/PLAN.md) has the design and what is next. Everyone who takes part follows the [code of conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE). sanguine is based on scikit-learn, which has the [BSD 3-Clause license](licenses/scikit-learn.txt).
