# sanguine

scikit-learn, rewritten in [Blood](https://github.com/anomalyco/blood). The library is pure Blood with no FFI.
The optional `native` package hands matrix products to the system's BLAS (Accelerate or OpenBLAS), and the benchmarks use it.

**Status:** early. [docs/FEATURES.md](docs/FEATURES.md) lists every public scikit-learn name and whether it works here. Blood itself is pre-alpha, so expect breaking changes and do not use this in production.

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
