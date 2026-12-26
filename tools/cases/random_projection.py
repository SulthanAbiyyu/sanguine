import numpy as np
from sklearn import random_projection

from cases import case

@case("1000000 numbers of rows", features=['random_projection.johnson_lindenstrauss_min_dim'], tolerance=0)
def johnson_lindenstrauss_min_dim():
    rows = np.arange(1, 1_000_001)
    return lambda: random_projection.johnson_lindenstrauss_min_dim(rows, eps=0.1)

@case("5000 rows, 2000 columns, down to 200", features=['random_projection.GaussianRandomProjection'], tolerance=1e-9)
def GaussianRandomProjection():
    x = np.random.RandomState(0).standard_normal((5000, 2000))
    return lambda: random_projection.GaussianRandomProjection(200, random_state=0).fit(x).transform(x)

@case("5000 rows, 2000 columns, down to 200", features=['random_projection.SparseRandomProjection'], tolerance=1e-9)
def SparseRandomProjection():
    x = np.random.RandomState(0).standard_normal((5000, 2000))
    return lambda: random_projection.SparseRandomProjection(200, random_state=0, dense_output=True).fit(x).transform(x)
