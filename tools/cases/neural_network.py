import warnings

import numpy as np
from sklearn import neural_network

from cases import case

warnings.filterwarnings("ignore", message="Stochastic Optimizer")

@case("4000 rows, 20 columns, three classes, 20 rounds", features=['neural_network.MLPClassifier'], tolerance=1e-7)
def MLPClassifier():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 20)); e = r.standard_normal(4000)
    y = np.where(x[:, 0] * x[:, 1] + x[:, 2] + 0.5 * e > 0.7, 2.0, np.where(x[:, 3] + 0.5 * e > 0, 1.0, 0.0))
    return lambda: neural_network.MLPClassifier(max_iter=20, random_state=0).fit(x, y).predict_proba(x)

@case("4000 rows, 20 columns, 20 rounds", features=['neural_network.MLPRegressor'], tolerance=1e-7)
def MLPRegressor():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 20)); e = r.standard_normal(4000)
    y = np.floor((x[:, 0] * x[:, 1] + x[:, 2] + 0.2 * e) * 1024) / 1024
    return lambda: neural_network.MLPRegressor(max_iter=20, random_state=0).fit(x, y).predict(x)

@case("2000 rows, 64 columns, 5 rounds", features=['neural_network.BernoulliRBM'], tolerance=1e-9)
def BernoulliRBM():
    r = np.random.RandomState(0); x = (r.uniform(size=(2000, 64)) < 0.3) * 1.0
    return lambda: neural_network.BernoulliRBM(64, n_iter=5, random_state=0).fit(x).components_

@case("4000 rows, 20 columns, 5 labels, 20 rounds", features=['neural_network.MLPClassifier'], tolerance=1e-7)
def targets_MLPClassifier():
    x = np.random.RandomState(0).standard_normal((4000, 20))
    y = x[:, :5] * x[:, 1:6] + x[:, 2:7]
    y = (y > 0.3).astype(float)
    return lambda: neural_network.MLPClassifier(max_iter=20, random_state=0).fit(x, y).predict_proba(x)

@case("4000 rows, 20 columns, 5 targets, 20 rounds", features=['neural_network.MLPRegressor'], tolerance=1e-7)
def targets_MLPRegressor():
    x = np.random.RandomState(0).standard_normal((4000, 20))
    y = x[:, :5] * x[:, 1:6] + x[:, 2:7]
    y = np.floor(y * 1024) / 1024
    return lambda: neural_network.MLPRegressor(max_iter=20, random_state=0).fit(x, y).predict(x)
