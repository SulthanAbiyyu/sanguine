import numpy as np
from sklearn import feature_selection, linear_model, model_selection

from cases import case


def kinds(rows, cols):
    x = np.random.RandomState(0).standard_normal((rows, cols))
    y = np.arange(rows) % 4
    x[:, ::3] += y[:, None] * 0.02
    return x, y.astype(float)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.f_classif'], tolerance=1e-7)
def f_classif():
    x, y = kinds(20_000, 100)
    return lambda: np.concatenate(feature_selection.f_classif(x, y))

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.chi2'], tolerance=1e-7)
def chi2():
    x, y = kinds(20_000, 100)
    x = np.abs(x)
    return lambda: np.concatenate(feature_selection.chi2(x, y))

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.r_regression'], tolerance=1e-9)
def r_regression():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.r_regression(x, y)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.f_regression'], tolerance=1e-7)
def f_regression():
    x, y = kinds(20_000, 100)
    return lambda: np.concatenate(feature_selection.f_regression(x, y))

@case("3000 rows, 8 columns, 4 classes", features=['feature_selection.mutual_info_classif'], tolerance=1e-7)
def mutual_info_classif():
    x, y = kinds(3000, 8)
    return lambda: feature_selection.mutual_info_classif(x, y, random_state=0)

@case("3000 rows, 8 columns, a number as the target", features=['feature_selection.mutual_info_regression'], tolerance=1e-7)
def mutual_info_regression():
    x, y = kinds(3000, 8)
    return lambda: feature_selection.mutual_info_regression(x, x[:, 0], random_state=0)
