import numpy as np
from sklearn import cross_decomposition

from cases import case


def twins(rows, p, q):
    r = np.random.RandomState(0)
    h = r.standard_normal((rows, 5))
    ways_x, x = r.standard_normal((5, p)), r.standard_normal((rows, p))
    ways_y, y = r.standard_normal((5, q)), r.standard_normal((rows, q))
    return x + h @ ways_x, y + h @ ways_y

@case("20000 rows, 50 and 10 columns, 3 directions", features=['cross_decomposition.PLSRegression'], tolerance=1e-8)
def PLSRegression():
    x, y = twins(20_000, 50, 10)
    return lambda: cross_decomposition.PLSRegression(3).fit(x, y).coef_.T

@case("20000 rows, 50 and 10 columns, 3 directions", features=['cross_decomposition.PLSCanonical'], tolerance=1e-6)
def PLSCanonical():
    x, y = twins(20_000, 50, 10)
    return lambda: cross_decomposition.PLSCanonical(3).fit(x, y).coef_.T

@case("20000 rows, 50 and 10 columns, 3 directions", features=['cross_decomposition.CCA'], tolerance=1e-6)
def CCA():
    x, y = twins(20_000, 50, 10)
    return lambda: cross_decomposition.CCA(3).fit(x, y).coef_.T

@case("20000 rows, 50 and 10 columns, 3 directions", features=['cross_decomposition.PLSSVD'], tolerance=1e-9)
def PLSSVD():
    x, y = twins(20_000, 50, 10)
    return lambda: cross_decomposition.PLSSVD(3).fit(x, y).x_weights_
