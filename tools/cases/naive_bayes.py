import numpy as np
from sklearn import naive_bayes

from cases import case


def groups(rows, cols, classes):
    i, j = np.arange(rows)[:, None], np.arange(cols)
    x = np.floor(np.random.RandomState(0).uniform(size=(rows, cols)) * (2 + (i % classes + j) % 5))
    return x, (np.arange(rows) % classes).astype(float)


@case("50000 rows, 20 columns, 5 classes", features=['naive_bayes.GaussianNB'], tolerance=1e-10)
def GaussianNB():
    x, y = groups(50_000, 20, 5)
    return lambda: naive_bayes.GaussianNB().fit(x, y).predict_proba(x)

@case("50000 rows, 20 columns, 5 classes", features=['naive_bayes.MultinomialNB'], tolerance=1e-10)
def MultinomialNB():
    x, y = groups(50_000, 20, 5)
    return lambda: naive_bayes.MultinomialNB().fit(x, y).predict_proba(x)

@case("50000 rows, 20 columns, 5 classes", features=['naive_bayes.ComplementNB'], tolerance=1e-10)
def ComplementNB():
    x, y = groups(50_000, 20, 5)
    return lambda: naive_bayes.ComplementNB().fit(x, y).predict_proba(x)

@case("50000 rows, 20 columns, 5 classes", features=['naive_bayes.BernoulliNB'], tolerance=1e-10)
def BernoulliNB():
    x, y = groups(50_000, 20, 5)
    return lambda: naive_bayes.BernoulliNB().fit(x, y).predict_proba(x)

@case("50000 rows, 20 columns, 5 classes", features=['naive_bayes.CategoricalNB'], tolerance=1e-10)
def CategoricalNB():
    x, y = groups(50_000, 20, 5)
    return lambda: naive_bayes.CategoricalNB().fit(x, y).predict_proba(x)
