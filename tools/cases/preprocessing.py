import numpy as np
from sklearn import preprocessing

from cases import case


def samples(rows, cols):
    return np.random.RandomState(0).randn(rows, cols)

@case("20000 rows, 20 columns", features=['preprocessing.StandardScaler', 'base.TransformerMixin'], tolerance=1e-12)
def standard_scaler():
    x = samples(20_000, 20)
    return lambda: preprocessing.StandardScaler().fit_transform(x)
