import numpy as np
from sklearn import impute

from cases import case


def holed(rows, cols):
    r = np.random.RandomState(0)
    x = r.standard_normal((rows, cols))
    x += r.standard_normal((rows, 1))
    x[r.random_sample((rows, cols)) < 0.1] = np.nan
    return x

@case("100000 rows, 20 columns, a tenth missing", features=['impute.MissingIndicator'], tolerance=0)
def MissingIndicator():
    x = holed(100_000, 20)
    return lambda: impute.MissingIndicator().fit(x).transform(x).astype(float)

@case("100000 rows, 20 columns, a tenth missing", features=['impute.SimpleImputer'], tolerance=1e-9)
def SimpleImputer():
    x = holed(100_000, 20)
    return lambda: impute.SimpleImputer().fit(x).transform(x)

@case("5000 rows, 20 columns, a tenth missing", features=['impute.KNNImputer'], tolerance=1e-9)
def KNNImputer():
    x = holed(5000, 20)
    return lambda: impute.KNNImputer().fit(x).transform(x)

@case("10000 rows, 20 columns, a tenth missing", features=['impute.IterativeImputer'], tolerance=1e-6)
def IterativeImputer():
    x = holed(10_000, 20)
    return lambda: impute.IterativeImputer().fit_transform(x)
