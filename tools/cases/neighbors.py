import numpy as np
from sklearn import neighbors

from cases import case

@case("50000 rows, 3 columns, 5 neighbours of each", features=['neighbors.KDTree'], tolerance=1e-12)
def KDTree():
    x = np.random.RandomState(0).standard_normal((50_000, 3))
    return lambda: neighbors.KDTree(x).query(x, 5)[0]

@case("50000 rows, 3 columns, 5 neighbours of each", features=['neighbors.BallTree'], tolerance=1e-12)
def BallTree():
    x = np.random.RandomState(0).standard_normal((50_000, 3))
    return lambda: neighbors.BallTree(x).query(x, 5)[0]
