import numpy as np
from sklearn import ensemble

from cases import case
from cases.tree import gorges, hills, ridges, valleys


def stepped(y):
    return np.floor(y * 1024) / 1024

@case("10000 rows, 20 columns, 3 classes, 100 trees, fit and predict", features=['ensemble.RandomForestClassifier'], tolerance=1e-9)
def RandomForestClassifier():
    x, y = valleys(10_000, 20)
    return lambda: ensemble.RandomForestClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("10000 rows, 20 columns, 100 trees, fit and predict", features=['ensemble.RandomForestRegressor'], tolerance=1e-9)
def RandomForestRegressor():
    x, y = hills(10_000, 20)
    y = stepped(y)
    return lambda: ensemble.RandomForestRegressor(random_state=0).fit(x, y).predict(x)

@case("10000 rows, 20 columns, 3 classes, 100 trees, fit and predict", features=['ensemble.ExtraTreesClassifier'], tolerance=1e-9)
def ExtraTreesClassifier():
    x, y = valleys(10_000, 20)
    return lambda: ensemble.ExtraTreesClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("10000 rows, 20 columns, 100 trees, fit and predict", features=['ensemble.ExtraTreesRegressor'], tolerance=1e-9)
def ExtraTreesRegressor():
    x, y = hills(10_000, 20)
    y = stepped(y)
    return lambda: ensemble.ExtraTreesRegressor(random_state=0).fit(x, y).predict(x)

@case("50000 rows, 20 columns, 100 trees of depth 5, fit and transform", features=['ensemble.RandomTreesEmbedding'], tolerance=0)
def RandomTreesEmbedding():
    x, _ = hills(50_000, 20)
    return lambda: (lambda t: (t.sort_indices(), t.indices)[1])(ensemble.RandomTreesEmbedding(random_state=0).fit(x).transform(x).tocsr())

@case("50000 rows, 20 columns, 100 trees, fit and score", features=['ensemble.IsolationForest'], tolerance=1e-9)
def IsolationForest():
    x, _ = hills(50_000, 20)
    return lambda: ensemble.IsolationForest(random_state=0).fit(x).score_samples(x)

@case("20000 rows, 20 columns, 3 classes, 10 trees, fit and predict", features=['ensemble.BaggingClassifier'], tolerance=1e-9)
def BaggingClassifier():
    x, y = valleys(20_000, 20)
    return lambda: ensemble.BaggingClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("20000 rows, 20 columns, 10 trees, fit and predict", features=['ensemble.BaggingRegressor'], tolerance=1e-9)
def BaggingRegressor():
    x, y = hills(20_000, 20)
    y = stepped(y)
    return lambda: ensemble.BaggingRegressor(random_state=0).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 3 classes, 50 trees with one question, fit and predict", features=['ensemble.AdaBoostClassifier'], tolerance=1e-6)
def AdaBoostClassifier():
    x, y = valleys(20_000, 20)
    return lambda: ensemble.AdaBoostClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("20000 rows, 20 columns, 50 trees of depth 3, fit and predict", features=['ensemble.AdaBoostRegressor'], tolerance=1e-6)
def AdaBoostRegressor():
    x, y = hills(20_000, 20)
    y = stepped(y)
    return lambda: ensemble.AdaBoostRegressor(random_state=0).fit(x, y).predict(x)

def kinds():
    from sklearn.linear_model import LogisticRegression
    from sklearn.naive_bayes import GaussianNB
    from sklearn.tree import DecisionTreeClassifier

    return [('line', LogisticRegression(tol=1e-10, max_iter=1000)), ('bell', GaussianNB()), ('tree', DecisionTreeClassifier(max_depth=2, random_state=0))]


def numbers():
    from sklearn.linear_model import Ridge
    from sklearn.tree import DecisionTreeRegressor

    return [('line', Ridge()), ('tree', DecisionTreeRegressor(max_depth=2, random_state=0))]


@case("20000 rows, 20 columns, 3 classes, logistic regression, naive Bayes and a tree", features=['ensemble.VotingClassifier'], tolerance=1e-5)
def VotingClassifier():
    x, y = valleys(20_000, 20)
    return lambda: ensemble.VotingClassifier(kinds(), voting='soft').fit(x, y).predict_proba(x)

@case("20000 rows, 20 columns, ridge regression and a tree", features=['ensemble.VotingRegressor'], tolerance=1e-9)
def VotingRegressor():
    x, y = hills(20_000, 20)
    y = stepped(y)
    return lambda: ensemble.VotingRegressor(numbers()).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 3 classes, logistic regression, naive Bayes and a tree, 5 splits", features=['ensemble.StackingClassifier'], tolerance=0)
def StackingClassifier():
    from sklearn.linear_model import LogisticRegression
    x, y = valleys(20_000, 20)
    return lambda: ensemble.StackingClassifier(kinds(), LogisticRegression(tol=1e-10, max_iter=1000)).fit(x, y).predict(x)

@case("20000 rows, 20 columns, ridge regression and a tree, 5 splits", features=['ensemble.StackingRegressor'], tolerance=1e-9)
def StackingRegressor():
    from sklearn.linear_model import Ridge
    x, y = hills(20_000, 20)
    y = stepped(y)
    return lambda: ensemble.StackingRegressor(numbers(), Ridge()).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 100 trees, fit and predict", features=['ensemble.GradientBoostingRegressor'], tolerance=1e-6)
