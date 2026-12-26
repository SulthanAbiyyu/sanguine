import numpy as np
from sklearn import multioutput
from sklearn.linear_model import LogisticRegression, Ridge

from cases import case
from cases.multiclass import camps


def spread_targets(x):
    return np.random.RandomState(1).standard_normal((len(x), 8)) + x[:, :8] - x[:, 1:9]


def spread_marks(x):
    return (spread_targets(x) > 0).astype(float)

@case("20000 rows, 20 columns, 8 targets, Ridge", features=['multioutput.MultiOutputRegressor'], tolerance=1e-9)
def MultiOutputRegressor():
    x, _ = camps(20_000, 20, 6)
    y = spread_targets(x)
    return lambda: multioutput.MultiOutputRegressor(Ridge()).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 8 targets, LogisticRegression", features=['multioutput.MultiOutputClassifier'], tolerance=0)
def MultiOutputClassifier():
    x, _ = camps(20_000, 20, 6)
    y = spread_marks(x)
    return lambda: multioutput.MultiOutputClassifier(LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 8 targets, Ridge", features=['multioutput.RegressorChain'], tolerance=1e-9)
def RegressorChain():
    x, _ = camps(20_000, 20, 6)
    y = spread_targets(x)
    return lambda: multioutput.RegressorChain(Ridge()).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 8 targets, LogisticRegression", features=['multioutput.ClassifierChain'], tolerance=0)
def ClassifierChain():
    x, _ = camps(20_000, 20, 6)
    y = spread_marks(x)
    return lambda: multioutput.ClassifierChain(LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)
