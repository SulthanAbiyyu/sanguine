import numpy as np
from sklearn import linear_model

from cases import case


def regression(rows, cols):
    x = np.random.RandomState(0).randn(rows, cols)
    return x, x @ (np.arange(cols) % 5.0) + x[:, 0] * x[:, 1]


def classification(rows, cols, classes):
    x, y = regression(rows, cols)
    return x, np.clip(np.floor(y / 4.0 + classes / 2), 0, classes - 1)

@case("20000 rows, 50 columns", features=['linear_model.LinearRegression'], tolerance=1e-9)
def LinearRegression():
    x, y = regression(20_000, 50)
    return lambda: linear_model.LinearRegression().fit(x, y).predict(x)

@case("20000 rows, 50 columns", features=['linear_model.ridge_regression'], tolerance=1e-9)
def ridge_regression():
    x, y = regression(20_000, 50)
    return lambda: linear_model.ridge_regression(x, y, 1.0)

@case("20000 rows, 50 columns", features=['linear_model.Ridge'], tolerance=1e-9)
def Ridge():
    x, y = regression(20_000, 50)
    return lambda: linear_model.Ridge().fit(x, y).predict(x)

@case("20000 rows, 50 columns, 4 classes", features=['linear_model.RidgeClassifier'], tolerance=1e-12)
def RidgeClassifier():
    x, y = classification(20_000, 50, 4)
    return lambda: linear_model.RidgeClassifier().fit(x, y).predict(x)

@case("20000 rows, 100 columns, tolerance 1e-10", features=['linear_model.ElasticNet'], tolerance=1e-6)
def ElasticNet():
    x, y = regression(20_000, 100)
    return lambda: linear_model.ElasticNet(alpha=0.1, tol=1e-10).fit(x, y).coef_

@case("20000 rows, 100 columns, tolerance 1e-10", features=['linear_model.Lasso'], tolerance=1e-6)
def Lasso():
    x, y = regression(20_000, 100)
    return lambda: linear_model.Lasso(alpha=0.1, tol=1e-10).fit(x, y).coef_

@case("20000 rows, 100 columns, 100 penalties, tolerance 1e-8", features=['linear_model.enet_path'], tolerance=1e-5)
def enet_path():
    x, y = regression(20_000, 100)
    return lambda: linear_model.enet_path(x, y, tol=1e-8)[1].T

@case("20000 rows, 100 columns, 100 penalties, tolerance 1e-8", features=['linear_model.lasso_path'], tolerance=1e-5)
def lasso_path():
    x, y = regression(20_000, 100)
    return lambda: linear_model.lasso_path(x, y, tol=1e-8)[1].T

def targets(rows, cols, count):
    x, y = regression(rows, cols)
    return x, y[:, None] * np.arange(count) + x[:, :count]

@case("20000 rows, 50 columns, 4 targets, tolerance 1e-10", features=['linear_model.MultiTaskElasticNet'], tolerance=1e-6)
def MultiTaskElasticNet():
    x, y = targets(20_000, 50, 4)
    return lambda: linear_model.MultiTaskElasticNet(alpha=0.1, tol=1e-10).fit(x, y).coef_

@case("20000 rows, 50 columns, 4 targets, tolerance 1e-10", features=['linear_model.MultiTaskLasso'], tolerance=1e-6)
def MultiTaskLasso():
    x, y = targets(20_000, 50, 4)
    return lambda: linear_model.MultiTaskLasso(alpha=0.1, tol=1e-10).fit(x, y).coef_

@case("5000 rows, 50 columns, 5 splits, 100 penalties, tolerance 1e-8", features=['linear_model.ElasticNetCV'], tolerance=1e-5)
def ElasticNetCV():
    x, y = regression(5_000, 50)
    return lambda: linear_model.ElasticNetCV(tol=1e-8).fit(x, y).coef_

@case("5000 rows, 50 columns, 5 splits, 100 penalties, tolerance 1e-8", features=['linear_model.LassoCV'], tolerance=1e-5)
def LassoCV():
    x, y = regression(5_000, 50)
    return lambda: linear_model.LassoCV(tol=1e-8).fit(x, y).coef_

@case("5000 rows, 20 columns, 3 targets, 5 splits, 100 penalties, tolerance 1e-8", features=['linear_model.MultiTaskElasticNetCV'], tolerance=1e-5)
def MultiTaskElasticNetCV():
    x, y = targets(5_000, 20, 3)
    return lambda: linear_model.MultiTaskElasticNetCV(tol=1e-8).fit(x, y).coef_

@case("5000 rows, 20 columns, 3 targets, 5 splits, 100 penalties, tolerance 1e-8", features=['linear_model.MultiTaskLassoCV'], tolerance=1e-5)
def MultiTaskLassoCV():
    x, y = targets(5_000, 20, 3)
    return lambda: linear_model.MultiTaskLassoCV(tol=1e-8).fit(x, y).coef_