def GradientBoostingRegressor():
    x, y = hills(20_000, 20)
    y = stepped(y)
    return lambda: ensemble.GradientBoostingRegressor(random_state=0).fit(x, y).predict(x)

@case("10000 rows, 20 columns, 3 classes, 300 trees, fit and predict", features=['ensemble.GradientBoostingClassifier'], tolerance=1e-6)
def GradientBoostingClassifier():
    x, y = valleys(10_000, 20)
    return lambda: ensemble.GradientBoostingClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("100000 rows, 20 columns, 100 trees with 31 leaves, fit and predict", features=['ensemble.HistGradientBoostingRegressor'], tolerance=1e-6)
def HistGradientBoostingRegressor():
    x, y = hills(100_000, 20)
    y = stepped(y)
    return lambda: ensemble.HistGradientBoostingRegressor(random_state=0).fit(x, y).predict(x)

@case("100000 rows, 20 columns, 3 classes, up to 300 trees with 31 leaves, fit and predict", features=['ensemble.HistGradientBoostingClassifier'], tolerance=1e-6)
def HistGradientBoostingClassifier():
    x, y = valleys(100_000, 20)
    return lambda: ensemble.HistGradientBoostingClassifier(random_state=0).fit(x, y).predict_proba(x)


@case("10000 rows, 20 columns, one pushing up and one down, 2 classes, 100 trees, fit and predict", features=['ensemble.RandomForestClassifier'], tolerance=1e-9)
def trends_RandomForestClassifier():
    x, y = hills(10_000, 20)
    trends = [0, 0, 1, -1] + 16 * [0]
    return lambda: ensemble.RandomForestClassifier(monotonic_cst=trends, random_state=0).fit(x, y > 1.0).predict_proba(x)


@case("10000 rows, 20 columns, 3 targets, 100 trees, fit and predict", features=['ensemble.RandomForestRegressor'], tolerance=1e-9)
def targets_RandomForestRegressor():
    x, y = ridges(10_000, 20)
    return lambda: ensemble.RandomForestRegressor(random_state=0).fit(x, y).predict(x)


@case("10000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, 100 trees, fit and predict", features=['ensemble.RandomForestClassifier'], tolerance=1e-9)
def targets_RandomForestClassifier():
    x, y = gorges(10_000, 20)
    return lambda: np.concatenate([p.ravel() for p in ensemble.RandomForestClassifier(random_state=0).fit(x, y).predict_proba(x)])


@case("10000 rows, 20 columns, 3 targets, 100 trees, fit and predict", features=['ensemble.ExtraTreesRegressor'], tolerance=1e-9)
def targets_ExtraTreesRegressor():
    x, y = ridges(10_000, 20)
    return lambda: ensemble.ExtraTreesRegressor(random_state=0).fit(x, y).predict(x)


@case("10000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, 100 trees, fit and predict", features=['ensemble.ExtraTreesClassifier'], tolerance=1e-9)
def targets_ExtraTreesClassifier():
    x, y = gorges(10_000, 20)
    return lambda: np.concatenate([p.ravel() for p in ensemble.ExtraTreesClassifier(random_state=0).fit(x, y).predict_proba(x)])


@case("10000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict", features=['ensemble.RandomForestClassifier'], tolerance=1e-9)
def warm_RandomForestClassifier():
    x, y = valleys(10_000, 20)

    def run():
        m = ensemble.RandomForestClassifier(50, warm_start=True, random_state=0).fit(x, y)
        return m.set_params(n_estimators=100).fit(x, y).predict_proba(x)
    return run


@case("10000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict", features=['ensemble.ExtraTreesRegressor'], tolerance=1e-9)
def warm_ExtraTreesRegressor():
    x, y = hills(10_000, 20)

    def run():
        m = ensemble.ExtraTreesRegressor(50, warm_start=True, random_state=0).fit(x, y)
        return m.set_params(n_estimators=100).fit(x, y).predict(x)
    return run


@case("20000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict", features=['ensemble.GradientBoostingRegressor'], tolerance=1e-6)
def warm_GradientBoostingRegressor():
    x, y = hills(20_000, 20)
    y = stepped(y)

    def run():
        m = ensemble.GradientBoostingRegressor(n_estimators=50, warm_start=True, random_state=0).fit(x, y)
        return m.set_params(n_estimators=100).fit(x, y).predict(x)
    return run


@case("100000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict", features=['ensemble.HistGradientBoostingRegressor'], tolerance=1e-6)
def warm_HistGradientBoostingRegressor():
    x, y = hills(100_000, 20)
    y = stepped(y)

    def run():
        m = ensemble.HistGradientBoostingRegressor(max_iter=50, warm_start=True, random_state=0).fit(x, y)
        return m.set_params(max_iter=100).fit(x, y).predict(x)
    return run


@case("80000 rows to learn from and 20000 to watch, 20 columns, up to 100 trees, fit and predict", features=['ensemble.HistGradientBoostingRegressor'], tolerance=1e-6)
def watching_HistGradientBoostingRegressor():
    x, y = hills(100_000, 20)
    y = stepped(y)
    n = 80_000
    return lambda: ensemble.HistGradientBoostingRegressor(random_state=0).fit(x[:n], y[:n], X_val=x[n:], y_val=y[n:]).predict(x)
