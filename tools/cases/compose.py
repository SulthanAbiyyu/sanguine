import numpy as np
from sklearn import compose, linear_model, preprocessing

from cases import case
from cases.linear_model import regression

@case("50000 rows, 10 columns", features=['compose.ColumnTransformer'], tolerance=1e-12)
def ColumnTransformer():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: compose.ColumnTransformer([("a", preprocessing.StandardScaler(), [0, 1, 2, 3]), ("b", preprocessing.MinMaxScaler(), [4, 5, 6])], remainder="passthrough").fit_transform(x)

@case("50000 rows, 10 columns", features=['compose.make_column_transformer'], tolerance=1e-12)
def new_column_transformer():
    x = np.random.RandomState(0).randn(50_000, 10)
    return lambda: compose.make_column_transformer((preprocessing.StandardScaler(), [0, 1, 2, 3]), (preprocessing.MinMaxScaler(), [4, 5, 6])).fit_transform(x)

def cube(v):
    return v * v * v

@case("20000 rows, 20 columns, ridge on cube roots", features=['compose.TransformedTargetRegressor'], tolerance=1e-9)
def TransformedTargetRegressor():
    x, y = regression(20_000, 20)
    return lambda: compose.TransformedTargetRegressor(linear_model.Ridge(), func=np.cbrt, inverse_func=cube).fit(x, y).predict(x)
