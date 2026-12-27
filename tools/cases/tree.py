import numpy as np
from sklearn import tree

from cases import case


def hills(rows, cols):
    r = np.random.RandomState(0)
    x = r.standard_normal((rows, cols))
    return x, x[:, 0] * x[:, 1] + 2.0 * np.maximum(x[:, 2], 0.0) + 0.3 * r.standard_normal(rows)


def valleys(rows, cols):
    x, y = hills(rows, cols)
    return x, np.digitize(y, [0.0, 1.0]).astype(float)


@case("20000 rows, 20 columns, at least 5 rows per leaf, fit and predict", features=['tree.DecisionTreeRegressor'], tolerance=1e-6)
def DecisionTreeRegressor():
    x, y = hills(20_000, 20)
    return lambda: tree.DecisionTreeRegressor(min_samples_leaf=5, random_state=0).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 3 classes, fully grown, fit and predict", features=['tree.DecisionTreeClassifier'], tolerance=1e-6)
def DecisionTreeClassifier():
    x, y = valleys(20_000, 20)
    return lambda: tree.DecisionTreeClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("50000 rows, 20 columns, at least 5 rows per leaf, fit and predict", features=['tree.ExtraTreeRegressor'], tolerance=1e-6)
def ExtraTreeRegressor():
    x, y = hills(50_000, 20)
    return lambda: tree.ExtraTreeRegressor(min_samples_leaf=5, max_features=None, random_state=0).fit(x, y).predict(x)

@case("50000 rows, 20 columns, 3 classes, fully grown, 4 columns per node, fit and predict", features=['tree.ExtraTreeClassifier'], tolerance=1e-6)
def ExtraTreeClassifier():
    x, y = valleys(50_000, 20)
    return lambda: tree.ExtraTreeClassifier(random_state=0).fit(x, y).predict_proba(x)

@case("the tree of 20000 rows and 20 columns with at least 20 rows per leaf", features=['tree.export_text'], tolerance=1e-12)
def export_text():
    x, y = hills(20_000, 20)
    m = tree.DecisionTreeRegressor(min_samples_leaf=20, random_state=0).fit(x, y)
    return lambda: np.frombuffer(tree.export_text(m, max_depth=100).encode(), np.uint8)

@case("the tree of 20000 rows and 20 columns with at least 20 rows per leaf, in color", features=['tree.export_graphviz'], tolerance=1e-12)
def export_graphviz():
    x, y = hills(20_000, 20)
    m = tree.DecisionTreeRegressor(min_samples_leaf=20, random_state=0).fit(x, y)
    return lambda: np.frombuffer(tree.export_graphviz(m, filled=True).encode(), np.uint8)

def places(m):
    # plot_tree without matplotlib: the labels, the layout and the scaling, but no drawing.
    from sklearn.tree._export import _MPLTreeExporter
    from sklearn.tree._reingold_tilford import buchheim

    top = buchheim(_MPLTreeExporter()._make_tree(0, m.tree_, m.criterion))
    wide = top.max_extents()[0] + 1
    out, open_ = [], [top]
    while open_:
        node = open_.pop()
        out.append((node.x + 0.5) / wide)
        open_.extend(reversed(node.children))
    return np.array(out)


@case("the tree of 5000 rows and 20 columns with at least 20 rows per leaf", features=['tree.plot_tree'], tolerance=1e-12)
def plot_tree():
    x, y = hills(5_000, 20)
    m = tree.DecisionTreeRegressor(min_samples_leaf=20, random_state=0).fit(x, y)
    return lambda: places(m)


@case("20000 rows, 20 columns, one pushing up and one down, at least 5 rows per leaf, fit and predict", features=['tree.DecisionTreeRegressor'], tolerance=1e-6)
def trends_DecisionTreeRegressor():
    x, y = hills(20_000, 20)
    trends = [0, 0, 1, -1] + 16 * [0]
    return lambda: tree.DecisionTreeRegressor(min_samples_leaf=5, monotonic_cst=trends, random_state=0).fit(x, y).predict(x)


def ridges(rows, cols):
    x, y = hills(rows, cols)
    return x, np.floor(np.c_[y, x[:, 4] * x[:, 5] + x[:, 1], np.maximum(x[:, 6], x[:, 0])] * 1024) / 1024


def gorges(rows, cols):
    x, y = ridges(rows, cols)
    return x, np.c_[np.digitize(y[:, 0], [0.0, 1.0]), y[:, 1] >= 0, y[:, 2] >= 0].astype(float)


@case("20000 rows, 20 columns, 3 targets, at least 5 rows per leaf, fit and predict", features=['tree.DecisionTreeRegressor'], tolerance=1e-6)
def targets_DecisionTreeRegressor():
    x, y = ridges(20_000, 20)
    return lambda: tree.DecisionTreeRegressor(min_samples_leaf=5, random_state=0).fit(x, y).predict(x)


@case("20000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, fully grown, fit and predict", features=['tree.DecisionTreeClassifier'], tolerance=1e-6)
def targets_DecisionTreeClassifier():
    x, y = gorges(20_000, 20)
    return lambda: np.concatenate([p.ravel() for p in tree.DecisionTreeClassifier(random_state=0).fit(x, y).predict_proba(x)])


@case("50000 rows, 20 columns, 3 targets, at least 5 rows per leaf, fit and predict", features=['tree.ExtraTreeRegressor'], tolerance=1e-6)
def targets_ExtraTreeRegressor():
    x, y = ridges(50_000, 20)
    return lambda: tree.ExtraTreeRegressor(min_samples_leaf=5, max_features=None, random_state=0).fit(x, y).predict(x)


@case("50000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, fully grown, fit and predict", features=['tree.ExtraTreeClassifier'], tolerance=1e-6)
def targets_ExtraTreeClassifier():
    x, y = gorges(50_000, 20)
    return lambda: np.concatenate([p.ravel() for p in tree.ExtraTreeClassifier(random_state=0).fit(x, y).predict_proba(x)])
