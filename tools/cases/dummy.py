import numpy as np
from sklearn import dummy

from cases import case


def labels(rows):
    return np.random.RandomState(0).randint(0, 5, rows).astype(float)


@case("100000 rows, 5 classes", features=['dummy.DummyClassifier'], tolerance=1e-12)
def dummy_classifier():
    y = labels(100_000)
    x = np.zeros((100_000, 1))
    return lambda: dummy.DummyClassifier(strategy="stratified", random_state=0).fit(x, y).predict(x)

@case("100000 rows", features=['dummy.DummyRegressor'], tolerance=1e-12)
def dummy_regressor():
    x = np.zeros((100_000, 1))
    y = np.random.RandomState(0).randn(100_000)
    return lambda: dummy.DummyRegressor(strategy="median").fit(x, y).predict(x)
