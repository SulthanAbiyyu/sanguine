"""Models that take tables without their zeros."""
import numpy as np
from scipy.sparse import csr_matrix
from sklearn import naive_bayes

from cases import case


def thin(rows, cols, few, classes):
    r = np.random.RandomState(0)
    where, size, step = r.uniform(size=rows * few), r.uniform(size=rows * few), cols // few
    k = np.arange(rows * few)
    places = k % few * step + (where * step).astype(np.int64)
    values = np.ceil(size * (2 + (k // few % classes + places) % 5))
    x = csr_matrix((values, places.astype(np.int32), np.arange(rows + 1, dtype=np.int32) * few), shape=(rows, cols))
    return x, (np.arange(rows) % classes).astype(float)


@case("20000 rows, 5000 columns, 50 values a row, 5 classes", features=['naive_bayes.MultinomialNB'], tolerance=1e-10)
def sparse_MultinomialNB():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: naive_bayes.MultinomialNB().fit(x, y).predict_proba(x)


@case("20000 rows, 5000 columns, 50 values a row, 5 classes", features=['naive_bayes.ComplementNB'], tolerance=1e-10)
def sparse_ComplementNB():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: naive_bayes.ComplementNB().fit(x, y).predict_proba(x)


@case("20000 rows, 5000 columns, 50 values a row, 5 classes", features=['naive_bayes.BernoulliNB'], tolerance=1e-10)
def sparse_BernoulliNB():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: naive_bayes.BernoulliNB().fit(x, y).predict_proba(x)