@case("20000 rows, 100 columns", features=['linear_model.lars_path'], tolerance=1e-6)
def lars_path():
    x, y = regression(20_000, 100)
    return lambda: linear_model.lars_path(x, y)[2].T

@case("100 columns", features=['linear_model.lars_path_gram'], tolerance=1e-6)
def lars_path_gram():
    x, y = regression(1_000, 100)
    gram, products = x.T @ x, x.T @ y
    return lambda: linear_model.lars_path_gram(products, gram, n_samples=1_000)[2].T

@case("20000 rows, 100 columns", features=['linear_model.Lars'], tolerance=1e-6)
def Lars():
    x, y = regression(20_000, 100)
    return lambda: linear_model.Lars().fit(x, y).coef_

@case("20000 rows, 100 columns", features=['linear_model.LassoLars'], tolerance=1e-6)
def LassoLars():
    x, y = regression(20_000, 100)
    return lambda: linear_model.LassoLars(alpha=0.1).fit(x, y).coef_

@case("5000 rows, 50 columns, 5 splits", features=['linear_model.LarsCV'], tolerance=1e-6)
def LarsCV():
    x, y = regression(5_000, 50)
    return lambda: linear_model.LarsCV().fit(x, y).coef_

@case("5000 rows, 50 columns, 5 splits", features=['linear_model.LassoLarsCV'], tolerance=1e-6)
def LassoLarsCV():
    x, y = regression(5_000, 50)
    return lambda: linear_model.LassoLarsCV().fit(x, y).coef_

@case("20000 rows, 100 columns", features=['linear_model.LassoLarsIC'], tolerance=1e-6)
def LassoLarsIC():
    x, y = regression(20_000, 100)
    return lambda: linear_model.LassoLarsIC().fit(x, y).coef_

@case("20000 rows, 100 columns", features=['linear_model.orthogonal_mp'], tolerance=1e-12)
def orthogonal_mp():
    x, y = regression(20_000, 100)
    return lambda: linear_model.orthogonal_mp(x, y, n_nonzero_coefs=20)

@case("100 columns, 20 used", features=['linear_model.orthogonal_mp_gram'], tolerance=1e-12)
def orthogonal_mp_gram():
    x, y = regression(1_000, 100)
    gram, products = x.T @ x, x.T @ y
    return lambda: linear_model.orthogonal_mp_gram(gram, products, n_nonzero_coefs=20)

@case("20000 rows, 100 columns", features=['linear_model.OrthogonalMatchingPursuit'], tolerance=1e-12)
def OrthogonalMatchingPursuit():
    x, y = regression(20_000, 100)
    return lambda: linear_model.OrthogonalMatchingPursuit(n_nonzero_coefs=20).fit(x, y).coef_

@case("5000 rows, 50 columns, 5 splits, at most 20 used", features=['linear_model.OrthogonalMatchingPursuitCV'], tolerance=1e-12)
def OrthogonalMatchingPursuitCV():
    x, y = regression(5_000, 50)
    return lambda: linear_model.OrthogonalMatchingPursuitCV(max_iter=20).fit(x, y).coef_

def counts(rows, cols):
    x, y = regression(rows, cols)
    return x, np.exp(y / (2 * cols))

@case("20000 rows, 20 columns, tolerance 1e-8", features=['linear_model.PoissonRegressor'], tolerance=1e-5)
def PoissonRegressor():
    x, y = counts(20_000, 20)
    return lambda: linear_model.PoissonRegressor(alpha=0.1, tol=1e-8).fit(x, y).coef_

@case("20000 rows, 20 columns, tolerance 1e-8", features=['linear_model.GammaRegressor'], tolerance=1e-5)
def GammaRegressor():
    x, y = counts(20_000, 20)
    return lambda: linear_model.GammaRegressor(alpha=0.1, tol=1e-8).fit(x, y).coef_

@case("20000 rows, 20 columns, tolerance 1e-8", features=['linear_model.TweedieRegressor'], tolerance=1e-5)
def TweedieRegressor():
    x, y = counts(20_000, 20)
    return lambda: linear_model.TweedieRegressor(power=1.5, alpha=0.1, tol=1e-8).fit(x, y).coef_

@case("20000 rows, 20 columns, 2 classes, tolerance 1e-8", features=['linear_model.LogisticRegression'], tolerance=1e-5)
def LogisticRegression():
    x, y = classification(20_000, 20, 2)
    return lambda: linear_model.LogisticRegression(tol=1e-8).fit(x, y).coef_

@case("20000 rows, 20 columns, 5 classes, tolerance 1e-6", features=['linear_model.LogisticRegression'], tolerance=1e-3)
def logistic_many():
    x, y = classification(20_000, 20, 5)
    return lambda: linear_model.LogisticRegression(tol=1e-6, max_iter=1000).fit(x, y).coef_

