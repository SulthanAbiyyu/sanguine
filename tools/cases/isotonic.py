import numpy as np
from sklearn import isotonic

from cases import case


def noisy_rise(rows):
    r = np.random.RandomState(0)
    x = r.random_sample(rows)
    return x, x * 3.0 + r.randn(rows)

@case("100000 rows", features=['isotonic.check_increasing'], tolerance=1e-12)
def check_increasing():
    x, y = noisy_rise(100_000)
    return lambda: np.array([float(isotonic.check_increasing(x, y))])

@case("100000 rows", features=['isotonic.isotonic_regression'], tolerance=1e-12)
def isotonic_regression():
    x, y = noisy_rise(100_000)
    return lambda: isotonic.isotonic_regression(y)

@case("100000 rows", features=['isotonic.IsotonicRegression'], tolerance=1e-12)
def IsotonicRegression():
    x, y = noisy_rise(100_000)
    return lambda: isotonic.IsotonicRegression().fit(x, y).predict(x)
