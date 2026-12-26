import numpy as np
from sklearn import pipeline, preprocessing

from cases import case

@case("50000 rows, 10 columns", features=['pipeline.Pipeline'], tolerance=1e-12)
def Pipeline():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: pipeline.Pipeline([("a", preprocessing.StandardScaler()), ("b", preprocessing.MinMaxScaler())]).fit(x).transform(x)

@case("50000 rows, 10 columns", features=['pipeline.make_pipeline'], tolerance=1e-12)
def new_pipeline():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: pipeline.make_pipeline(preprocessing.StandardScaler(), preprocessing.MinMaxScaler()).fit_transform(x)

@case("50000 rows, 10 columns", features=['pipeline.FeatureUnion'], tolerance=1e-12)
def FeatureUnion():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: pipeline.FeatureUnion([("a", preprocessing.StandardScaler()), ("b", preprocessing.MinMaxScaler())]).fit_transform(x)

@case("50000 rows, 10 columns", features=['pipeline.make_union'], tolerance=1e-12)
def new_union():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: pipeline.make_union(preprocessing.StandardScaler(), preprocessing.MinMaxScaler()).fit_transform(x)
