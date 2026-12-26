import numpy as np
from sklearn import random_projection

from cases import case

@case("1000000 numbers of rows", features=['random_projection.johnson_lindenstrauss_min_dim'], tolerance=0)
def johnson_lindenstrauss_min_dim():
    rows = np.arange(1, 1_000_001)
    return lambda: random_projection.johnson_lindenstrauss_min_dim(rows, eps=0.1)
