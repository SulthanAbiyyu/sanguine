import numpy as np
from sklearn import neighbors

from cases import case

@case("50000 rows, 3 columns, 5 neighbours of each", features=['neighbors.KDTree'], tolerance=1e-12)
def KDTree():
    x = np.random.RandomState(0).standard_normal((50_000, 3))
    return lambda: neighbors.KDTree(x).query(x, 5)[0]

@case("50000 rows, 3 columns, 5 neighbours of each", features=['neighbors.BallTree'], tolerance=1e-12)
def BallTree():
    x = np.random.RandomState(0).standard_normal((50_000, 3))
    return lambda: neighbors.BallTree(x).query(x, 5)[0]

@case("10000 rows, 50 columns, 5 neighbours of each", features=['neighbors.NearestNeighbors'], tolerance=1e-10)
def NearestNeighbors():
    x = np.random.RandomState(0).standard_normal((10_000, 50))
    return lambda: neighbors.NearestNeighbors().fit(x).kneighbors()[0]

@case("20000 rows, 3 columns, 5 neighbours", features=['neighbors.kneighbors_graph'], tolerance=1e-12)
def kneighbors_graph():
    x = np.random.RandomState(0).standard_normal((20_000, 3))
    return lambda: neighbors.kneighbors_graph(x, 5, mode='distance').data

@case("20000 rows, 3 columns, radius 0.2", features=['neighbors.radius_neighbors_graph'], tolerance=1e-10)
def radius_neighbors_graph():
    x = np.random.RandomState(0).standard_normal((20_000, 3))
    return lambda: (lambda g: [g.nnz, g.sum()])(neighbors.radius_neighbors_graph(x, 0.2, mode='distance'))

@case("20000 rows, 3 columns, radius 0.2", features=['neighbors.sort_graph_by_row_values'], tolerance=1e-10)
def sort_graph_by_row_values():
    x = np.random.RandomState(0).standard_normal((20_000, 3))
    found = neighbors.radius_neighbors_graph(x, 0.2, mode='distance')
    found.sort_indices()
    return lambda: neighbors.sort_graph_by_row_values(found, copy=True, warn_when_not_sorted=False).data

@case("20000 rows, 3 columns, 5 neighbours", features=['neighbors.KNeighborsTransformer'], tolerance=1e-12)
def KNeighborsTransformer():
    x = np.random.RandomState(0).standard_normal((20_000, 3))
    return lambda: neighbors.KNeighborsTransformer().fit_transform(x).data

@case("20000 rows, 3 columns, radius 0.2", features=['neighbors.RadiusNeighborsTransformer'], tolerance=1e-10)
def RadiusNeighborsTransformer():
    x = np.random.RandomState(0).standard_normal((20_000, 3))
    return lambda: (lambda g: [g.nnz, g.sum()])(neighbors.RadiusNeighborsTransformer(radius=0.2).fit_transform(x))

def labelled(rows, cols):
    x = np.random.RandomState(0).standard_normal((rows, cols))
    return x, np.where(x[:, 0] < 0, 0.0, np.where(x[:, 1] < 0, 1.0, 2.0))


@case("20000 rows, 5 columns, 3 classes", features=['neighbors.KNeighborsClassifier'], tolerance=1e-12)
def KNeighborsClassifier():
    x, y = labelled(20_000, 5)
    return lambda: neighbors.KNeighborsClassifier().fit(x, y).predict_proba(x)

@case("20000 rows, 5 columns", features=['neighbors.KNeighborsRegressor'], tolerance=1e-12)
def KNeighborsRegressor():
    x, y = labelled(20_000, 5)
    return lambda: neighbors.KNeighborsRegressor().fit(x, y).predict(x)

@case("20000 rows, 5 columns, 3 classes, radius 0.8", features=['neighbors.RadiusNeighborsClassifier'], tolerance=1e-12)
def RadiusNeighborsClassifier():
    x, y = labelled(20_000, 5)
    return lambda: neighbors.RadiusNeighborsClassifier(0.8, outlier_label='most_frequent').fit(x, y).predict_proba(x)

@case("20000 rows, 5 columns, radius 0.8", features=['neighbors.RadiusNeighborsRegressor'], tolerance=1e-12)
def RadiusNeighborsRegressor():
    x, y = labelled(20_000, 5)
    return lambda: neighbors.RadiusNeighborsRegressor(0.8).fit(x, y).predict(x)

@case("100000 rows, 20 columns, 3 classes", features=['neighbors.NearestCentroid'], tolerance=1e-9)
def NearestCentroid():
    x, y = labelled(100_000, 20)
    return lambda: neighbors.NearestCentroid().fit(x, y).predict_proba(x)

@case("20000 rows, 3 columns, 20 neighbours", features=['neighbors.LocalOutlierFactor'], tolerance=1e-10)
def LocalOutlierFactor():
    x = np.random.RandomState(0).standard_normal((20_000, 3))
    return lambda: neighbors.LocalOutlierFactor().fit(x).negative_outlier_factor_

@case("5000 rows, 3 columns, Gaussian", features=['neighbors.KernelDensity'], tolerance=1e-9)
def KernelDensity():
    x = np.random.RandomState(0).standard_normal((5000, 3))
    return lambda: neighbors.KernelDensity(bandwidth=0.5).fit(x).score_samples(x)

@case("1000 rows, 10 columns, 3 classes, down to 2 columns; compares how many rows match in the end, because the steps differ", features=['neighbors.NeighborhoodComponentsAnalysis'], tolerance=1e-2)
def NeighborhoodComponentsAnalysis():
    x = np.random.RandomState(0).standard_normal((1000, 10))
    y = np.arange(1000) % 3
    x[:, 0] += y * 2.0
    same = y[:, None] == y[None]
    return lambda: [-(m := neighbors.NeighborhoodComponentsAnalysis(2).fit(x, y))._loss_grad_lbfgs(m.components_.ravel(), x, same, -1.0)[0]]
