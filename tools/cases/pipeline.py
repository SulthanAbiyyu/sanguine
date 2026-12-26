import numpy as np
from sklearn import pipeline, preprocessing

from cases import case

@case("50000 rows, 10 columns", features=['pipeline.Pipeline'], tolerance=1e-12)
def Pipeline():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: pipeline.Pipeline([("a", preprocessing.StandardScaler()), ("b", preprocessing.MinMaxScaler())]).fit(x).transform(x)
