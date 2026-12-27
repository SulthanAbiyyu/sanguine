# sanguine

scikit-learn, rewritten in [Blood](https://github.com/anomalyco/blood). The library is pure Blood with no FFI.
The optional `data` package downloads scikit-learn's datasets. The optional `native` package hands matrix products and LU factors to the system's BLAS and LAPACK (Accelerate or OpenBLAS), and the benchmarks use it.

**Status:** 523 of the 582 public names of scikit-learn work here, listed in [docs/FEATURES.md](docs/FEATURES.md). [docs/PLAN.md](docs/PLAN.md) says what is missing and why. Blood itself is pre-alpha, so expect breaking changes and do not use this in production.

## Set up

Install Blood 0.0.23 ([instructions](https://github.com/anomalyco/blood#get-started)) and [uv](https://docs.astral.sh/uv/), then:

```sh
git config core.hooksPath .githooks
blood test
```

## Use

```blood
let model = sanguine.linear_model.Ridge { alpha: 0.5 }
model.fit(x, y)?
let predicted = model.predict(x)?
```

Parameters are struct fields with scikit-learn's defaults. `fit` fills the learned fields, and failures are typed (`sanguine.Error`).

## Documents

| File | Contents |
|---|---|
| [docs/PLAN.md](docs/PLAN.md) | Design decisions, order of work, what counts as done |
| [docs/FEATURES.md](docs/FEATURES.md) | Progress for each scikit-learn name |
| [docs/benchmarks](docs/benchmarks/README.md) | Speed, CPU and memory against scikit-learn |
