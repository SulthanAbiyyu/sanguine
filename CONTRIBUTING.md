# Contributing to sanguine

Bug reports, missing options, faster code and better docs are all welcome. Please follow the [code of conduct](CODE_OF_CONDUCT.md).

## Report a bug

[Open an issue](https://github.com/SulthanAbiyyu/sanguine/issues/new) with:

- The smallest program that shows the problem
- What you expected. If scikit-learn gives another result, add its code and output
- Your system, and what `blood --version` prints

## Set up

You need [Blood 0.0.23](https://github.com/anomalyco/blood#get-started) and git. On Linux, also install OpenBLAS (`libopenblas-dev` on Ubuntu). The benchmarks need [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/SulthanAbiyyu/sanguine && cd sanguine
git config core.hooksPath .githooks
blood test
```

The second line turns on the checks that run before every commit.

## Find something to do

- [Options that are still missing](docs/PLAN.md#ticked-but-with-fewer-options)
- [Cases that are still slow](docs/PLAN.md#still-slower-than-scikit-learn)
- [Open issues](https://github.com/SulthanAbiyyu/sanguine/issues)

For something big, open an issue first, so that nobody does the same work twice.

## Make a change

1. Fork the repository and make a branch from `main`, named after the work: `feat/sparse-pca`, `fix/kmeans-ties`.
2. Make one commit per feature or fix, and start its message with the kind and the module: `feat(cluster): sparse input for KMeans`.
3. Push the branch and open a pull request to `main`. Say what changes for people who use the library.

A feature needs three things:

- **Code**, marked with `/// sklearn: <module>.<name>` if it is a public name of scikit-learn
- **Tests** in the `*_tests.blood` file next to it, with values from scikit-learn and the edge cases
- **A benchmark** against scikit-learn, with the report that it writes

A bug fix needs a test that fails without the fix.

These commands help while you work:

```sh
blood test -k KMeans                                        # tests with this name
blood check && blood lint                                   # must have no findings
uv run --project tools python tools/bench.py run KMeans     # runs one benchmark and writes its report
python3 -I tools/features.py                                # updates the feature map
```

Do not edit `docs/FEATURES.md` or the files in `docs/benchmarks` by hand. The tools write them.

## Review and merge

Nobody pushes to `main` directly. CI must pass on Linux and macOS, and every benchmark must still give scikit-learn's results. Then the maintainer, [@SulthanAbiyyu](https://github.com/SulthanAbiyyu), reviews the pull request and merges it.

Your contribution gets the [MIT license](LICENSE) of the project.