@case("5000 rows, 20 columns, 2 classes, 5 splits, 10 penalties, tolerance 1e-6", features=['linear_model.LogisticRegressionCV'], tolerance=1e-3)
def LogisticRegressionCV():
    x, y = classification(5_000, 20, 2)
    return lambda: linear_model.LogisticRegressionCV(tol=1e-6, scoring="accuracy").fit(x, y).coef_

@case("20000 rows, 20 columns", features=['linear_model.HuberRegressor'], tolerance=1e-3)
def HuberRegressor():
    x, y = regression(20_000, 20)
    return lambda: linear_model.HuberRegressor(max_iter=1000).fit(x, y).coef_

@case("2000 rows, 10 columns", features=['linear_model.QuantileRegressor'], tolerance=1e-6)
def QuantileRegressor():
    x, y = regression(2_000, 10)
    return lambda: linear_model.QuantileRegressor(quantile=0.3, alpha=0.01).fit(x, y).coef_

@case("20000 rows, 5 columns", features=['linear_model.RANSACRegressor'], tolerance=1e-9)
def RANSACRegressor():
    x, y = regression(20_000, 5)
    return lambda: linear_model.RANSACRegressor(random_state=0).fit(x, y).estimator_.coef_

@case("1000 rows, 5 columns, 10000 groups", features=['linear_model.TheilSenRegressor'], tolerance=1e-9)
def TheilSenRegressor():
    x, y = regression(1_000, 5)
    return lambda: linear_model.TheilSenRegressor(random_state=0).fit(x, y).coef_

@case("20000 rows, 50 columns", features=['linear_model.BayesianRidge'], tolerance=1e-9)
def BayesianRidge():
    x, y = regression(20_000, 50)
    return lambda: linear_model.BayesianRidge().fit(x, y).coef_

@case("20000 rows, 50 columns", features=['linear_model.ARDRegression'], tolerance=1e-8)
def ARDRegression():
    x, y = regression(20_000, 50)
    return lambda: linear_model.ARDRegression().fit(x, y).coef_

@case("20000 rows, 50 columns, 5 penalties", features=['linear_model.RidgeCV'], tolerance=1e-9)
def RidgeCV():
    x, y = regression(20_000, 50)
    return lambda: linear_model.RidgeCV(alphas=[0.01, 0.1, 1, 10, 100]).fit(x, y).coef_

@case("20000 rows, 50 columns, 4 classes, 5 penalties", features=['linear_model.RidgeClassifierCV'], tolerance=1e-9)
def RidgeClassifierCV():
    x, y = classification(20_000, 50, 4)
    return lambda: linear_model.RidgeClassifierCV(alphas=[0.01, 0.1, 1, 10, 100]).fit(x, y).coef_

@case("20000 rows, 20 columns", features=['linear_model.SGDRegressor'], tolerance=1e-9)
def SGDRegressor():
    x, y = regression(20_000, 20)
    return lambda: linear_model.SGDRegressor(random_state=0).fit(x, y).coef_

@case("20000 rows, 20 columns, 2 classes", features=['linear_model.SGDClassifier'], tolerance=1e-9)
def SGDClassifier():
    x, y = classification(20_000, 20, 2)
    return lambda: linear_model.SGDClassifier(random_state=0).fit(x, y).coef_

@case("20000 rows, 20 columns, 6 classes, logistic loss", features=['linear_model.SGDClassifier'], tolerance=1e-9)
def sgd_many():
    x, y = classification(20_000, 20, 6)
    return lambda: linear_model.SGDClassifier(loss='log_loss', alpha=1e-3, random_state=0).fit(x, y).coef_

@case("20000 rows, 20 columns, 2 classes", features=['linear_model.Perceptron'], tolerance=1e-9)
def Perceptron():
    x, y = classification(20_000, 20, 2)
    return lambda: linear_model.Perceptron().fit(x, y).coef_

@case("20000 rows, 20 columns, 2 classes", features=['linear_model.SGDOneClassSVM'], tolerance=1e-9)
def SGDOneClassSVM():
    x, _ = regression(20_000, 20)
    return lambda: linear_model.SGDOneClassSVM(random_state=0).fit(x).coef_

from sklearn import callback

class Steps(callback.FitCallback):
    def setup(self, estimator, context):
        self.steps = 0

    def teardown(self, estimator, context):
        pass

    def on_fit_task_begin(self, estimator, context):
        pass

    def on_fit_task_end(self, estimator, context, *, fitted_estimator=None):
        self.steps += 1

@case("20000 rows, 20 columns, 2 classes, tolerance 1e-8, a call after every step", features=['callback.CallbackSupportMixin'], tolerance=1e-5)
def fit_with():
    x, y = classification(20_000, 20, 2)
    return lambda: linear_model.LogisticRegression(tol=1e-8).set_callbacks(Steps()).fit(x, y).coef_
