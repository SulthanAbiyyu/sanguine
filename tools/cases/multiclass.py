import numpy as np
from sklearn import multiclass
from sklearn.linear_model import LogisticRegression

from cases import case


def camps(rows, cols, classes):
    r = np.random.RandomState(0)
    places = r.standard_normal((classes, cols))
    y = np.arange(rows) % classes
    return 2 * r.standard_normal((rows, cols)) + places[y], y.astype(float)

@case("5000 rows, 20 columns, 6 classes, LogisticRegression", features=['multiclass.OneVsRestClassifier'], tolerance=0)
def OneVsRestClassifier():
    x, y = camps(5000, 20, 6)
    return lambda: multiclass.OneVsRestClassifier(LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)

@case("5000 rows, 20 columns, 6 classes, LogisticRegression", features=['multiclass.OneVsOneClassifier'], tolerance=0)
def OneVsOneClassifier():
    x, y = camps(5000, 20, 6)
    return lambda: multiclass.OneVsOneClassifier(LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)

@case("5000 rows, 20 columns, 6 classes, LogisticRegression", features=['multiclass.OutputCodeClassifier'], tolerance=0)
def OutputCodeClassifier():
    x, y = camps(5000, 20, 6)
    return lambda: multiclass.OutputCodeClassifier(LogisticRegression(tol=1e-8, max_iter=1000), random_state=0).fit(x, y).predict(x)
