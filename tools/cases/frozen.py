import numpy as np
from sklearn import frozen, preprocessing

from cases import case

@case("A fitted scaler, 100000 rows, 10 columns", features=['frozen.FrozenEstimator'], tolerance=1e-12)
def FrozenEstimator():
    x = np.random.RandomState(0).standard_normal((100_000, 10)); m = frozen.FrozenEstimator(preprocessing.StandardScaler().fit(x))
    return lambda: m.fit(x, None).transform(x)
