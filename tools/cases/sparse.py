"""Models that take tables without their zeros."""
import numpy as np
from scipy.sparse import csr_matrix
from sklearn import linear_model, naive_bayes
from sklearn import feature_selection
from sklearn import preprocessing
from sklearn import metrics
from sklearn import neighbors
from sklearn import cluster
from sklearn import decomposition
from sklearn import manifold
from sklearn import kernel_approximation
from sklearn import random_projection
from sklearn import kernel_ridge
from sklearn import impute
from sklearn import semi_supervised
from sklearn import calibration
from sklearn import neural_network
from sklearn import svm
from sklearn import tree
from sklearn import ensemble
from sklearn import model_selection
from sklearn.experimental import enable_halving_search_cv  # noqa: F401
from sklearn import multiclass
from sklearn import multioutput
from sklearn import compose
from sklearn import pipeline
from sklearn import dummy
from sklearn import utils

from cases import case


def thin(rows, cols, few, classes):
    r = np.random.RandomState(0)
    where, size, step = r.uniform(size=rows * few), r.uniform(size=rows * few), cols // few
    k = np.arange(rows * few)
    places = k % few * step + (where * step).astype(np.int64)
    values = np.ceil(size * (2 + (k // few % classes + places) % 5))
    x = csr_matrix((values, places.astype(np.int32), np.arange(rows + 1, dtype=np.int32) * few), shape=(rows, cols))
    return x, (np.arange(rows) % classes).astype(float)


def thin_line(rows, cols, few):
    x, _ = thin(rows, cols, few, 5)
    return x, x @ (np.arange(cols) % 7 - 3.0) + np.arange(rows) % 11


def four_targets(x, marks):
    rows = x.shape[0]
    v = x.data.reshape(rows, -1)[:, :4] + np.arange(rows)[:, None] * (np.arange(4) + 3) % 7
    return (v > 5).astype(float) if marks else v


def thin_real(rows, cols, few, classes):
    x, y = thin(rows, cols, few, classes)
    x.data = x.data * (1 + np.arange(x.nnz) * 0.6180339887498949 % 1.0)
    return x, y


def thin_lumps(rows, cols, few, classes):
    x, y = thin_real(rows, cols // classes, few, classes)
    row = np.arange(x.nnz) // few
    data = np.where(row % 10 == 9, 3.0, 1.0) * x.data
    return csr_matrix((data, x.indices + row % classes * (cols // classes), x.indptr), shape=(rows, cols)), y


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


@case("10000 rows, 2000 columns, 40 values a row", features=['linear_model.ElasticNet'], tolerance=1e-5)
def sparse_ElasticNet():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: linear_model.ElasticNet(alpha=0.05, tol=1e-8).fit(x, y).predict(x)


@case("10000 rows, 2000 columns, 40 values a row", features=['linear_model.Lasso'], tolerance=1e-05)
def sparse_Lasso():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: linear_model.Lasso(alpha=0.05, tol=1e-8).fit(x, y).predict(x)


@case("3000 rows, 1000 columns, 30 values a row", features=['linear_model.MultiTaskElasticNet'], tolerance=1e-05)
def sparse_MultiTaskElasticNet():
    x, y = thin_line(3_000, 1_000, 30)
    both = np.column_stack([y, np.arange(len(y)) % 5 - y])
    return lambda: linear_model.MultiTaskElasticNet(alpha=0.05, tol=1e-8).fit(x, both).predict(x)


@case("3000 rows, 1000 columns, 30 values a row", features=['linear_model.MultiTaskLasso'], tolerance=1e-05)
def sparse_MultiTaskLasso():
    x, y = thin_line(3_000, 1_000, 30)
    both = np.column_stack([y, np.arange(len(y)) % 5 - y])
    return lambda: linear_model.MultiTaskLasso(alpha=0.05, tol=1e-8).fit(x, both).predict(x)


@case("3000 rows, 1000 columns, 30 values a row, 5 splits, 20 penalties", features=['linear_model.ElasticNetCV'], tolerance=0.0001)
def sparse_ElasticNetCV():
    x, y = thin_line(3_000, 1_000, 30)
    return lambda: linear_model.ElasticNetCV(alphas=20, eps=0.01, tol=1e-7).fit(x, y).predict(x)


@case("3000 rows, 1000 columns, 30 values a row, 5 splits, 20 penalties", features=['linear_model.LassoCV'], tolerance=0.0001)
def sparse_LassoCV():
    x, y = thin_line(3_000, 1_000, 30)
    return lambda: linear_model.LassoCV(alphas=20, eps=0.01, tol=1e-7).fit(x, y).predict(x)


@case("3000 rows, 1000 columns, 30 values a row, 2 targets, 5 splits, 20 penalties", features=['linear_model.MultiTaskElasticNetCV'], tolerance=0.0001)
def sparse_MultiTaskElasticNetCV():
    x, y = thin_line(3_000, 1_000, 30)
    both = np.column_stack([y, np.arange(len(y)) % 5 - y])
    return lambda: linear_model.MultiTaskElasticNetCV(alphas=20, eps=0.01, tol=1e-7).fit(x, both).predict(x)


@case("3000 rows, 1000 columns, 30 values a row, 2 targets, 5 splits, 20 penalties", features=['linear_model.MultiTaskLassoCV'], tolerance=0.0001)
def sparse_MultiTaskLassoCV():
    x, y = thin_line(3_000, 1_000, 30)
    both = np.column_stack([y, np.arange(len(y)) % 5 - y])
    return lambda: linear_model.MultiTaskLassoCV(alphas=20, eps=0.01, tol=1e-7).fit(x, both).predict(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['linear_model.PoissonRegressor'], tolerance=1e-05)
def sparse_PoissonRegressor():
    x, y = thin(20_000, 5_000, 50, 5)
    y = y + 1
    return lambda: linear_model.PoissonRegressor(alpha=0.1, tol=1e-7).fit(x, y).predict(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['linear_model.GammaRegressor'], tolerance=1e-05)
def sparse_GammaRegressor():
    x, y = thin(20_000, 5_000, 50, 5)
    y = y + 1
    return lambda: linear_model.GammaRegressor(alpha=0.1, tol=1e-7).fit(x, y).predict(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['linear_model.TweedieRegressor'], tolerance=1e-05)
def sparse_TweedieRegressor():
    x, y = thin(20_000, 5_000, 50, 5)
    y = y + 1
    return lambda: linear_model.TweedieRegressor(alpha=0.1, tol=1e-7, power=1.5).fit(x, y).predict(x)


@case("20000 rows, 5000 columns, 50 values a row, 5 classes", features=['linear_model.LogisticRegression'], tolerance=0.0001)
def sparse_LogisticRegression():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: linear_model.LogisticRegression(tol=1e-8, max_iter=1000).fit(x, y).predict_proba(x)


@case("5000 rows, 1000 columns, 30 values a row, 2 classes, 5 splits, 2 penalties", features=['linear_model.LogisticRegressionCV'], tolerance=0.0001)
def sparse_LogisticRegressionCV():
    x, y = thin(5_000, 1_000, 30, 2)
    return lambda: linear_model.LogisticRegressionCV(Cs=[1, 10], tol=1e-7, max_iter=1000, l1_ratios=(0,), use_legacy_attributes=False).fit(x, y).predict_proba(x)


@case("10000 rows, 2000 columns, 40 values a row", features=['linear_model.LinearRegression'], tolerance=1e-05)
def sparse_LinearRegression():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: linear_model.LinearRegression(tol=1e-10).fit(x, y).predict(x)


@case("10000 rows, 2000 columns, 40 values a row", features=['linear_model.Ridge'], tolerance=1e-05)
def sparse_Ridge():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: linear_model.Ridge(tol=1e-10).fit(x, y).predict(x)


@case("10000 rows, 2000 columns, 40 values a row, 5 classes", features=['linear_model.RidgeClassifier'], tolerance=1e-05)
def sparse_RidgeClassifier():
    x, y = thin(10_000, 2_000, 40, 5)
    return lambda: linear_model.RidgeClassifier(tol=1e-8).fit(x, y).decision_function(x)


@case("10000 rows, 300 columns, 20 values a row, 3 penalties", features=['linear_model.RidgeCV'], tolerance=1e-06)
def sparse_RidgeCV():
    x, y = thin_line(10_000, 300, 20)
    return lambda: linear_model.RidgeCV().fit(x, y).predict(x)


@case("10000 rows, 300 columns, 20 values a row, 3 penalties, 5 classes", features=['linear_model.RidgeClassifierCV'], tolerance=1e-06)
def sparse_RidgeClassifierCV():
    x, y = thin(10_000, 300, 20, 5)
    return lambda: linear_model.RidgeClassifierCV().fit(x, y).decision_function(x)


@case("10000 rows, 2000 columns, 40 values a row, 20 rounds", features=['linear_model.SGDRegressor'], tolerance=1e-06)
def sparse_SGDRegressor():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: linear_model.SGDRegressor(alpha=0.01, eta0=0.001, max_iter=20, tol=None, random_state=0).fit(x, y).predict(x)


@case("20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds", features=['linear_model.SGDClassifier'], tolerance=1e-06)
def sparse_SGDClassifier():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: linear_model.SGDClassifier(max_iter=20, tol=None, random_state=0).fit(x, y).decision_function(x)


@case("20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds", features=['linear_model.Perceptron'], tolerance=1e-06)
def sparse_Perceptron():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: linear_model.Perceptron(max_iter=20, tol=None, random_state=0).fit(x, y).decision_function(x)


@case("20000 rows, 5000 columns, 50 values a row, 20 rounds", features=['linear_model.SGDOneClassSVM'], tolerance=1e-06)
def sparse_SGDOneClassSVM():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: linear_model.SGDOneClassSVM(max_iter=20, tol=None, random_state=0).fit(x).decision_function(x)


@case("5000 rows, 200 columns, 20 values a row", features=['linear_model.HuberRegressor'], tolerance=0.001)
def sparse_HuberRegressor():
    x, y = thin_line(5_000, 200, 20)
    return lambda: linear_model.HuberRegressor(tol=1e-7, max_iter=10000).fit(x, y).predict(x)


@case("500 rows, 50 columns, 10 values a row", features=['linear_model.QuantileRegressor'], tolerance=1e-05)
def sparse_QuantileRegressor():
    x, y = thin_line(500, 50, 10)
    return lambda: linear_model.QuantileRegressor(alpha=0.01).fit(x, y).predict(x)


@case("5000 rows, 200 columns, 20 values a row, 10 trials", features=['linear_model.RANSACRegressor'], tolerance=0.001)
def sparse_RANSACRegressor():
    x, y = thin_line(5_000, 200, 20)
    return lambda: linear_model.RANSACRegressor(linear_model.LinearRegression(tol=1e-6), min_samples=250, residual_threshold=20.0, max_trials=10, stop_probability=1.0, random_state=0).fit(x, y).predict(x)


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.SelectorMixin'], tolerance=1e-06)
def sparse_SelectorMixin():
    x, y = thin(50_000, 5_000, 50, 5)

    class Own(feature_selection.SelectorMixin):
        n_features_in_ = 5_000

        def _get_support_mask(self):
            return np.arange(5_000) % 3 != 0

        def __sklearn_is_fitted__(self):
            return True

        def __sklearn_tags__(self):
            from sklearn.utils import InputTags, Tags, TargetTags
            return Tags(estimator_type=None, target_tags=TargetTags(required=False), input_tags=InputTags(sparse=True))

    return lambda: Own().transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.VarianceThreshold'], tolerance=1e-09)
def sparse_VarianceThreshold():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: (lambda m: np.concatenate([m.variances_, m.transform(x).data]))(feature_selection.VarianceThreshold(0.02).fit(x))


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.chi2'], tolerance=1e-08)
def sparse_chi2():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: np.concatenate(feature_selection.chi2(x, y))


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.f_classif'], tolerance=1e-08)
def sparse_f_classif():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: np.concatenate(feature_selection.f_classif(x, y))


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.r_regression'], tolerance=1e-08)
def sparse_r_regression():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.r_regression(x, y)


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.f_regression'], tolerance=1e-07)
def sparse_f_regression():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: np.concatenate(feature_selection.f_regression(x, y))


@case("10000 rows, 500 columns, 20 values a row", features=['feature_selection.mutual_info_classif'], tolerance=1e-08)
def sparse_mutual_info_classif():
    x, y = thin(10_000, 500, 20, 5)
    return lambda: feature_selection.mutual_info_classif(x, y, random_state=0)


@case("2000 rows, 100 columns, 10 values a row", features=['feature_selection.mutual_info_regression'], tolerance=5e-05)
def sparse_mutual_info_regression():
    x, y = thin_line(2_000, 100, 10)
    return lambda: feature_selection.mutual_info_regression(x, y + np.arange(2000) * 389 % 2000 / 2000, random_state=0)


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.GenericUnivariateSelect'], tolerance=1e-09)
def sparse_GenericUnivariateSelect():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.GenericUnivariateSelect(feature_selection.chi2, mode='k_best', param=500).fit(x, y).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.SelectPercentile'], tolerance=1e-09)
def sparse_SelectPercentile():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.SelectPercentile(feature_selection.chi2, percentile=20).fit(x, y).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.SelectKBest'], tolerance=1e-09)
def sparse_SelectKBest():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.SelectKBest(feature_selection.chi2, k=500).fit(x, y).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.SelectFpr'], tolerance=1e-09)
def sparse_SelectFpr():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.SelectFpr(feature_selection.f_classif, alpha=0.3).fit(x, y).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.SelectFdr'], tolerance=1e-09)
def sparse_SelectFdr():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.SelectFdr(feature_selection.f_classif, alpha=0.9).fit(x, y).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['feature_selection.SelectFwe'], tolerance=1e-09)
def sparse_SelectFwe():
    x, y = thin(50_000, 5_000, 50, 5)
    return lambda: feature_selection.SelectFwe(feature_selection.f_classif, alpha=0.9).fit(x, y).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.Binarizer'], tolerance=1e-12)
def sparse_Binarizer():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.Binarizer(threshold=1.5).fit(x).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.Normalizer'], tolerance=1e-12)
def sparse_Normalizer():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.Normalizer().fit(x).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.MaxAbsScaler'], tolerance=1e-12)
def sparse_MaxAbsScaler():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.MaxAbsScaler().fit(x).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.StandardScaler'], tolerance=1e-09)
def sparse_StandardScaler():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.StandardScaler(with_mean=False).fit(x).transform(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.RobustScaler'], tolerance=1e-09)
def sparse_RobustScaler():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.RobustScaler(with_centering=False, quantile_range=(2.0, 98.0)).fit(x).transform(x).data


@case("10000 rows, 500 columns, 50 values a row, 100 quantiles", features=['preprocessing.QuantileTransformer'], tolerance=1e-09)
def sparse_QuantileTransformer():
    x, _ = thin(10_000, 500, 50, 5)
    return lambda: preprocessing.QuantileTransformer(n_quantiles=100).fit(x).transform(x).data


@case("20000 rows, 1000 columns, 20 values a row", features=['preprocessing.PolynomialFeatures'], tolerance=1e-12)
def sparse_PolynomialFeatures():
    x, _ = thin(20_000, 1_000, 20, 5)
    return lambda: preprocessing.PolynomialFeatures().fit(x).transform(x).data


@case("1000 by 1000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise_distances'], tolerance=1e-09)
def sparse_pairwise_distances():
    x, y = thin(2000, 5_000, 50, 5)[0][:1000], thin(2000, 5_000, 50, 5)[0][1000:]
    return lambda: metrics.pairwise_distances(x, y, metric="manhattan")


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.euclidean_distances'], tolerance=1e-09)
def sparse_euclidean_distances():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.euclidean_distances(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.manhattan_distances'], tolerance=1e-09)
def sparse_manhattan_distances():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.manhattan_distances(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.cosine_distances'], tolerance=1e-09)
def sparse_cosine_distances():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.cosine_distances(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise_distances_chunked'], tolerance=1e-09)
def sparse_pairwise_distances_chunked():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: np.concatenate([part.sum(axis=1) for part in metrics.pairwise_distances_chunked(x, y)])


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise_distances_argmin_min'], tolerance=1e-09)
def sparse_pairwise_distances_argmin_min():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise_distances_argmin_min(x, y)[1]


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise_distances_argmin'], tolerance=1e-09)
def sparse_pairwise_distances_argmin():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise_distances_argmin(x, y).astype(float)


@case("100000 by 100000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.paired_distances'], tolerance=1e-09)
def sparse_paired_distances():
    x, y = thin(200000, 5_000, 50, 5)[0][:100000], thin(200000, 5_000, 50, 5)[0][100000:]
    # scikit-learn's own paired_distances refuses sparse tables, but the function behind it takes them.
    return lambda: metrics.pairwise.paired_manhattan_distances(x, y)


@case("100000 by 100000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.paired_euclidean_distances'], tolerance=1e-09)
def sparse_paired_euclidean_distances():
    x, y = thin(200000, 5_000, 50, 5)[0][:100000], thin(200000, 5_000, 50, 5)[0][100000:]
    return lambda: metrics.pairwise.paired_euclidean_distances(x, y)


@case("100000 by 100000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.paired_manhattan_distances'], tolerance=1e-09)
def sparse_paired_manhattan_distances():
    x, y = thin(200000, 5_000, 50, 5)[0][:100000], thin(200000, 5_000, 50, 5)[0][100000:]
    return lambda: metrics.pairwise.paired_manhattan_distances(x, y)


@case("100000 by 100000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.paired_cosine_distances'], tolerance=1e-09)
def sparse_paired_cosine_distances():
    x, y = thin(200000, 5_000, 50, 5)[0][:100000], thin(200000, 5_000, 50, 5)[0][100000:]
    return lambda: metrics.pairwise.paired_cosine_distances(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.pairwise_kernels'], tolerance=1e-09)
def sparse_pairwise_kernels():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.pairwise_kernels(x, y, metric="rbf", gamma=0.1)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.linear_kernel'], tolerance=1e-09)
def sparse_linear_kernel():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.linear_kernel(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.polynomial_kernel'], tolerance=1e-09)
def sparse_polynomial_kernel():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.polynomial_kernel(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.rbf_kernel'], tolerance=1e-09)
def sparse_rbf_kernel():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.rbf_kernel(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.laplacian_kernel'], tolerance=1e-09)
def sparse_laplacian_kernel():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.laplacian_kernel(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.sigmoid_kernel'], tolerance=1e-09)
def sparse_sigmoid_kernel():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.sigmoid_kernel(x, y)


@case("2000 by 2000 rows, 5000 columns, 50 values a row", features=['metrics.pairwise.cosine_similarity'], tolerance=1e-09)
def sparse_cosine_similarity():
    x, y = thin(4000, 5_000, 50, 5)[0][:2000], thin(4000, 5_000, 50, 5)[0][2000:]
    return lambda: metrics.pairwise.cosine_similarity(x, y)


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.NearestNeighbors'], tolerance=1e-08)
def sparse_NearestNeighbors():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.NearestNeighbors(n_neighbors=10).fit(x).kneighbors(x)[0]


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.KNeighborsClassifier'], tolerance=1e-08)
def sparse_KNeighborsClassifier():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.KNeighborsClassifier().fit(x, y).predict_proba(x)


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.KNeighborsRegressor'], tolerance=1e-08)
def sparse_KNeighborsRegressor():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.KNeighborsRegressor().fit(x, y).predict(x)


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.RadiusNeighborsClassifier'], tolerance=1e-08)
def sparse_RadiusNeighborsClassifier():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.RadiusNeighborsClassifier(21.8, outlier_label='most_frequent').fit(x, y).predict_proba(x)


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.RadiusNeighborsRegressor'], tolerance=1e-08)
def sparse_RadiusNeighborsRegressor():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.RadiusNeighborsRegressor(21.8).fit(x, y).predict(x)


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.LocalOutlierFactor'], tolerance=1e-08)
def sparse_LocalOutlierFactor():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.LocalOutlierFactor().fit(x).negative_outlier_factor_


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.kneighbors_graph'], tolerance=1e-08)
def sparse_kneighbors_graph():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.kneighbors_graph(x, 10, mode='distance').data


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.radius_neighbors_graph'], tolerance=1e-08)
def sparse_radius_neighbors_graph():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: (lambda g: [g.nnz, g.sum()])(neighbors.radius_neighbors_graph(x, 21.8, mode='distance'))


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.KNeighborsTransformer'], tolerance=1e-08)
def sparse_KNeighborsTransformer():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: neighbors.KNeighborsTransformer().fit_transform(x).data


@case("6000 rows, 2000 columns, 20 values a row", features=['neighbors.RadiusNeighborsTransformer'], tolerance=1e-08)
def sparse_RadiusNeighborsTransformer():
    x, y = thin_real(6000, 2_000, 20, 5)
    return lambda: (lambda g: [g.nnz, g.sum()])(neighbors.RadiusNeighborsTransformer(radius=21.8).fit_transform(x))


@case("50000 rows, 2000 columns, 20 values a row", features=['neighbors.NearestCentroid'], tolerance=1e-08)
def sparse_NearestCentroid():
    x, y = thin_real(50000, 2_000, 20, 5)
    return lambda: neighbors.NearestCentroid().fit(x, y).predict_proba(x)


@case("50000 rows, 2000 columns, 50 values a row", features=['cluster.kmeans_plusplus'], tolerance=1e-08)
def sparse_kmeans_plusplus():
    x, _ = thin(50_000, 2_000, 50, 5)
    return lambda: cluster.kmeans_plusplus(x, 20, random_state=0)[1]


@case("50000 rows, 2000 columns, 50 values a row", features=['cluster.KMeans'], tolerance=1e-08)
def sparse_KMeans():
    x, _ = thin(50_000, 2_000, 50, 5)
    return lambda: (lambda m: [m.inertia_, m.n_iter_])(cluster.KMeans(8, max_iter=20, random_state=0).fit(x))


@case("10000 rows, 2000 columns, 50 values a row", features=['cluster.k_means'], tolerance=1e-08)
def sparse_k_means():
    x, _ = thin(10_000, 2_000, 50, 5)
    return lambda: (lambda m: [m[2], m[3]])(cluster.k_means(x, 8, random_state=0, return_n_iter=True))


@case("50000 rows, 2000 columns, 50 values a row", features=['cluster.MiniBatchKMeans'], tolerance=1e-08)
def sparse_MiniBatchKMeans():
    x, _ = thin(50_000, 2_000, 50, 5)
    return lambda: (lambda m: [m.inertia_, m.n_steps_])(cluster.MiniBatchKMeans(8, random_state=0).fit(x))


@case("50000 rows, 2000 columns, 50 values a row", features=['cluster.BisectingKMeans'], tolerance=1e-08)
def sparse_BisectingKMeans():
    x, _ = thin(50_000, 2_000, 50, 5)
    return lambda: [cluster.BisectingKMeans(8, max_iter=20, random_state=0).fit(x).inertia_]


@case("20000 rows, 5000 columns, 50 values a row", features=['decomposition.TruncatedSVD'], tolerance=1e-06)
def sparse_TruncatedSVD():
    x, _ = thin(20_000, 5_000, 50, 5)
    return lambda: (lambda m: [*m.singular_values_, *m.explained_variance_ratio_])(decomposition.TruncatedSVD(10, random_state=0).fit(x))


@case("20000 rows, 5000 columns, 50 values a row", features=['decomposition.NMF'], tolerance=1e-06)
def sparse_NMF():
    x, _ = thin(20_000, 5_000, 50, 5)
    return lambda: decomposition.NMF(10, max_iter=50, random_state=0).fit(x).components_


@case("20000 rows, 5000 columns, 50 values a row", features=['decomposition.MiniBatchNMF'], tolerance=1e-06)
def sparse_MiniBatchNMF():
    x, _ = thin(20_000, 5_000, 50, 5)
    return lambda: decomposition.MiniBatchNMF(10, max_iter=5, random_state=0).fit(x).components_


@case("20000 rows, 5000 columns, 50 values a row", features=['decomposition.PCA'], tolerance=1e-08)
def sparse_PCA():
    x, _ = thin(20_000, 5_000, 50, 5)
    return lambda: (lambda m: [*m.explained_variance_, *m.explained_variance_ratio_])(decomposition.PCA(10, svd_solver='arpack', random_state=0).fit(x))


@case("5000 rows, 500 columns, 25 values a row", features=['decomposition.IncrementalPCA'], tolerance=1e-08)
def sparse_IncrementalPCA():
    x, _ = thin(5_000, 500, 25, 5)
    return lambda: (lambda m: [*m.explained_variance_, *m.explained_variance_ratio_])(decomposition.IncrementalPCA(10, batch_size=1000).fit(x))


@case("2000 rows, 5000 columns, 50 values a row", features=['decomposition.KernelPCA'], tolerance=1e-08)
def sparse_KernelPCA():
    x, _ = thin(2_000, 5_000, 50, 5)
    return lambda: decomposition.KernelPCA(5, kernel='rbf', gamma=0.001, random_state=0).fit(x).eigenvalues_


@case("10000 rows in 5 groups, 1000 columns, 50 values a row", features=['cluster.DBSCAN'], tolerance=0)
def sparse_DBSCAN():
    x, _ = thin_lumps(10_000, 1_000, 50, 5)
    return lambda: cluster.DBSCAN(eps=31.25).fit(x).labels_


@case("10000 rows in 5 groups, 1000 columns, 50 values a row", features=['cluster.dbscan'], tolerance=0)
def sparse_dbscan():
    x, _ = thin_lumps(10_000, 1_000, 50, 5)
    return lambda: cluster.dbscan(x, eps=31.25)[1]


@case("1000 rows, 5000 columns, 50 values a row", features=['cluster.AffinityPropagation'], tolerance=0)
def sparse_AffinityPropagation():
    x, _ = thin_real(1_000, 5_000, 50, 5)
    return lambda: cluster.AffinityPropagation(max_iter=30, random_state=0).fit(x).labels_


@case("2000 rows, 5000 columns, 50 values a row", features=['manifold.SpectralEmbedding'], tolerance=1e-06)
def sparse_SpectralEmbedding():
    x, _ = thin_real(2_000, 5_000, 50, 5)
    return lambda: manifold.SpectralEmbedding(affinity='rbf', gamma=0.001, random_state=0).fit(x).embedding_


@case("2000 rows, 5000 columns, 50 values a row", features=['cluster.SpectralClustering'], tolerance=0)
def sparse_SpectralClustering():
    x, _ = thin_real(2_000, 5_000, 50, 5)
    return lambda: cluster.SpectralClustering(5, gamma=0.001, random_state=0).fit(x).labels_


@case("4000 rows in 5 groups, 1000 columns, 50 values a row", features=['cluster.HDBSCAN'], tolerance=1e-08)
def sparse_HDBSCAN():
    x, _ = thin_lumps(4_000, 1_000, 50, 5)
    return lambda: (lambda m: [*m.labels_, *m.probabilities_])(cluster.HDBSCAN(copy=True, min_cluster_size=5).fit(x))


@case("2000 rows, 1000 columns, 50 values a row", features=['cluster.Birch'], tolerance=0)
def sparse_Birch():
    x, _ = thin_real(2_000, 1_000, 50, 5)
    return lambda: cluster.Birch(threshold=15.0, n_clusters=5).fit(x).labels_


@case("5000 rows, 5000 columns, 50 values a row", features=['kernel_approximation.Nystroem'], tolerance=1e-08)
def sparse_Nystroem():
    x, y = thin(5_000, 5_000, 50, 5)
    return lambda: kernel_approximation.Nystroem(gamma=0.001, random_state=0).fit_transform(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['kernel_approximation.RBFSampler'], tolerance=1e-10)
def sparse_RBFSampler():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: kernel_approximation.RBFSampler(gamma='scale', random_state=0).fit_transform(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['kernel_approximation.AdditiveChi2Sampler'], tolerance=1e-10)
def sparse_AdditiveChi2Sampler():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: kernel_approximation.AdditiveChi2Sampler().fit_transform(x).tocsr().sorted_indices().data


@case("20000 rows, 5000 columns, 50 values a row", features=['kernel_approximation.PolynomialCountSketch'], tolerance=1e-10)
def sparse_PolynomialCountSketch():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: kernel_approximation.PolynomialCountSketch(random_state=0).fit_transform(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['random_projection.GaussianRandomProjection'], tolerance=1e-10)
def sparse_GaussianRandomProjection():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: random_projection.GaussianRandomProjection(100, random_state=0).fit_transform(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['random_projection.SparseRandomProjection'], tolerance=1e-10)
def sparse_SparseRandomProjection():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: random_projection.SparseRandomProjection(500, dense_output=True, random_state=0).fit_transform(x)


@case("3000 rows, 5000 columns, 50 values a row", features=['kernel_ridge.KernelRidge'], tolerance=1e-08)
def sparse_KernelRidge():
    x, y = thin(3_000, 5_000, 50, 5)
    return lambda: kernel_ridge.KernelRidge(kernel='rbf', gamma=0.001).fit(x, y).predict(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['impute.MissingIndicator'], tolerance=0)
def sparse_MissingIndicator():
    x, y = thin(20_000, 5_000, 50, 5)
    x.data[3::10] = np.nan
    return lambda: impute.MissingIndicator().fit_transform(x).tocsr().sorted_indices().indices


@case("20000 rows, 5000 columns, 50 values a row", features=['impute.SimpleImputer'], tolerance=1e-10)
def sparse_SimpleImputer():
    x, y = thin(20_000, 5_000, 50, 5)
    x.data[3::10] = np.nan
    return lambda: impute.SimpleImputer(strategy='median').fit_transform(x).tocsr().sorted_indices().data


@case("1000 rows, 5000 columns, 50 values a row", features=['manifold.Isomap'], tolerance=1e-06)
def sparse_Isomap():
    x, y = thin_real(1_000, 5_000, 50, 5)
    return lambda: manifold.Isomap().fit(x).embedding_


@case("2000 rows, 5000 columns, 50 values a row", features=['manifold.trustworthiness'], tolerance=1e-10)
def sparse_trustworthiness():
    x, y = thin_real(2_000, 5_000, 50, 5)
    placed = np.random.RandomState(1).uniform(size=(2_000, 10))
    return lambda: [manifold.trustworthiness(x, placed)]


@case("2000 rows in 5 groups, 1000 columns, 50 values a row", features=['manifold.TSNE'], tolerance=0.05)
def sparse_TSNE():
    x, y = thin_lumps(2_000, 1_000, 50, 5)
    return lambda: [manifold.trustworthiness(x, manifold.TSNE(init='random', random_state=0).fit_transform(x))]


@case("2000 rows, 5000 columns, 50 values a row", features=['semi_supervised.LabelPropagation'], tolerance=1e-06)
def sparse_LabelPropagation():
    x, y = thin_real(2_000, 5_000, 50, 5)
    y = np.where(np.arange(len(y)) % 7 == 0, y, -1)
    return lambda: semi_supervised.LabelPropagation(gamma=0.001, max_iter=30).fit(x, y).predict_proba(x)


@case("2000 rows, 5000 columns, 50 values a row", features=['semi_supervised.LabelSpreading'], tolerance=1e-06)
def sparse_LabelSpreading():
    x, y = thin_real(2_000, 5_000, 50, 5)
    y = np.where(np.arange(len(y)) % 7 == 0, y, -1)
    return lambda: semi_supervised.LabelSpreading(gamma=0.001, max_iter=30).fit(x, y).predict_proba(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['semi_supervised.SelfTrainingClassifier'], tolerance=0)
def sparse_SelfTrainingClassifier():
    x, y = thin(20_000, 5_000, 50, 5)
    y = np.where(np.arange(len(y)) % 7 == 0, y, -1)
    return lambda: semi_supervised.SelfTrainingClassifier(naive_bayes.MultinomialNB()).fit(x, y).transduction_


@case("20000 rows, 5000 columns, 50 values a row", features=['calibration.CalibratedClassifierCV'], tolerance=1e-05)
def sparse_CalibratedClassifierCV():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: calibration.CalibratedClassifierCV(naive_bayes.MultinomialNB()).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 50 values a row", features=['neural_network.MLPClassifier'], tolerance=1e-06)
def sparse_MLPClassifier():
    x, y = thin(5_000, 2_000, 50, 5)
    return lambda: neural_network.MLPClassifier(hidden_layer_sizes=[50], max_iter=3, random_state=0).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 50 values a row", features=['neural_network.MLPRegressor'], tolerance=1e-06)
def sparse_MLPRegressor():
    x, y = thin(5_000, 2_000, 50, 5)
    return lambda: neural_network.MLPRegressor(hidden_layer_sizes=[50], max_iter=3, random_state=0).fit(x, y).predict(x)


@case("2000 rows, 2000 columns, 50 values a row, between 0 and 1", features=['neural_network.BernoulliRBM'], tolerance=1e-06)
def sparse_BernoulliRBM():
    x, y = thin(2_000, 2_000, 50, 5)
    x.data /= 6.0
    return lambda: neural_network.BernoulliRBM(50, n_iter=2, random_state=0).fit_transform(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['svm.LinearSVC'], tolerance=1e-06)
def sparse_LinearSVC():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: svm.LinearSVC(random_state=0).fit(x, y).coef_


@case("20000 rows, 5000 columns, 50 values a row", features=['svm.LinearSVR'], tolerance=1e-06)
def sparse_LinearSVR():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: svm.LinearSVR(C=0.1, max_iter=50, random_state=0).fit(x, y).coef_


@case("20000 rows, 5000 columns, 50 values a row", features=['svm.l1_min_c'], tolerance=1e-10)
def sparse_l1_min_c():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: [svm.l1_min_c(x, y)]


@case("1200 rows in 5 groups, 1000 columns, 50 values a row", features=['svm.SVC'], tolerance=0.01)
def sparse_SVC():
    x, y = thin_real(1_200, 1_000, 50, 5)
    return lambda: svm.SVC(C=0.5).fit(x, y).decision_function(x)


@case("1200 rows in 5 groups, 1000 columns, 50 values a row", features=['svm.NuSVC'], tolerance=0.01)
def sparse_NuSVC():
    x, y = thin_real(1_200, 1_000, 50, 5)
    return lambda: svm.NuSVC(nu=0.3).fit(x, y).decision_function(x)


@case("1000 rows, 5000 columns, 50 values a row", features=['svm.SVR'], tolerance=0.01)
def sparse_SVR():
    x, y = thin(1_000, 5_000, 50, 5)
    return lambda: svm.SVR().fit(x, y).predict(x)


@case("1000 rows, 5000 columns, 50 values a row", features=['svm.NuSVR'], tolerance=0.01)
def sparse_NuSVR():
    x, y = thin(1_000, 5_000, 50, 5)
    return lambda: svm.NuSVR().fit(x, y).predict(x)


@case("1000 rows, 5000 columns, 50 values a row", features=['svm.OneClassSVM'], tolerance=0.01)
def sparse_OneClassSVM():
    x, y = thin(1_000, 5_000, 50, 5)
    return lambda: svm.OneClassSVM(nu=0.2).fit(x).decision_function(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['tree.DecisionTreeRegressor'], tolerance=1e-08)
def sparse_DecisionTreeRegressor():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: tree.DecisionTreeRegressor(max_depth=12, random_state=0).fit(x, y).predict(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['tree.DecisionTreeClassifier'], tolerance=1e-08)
def sparse_DecisionTreeClassifier():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: tree.DecisionTreeClassifier(max_depth=12, random_state=0).fit(x, y).predict_proba(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['tree.ExtraTreeRegressor'], tolerance=1e-08)
def sparse_ExtraTreeRegressor():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: tree.ExtraTreeRegressor(max_depth=12, random_state=0).fit(x, y).predict(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['tree.ExtraTreeClassifier'], tolerance=1e-08)
def sparse_ExtraTreeClassifier():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: tree.ExtraTreeClassifier(max_depth=12, random_state=0).fit(x, y).predict_proba(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['ensemble.RandomForestClassifier'], tolerance=1e-08)
def sparse_RandomForestClassifier():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: ensemble.RandomForestClassifier(20, random_state=0).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.RandomForestRegressor'], tolerance=1e-08)
def sparse_RandomForestRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.RandomForestRegressor(10, random_state=0).fit(x, y).predict(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['ensemble.ExtraTreesClassifier'], tolerance=1e-08)
def sparse_ExtraTreesClassifier():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: ensemble.ExtraTreesClassifier(20, random_state=0).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.ExtraTreesRegressor'], tolerance=1e-08)
def sparse_ExtraTreesRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.ExtraTreesRegressor(10, random_state=0).fit(x, y).predict(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['ensemble.RandomTreesEmbedding'], tolerance=1e-08)
def sparse_RandomTreesEmbedding():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: ensemble.RandomTreesEmbedding(random_state=0).fit(x).transform(x).tocsr().sorted_indices().indices


@case("20000 rows, 2000 columns, 40 values a row", features=['ensemble.IsolationForest'], tolerance=1e-08)
def sparse_IsolationForest():
    x, y = thin(20_000, 2_000, 40, 5)
    return lambda: ensemble.IsolationForest(random_state=0).fit(x).score_samples(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.GradientBoostingRegressor'], tolerance=1e-08)
def sparse_GradientBoostingRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.GradientBoostingRegressor(n_estimators=20, random_state=0).fit(x, y).predict(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.GradientBoostingClassifier'], tolerance=1e-08)
def sparse_GradientBoostingClassifier():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.GradientBoostingClassifier(n_estimators=10, random_state=0).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.BaggingClassifier'], tolerance=1e-08)
def sparse_BaggingClassifier():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.BaggingClassifier(random_state=0).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.BaggingRegressor'], tolerance=1e-08)
def sparse_BaggingRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.BaggingRegressor(random_state=0).fit(x, y).predict(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.AdaBoostClassifier'], tolerance=1e-08)
def sparse_AdaBoostClassifier():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.AdaBoostClassifier(random_state=0).fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 40 values a row", features=['ensemble.AdaBoostRegressor'], tolerance=1e-08)
def sparse_AdaBoostRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.AdaBoostRegressor(n_estimators=20, random_state=0).fit(x, y).predict(x)


@case("10000 rows, 2000 columns, 40 values a row, Ridge", features=['model_selection.cross_val_score'], tolerance=1e-05)
def sparse_cross_val_score():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: model_selection.cross_val_score(linear_model.Ridge(tol=1e-10), x, y, cv=model_selection.KFold(5))


@case("10000 rows, 2000 columns, 40 values a row, Ridge", features=['model_selection.cross_validate'], tolerance=1e-05)
def sparse_cross_validate():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: model_selection.cross_validate(linear_model.Ridge(tol=1e-10), x, y, cv=model_selection.KFold(5), return_train_score=True)['train_score']


@case("10000 rows, 2000 columns, 40 values a row, Ridge", features=['model_selection.cross_val_predict'], tolerance=1e-05)
def sparse_cross_val_predict():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: model_selection.cross_val_predict(linear_model.Ridge(tol=1e-10), x, y, cv=model_selection.KFold(5))


@case("5000 rows, 500 columns, 20 values a row, Ridge", features=['model_selection.learning_curve'], tolerance=1e-05)
def sparse_learning_curve():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.learning_curve(linear_model.Ridge(tol=1e-10), x, y, cv=model_selection.KFold(5), train_sizes=[1000, 2000, 4000])[2]


@case("5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties", features=['model_selection.validation_curve'], tolerance=1e-05)
def sparse_validation_curve():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.validation_curve(linear_model.Ridge(tol=1e-10), x, y, param_name='alpha', param_range=[0.1, 1.0, 10.0], cv=model_selection.KFold(5))[1]


@case("5000 rows, 500 columns, 20 values a row, Ridge, 5 rounds", features=['model_selection.permutation_test_score'], tolerance=1e-05)
def sparse_permutation_test_score():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.permutation_test_score(linear_model.Ridge(tol=1e-10), x, y, cv=model_selection.KFold(5), n_permutations=5, random_state=0)[1]


@case("5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties", features=['model_selection.GridSearchCV'], tolerance=1e-05)
def sparse_GridSearchCV():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.GridSearchCV(linear_model.Ridge(tol=1e-10), {"alpha": [0.1, 1.0, 10.0]}, cv=model_selection.KFold(5)).fit(x, y).cv_results_['mean_test_score']


@case("5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties", features=['model_selection.RandomizedSearchCV'], tolerance=1e-05)
def sparse_RandomizedSearchCV():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.RandomizedSearchCV(linear_model.Ridge(tol=1e-10), {"alpha": [0.1, 1.0, 10.0]}, n_iter=2, random_state=0, cv=model_selection.KFold(5)).fit(x, y).cv_results_['mean_test_score']


@case("5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties", features=['model_selection.HalvingGridSearchCV'], tolerance=1e-05)
def sparse_HalvingGridSearchCV():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.HalvingGridSearchCV(linear_model.Ridge(tol=1e-10), {"alpha": [0.1, 1.0, 10.0]}, min_resources=500, random_state=0, cv=model_selection.KFold(5)).fit(x, y).cv_results_['mean_test_score'][-1:]


@case("5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties", features=['model_selection.HalvingRandomSearchCV'], tolerance=1e-05)
def sparse_HalvingRandomSearchCV():
    x, y = thin_line(5_000, 500, 20)
    return lambda: model_selection.HalvingRandomSearchCV(linear_model.Ridge(tol=1e-10), {"alpha": [0.1, 1.0, 10.0]}, min_resources=500, random_state=0, cv=model_selection.KFold(5)).fit(x, y).cv_results_['mean_test_score'][-1:]


@case("10000 rows, 2000 columns, 40 values a row, Ridge", features=['feature_selection.SelectFromModel'], tolerance=0.0001)
def sparse_SelectFromModel():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: feature_selection.SelectFromModel(linear_model.Ridge(tol=1e-10)).fit(x, y).estimator_.coef_


@case("2000 rows, 60 columns, 6 values a row, Ridge", features=['feature_selection.RFE'], tolerance=0)
def sparse_RFE():
    x, y = thin_line(2_000, 60, 6)
    return lambda: feature_selection.RFE(linear_model.Ridge(tol=1e-10), n_features_to_select=20, step=5).fit(x, y).ranking_


@case("2000 rows, 60 columns, 6 values a row, Ridge, 5 splits", features=['feature_selection.RFECV'], tolerance=1e-05)
def sparse_RFECV():
    x, y = thin_line(2_000, 60, 6)
    return lambda: (m := feature_selection.RFECV(linear_model.Ridge(tol=1e-10), step=10, cv=model_selection.KFold(5)).fit(x, y)) and np.ravel([m.cv_results_[f'split{i}_test_score'] for i in range(5)])


@case("1000 rows, 3 of 12 columns, 4 values a row, Ridge, 5 splits", features=['feature_selection.SequentialFeatureSelector'], tolerance=0)
def sparse_SequentialFeatureSelector():
    x, y = thin_line(1_000, 12, 4)
    return lambda: feature_selection.SequentialFeatureSelector(linear_model.Ridge(tol=1e-10), n_features_to_select=3, cv=model_selection.KFold(5)).fit(x, y).get_support(indices=True)


@case("5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression", features=['multiclass.OneVsRestClassifier'], tolerance=0)
def sparse_OneVsRestClassifier():
    x, y = thin(5_000, 1_000, 30, 4)
    return lambda: multiclass.OneVsRestClassifier(linear_model.LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)


@case("5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression", features=['multiclass.OneVsOneClassifier'], tolerance=0)
def sparse_OneVsOneClassifier():
    x, y = thin(5_000, 1_000, 30, 4)
    return lambda: multiclass.OneVsOneClassifier(linear_model.LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)


@case("5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression", features=['multiclass.OutputCodeClassifier'], tolerance=0)
def sparse_OutputCodeClassifier():
    x, y = thin(5_000, 1_000, 30, 4)
    return lambda: multiclass.OutputCodeClassifier(linear_model.LogisticRegression(tol=1e-8, max_iter=1000), random_state=0).fit(x, y).predict(x)


@case("5000 rows, 1000 columns, 30 values a row, 4 targets, Ridge", features=['multioutput.MultiOutputRegressor'], tolerance=1e-05)
def sparse_MultiOutputRegressor():
    x, _ = thin(5_000, 1_000, 30, 5)
    y = four_targets(x, False)
    return lambda: multioutput.MultiOutputRegressor(linear_model.Ridge(tol=1e-10)).fit(x, y).predict(x)


@case("5000 rows, 1000 columns, 30 values a row, 4 targets, LogisticRegression", features=['multioutput.MultiOutputClassifier'], tolerance=0)
def sparse_MultiOutputClassifier():
    x, _ = thin(5_000, 1_000, 30, 5)
    y = four_targets(x, True)
    return lambda: multioutput.MultiOutputClassifier(linear_model.LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)


@case("5000 rows, 1000 columns, 30 values a row, 4 targets, Ridge", features=['multioutput.RegressorChain'], tolerance=1e-05)
def sparse_RegressorChain():
    x, _ = thin(5_000, 1_000, 30, 5)
    y = four_targets(x, False)
    return lambda: multioutput.RegressorChain(linear_model.Ridge(tol=1e-10)).fit(x, y).predict(x)


@case("5000 rows, 1000 columns, 30 values a row, 4 targets, LogisticRegression", features=['multioutput.ClassifierChain'], tolerance=0)
def sparse_ClassifierChain():
    x, _ = thin(5_000, 1_000, 30, 5)
    y = four_targets(x, True)
    return lambda: multioutput.ClassifierChain(linear_model.LogisticRegression(tol=1e-8, max_iter=1000)).fit(x, y).predict(x)


@case("10000 rows, 2000 columns, 40 values a row, Ridge", features=['compose.TransformedTargetRegressor'], tolerance=1e-05)
def sparse_TransformedTargetRegressor():
    x, y = thin_line(10_000, 2_000, 40)
    return lambda: compose.TransformedTargetRegressor(linear_model.Ridge(tol=1e-10), func=np.cbrt, inverse_func=lambda v: v**3).fit(x, y).predict(x)


@case("20000 rows, 2000 columns, 40 values a row", features=['cluster.SpectralCoclustering'], tolerance=0)
def sparse_SpectralCoclustering():
    x, _ = thin(20_000, 2_000, 40, 5)
    return lambda: cluster.SpectralCoclustering(5, random_state=0).fit(x).row_labels_


@case("20000 rows, 2000 columns, 40 values a row, 5 by 5 fields, scaled once", features=['cluster.SpectralBiclustering'], tolerance=0)
def sparse_SpectralBiclustering():
    x, _ = thin(20_000, 2_000, 40, 5)
    row = np.arange(x.nnz) // 40 % 5
    x.data = x.data + (x.indices % 5 == row) * (40.0 + 20 * row)
    return lambda: cluster.SpectralBiclustering((5, 5), method='scale', n_components=4, n_best=4, random_state=0).fit(x).row_labels_


@case("5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6", features=['ensemble.VotingClassifier'], tolerance=1e-08)
def sparse_VotingClassifier():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.VotingClassifier([('a', tree.DecisionTreeClassifier(max_depth=3, random_state=0)), ('b', tree.DecisionTreeClassifier(max_depth=6, random_state=0))], voting='soft').fit(x, y).predict_proba(x)


@case("5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6", features=['ensemble.VotingRegressor'], tolerance=1e-08)
def sparse_VotingRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.VotingRegressor([('a', tree.DecisionTreeRegressor(max_depth=3, random_state=0)), ('b', tree.DecisionTreeRegressor(max_depth=6, random_state=0))]).fit(x, y).predict(x)


@case("5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6, 5 splits", features=['ensemble.StackingClassifier'], tolerance=1e-08)
def sparse_StackingClassifier():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.StackingClassifier([('a', tree.DecisionTreeClassifier(max_depth=3, random_state=0)), ('b', tree.DecisionTreeClassifier(max_depth=6, random_state=0))], tree.DecisionTreeClassifier(max_depth=3, random_state=0)).fit(x, y).predict(x)


@case("5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6, 5 splits", features=['ensemble.StackingRegressor'], tolerance=1e-08)
def sparse_StackingRegressor():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: ensemble.StackingRegressor([('a', tree.DecisionTreeRegressor(max_depth=3, random_state=0)), ('b', tree.DecisionTreeRegressor(max_depth=6, random_state=0))], tree.DecisionTreeRegressor(max_depth=3, random_state=0)).fit(x, y).predict(x)


@case("10000 rows, 2000 columns, 40 values a row, 2 classes, LogisticRegression", features=['model_selection.TunedThresholdClassifierCV'], tolerance=0.0001)
def sparse_TunedThresholdClassifierCV():
    x, y = thin(10_000, 2_000, 40, 2)
    return lambda: (m := model_selection.TunedThresholdClassifierCV(linear_model.LogisticRegression(tol=1e-8, max_iter=1000), response_method='decision_function').fit(x, y)) and [m.best_threshold_, m.best_score_]


@case("50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Normalizer", features=['pipeline.Pipeline'], tolerance=1e-12)
def sparse_Pipeline():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: pipeline.make_pipeline(preprocessing.MaxAbsScaler(), preprocessing.Normalizer()).fit_transform(x).tocsr().data


@case("50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Binarizer", features=['pipeline.FeatureUnion'], tolerance=1e-12)
def sparse_FeatureUnion():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: pipeline.make_union(preprocessing.MaxAbsScaler(), preprocessing.Binarizer()).fit_transform(x).tocsr().data


@case("50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Binarizer", features=['compose.ColumnTransformer'], tolerance=1e-12)
def sparse_ColumnTransformer():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: compose.ColumnTransformer([('a', preprocessing.MaxAbsScaler(), np.arange(2_000)), ('b', preprocessing.Binarizer(), np.arange(2_000, 4_000))], remainder='passthrough').fit_transform(x).tocsr().data


@case("20000 rows, 5000 columns, 50 values a row", features=['dummy.DummyClassifier'], tolerance=0)
def sparse_DummyClassifier():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: dummy.DummyClassifier(strategy='stratified', random_state=0).fit(x, y).predict_proba(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['dummy.DummyRegressor'], tolerance=0)
def sparse_DummyRegressor():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: dummy.DummyRegressor(strategy='median').fit(x, y).predict(x)


@case("20000 rows, 5000 columns, 50 values a row", features=['model_selection.train_test_split'], tolerance=0)
def sparse_train_test_split():
    x, y = thin(20_000, 5_000, 50, 5)
    return lambda: model_selection.train_test_split(x, y, random_state=0)[1].data


@case("20000 rows, 5000 columns, 50 values a row", features=['utils.resample'], tolerance=0)
def sparse_resample():
    x, _ = thin(20_000, 5_000, 50, 5)
    return lambda: utils.resample(x, random_state=0).data


@case("20000 rows, 5000 columns, 50 values a row", features=['utils.shuffle'], tolerance=0)
def sparse_shuffle():
    x, _ = thin(20_000, 5_000, 50, 5)
    return lambda: utils.shuffle(x, random_state=0).data


@case("5000 rows, 2000 columns, 40 values a row", features=['metrics.silhouette_samples'], tolerance=1e-08)
def sparse_silhouette_samples():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: metrics.silhouette_samples(x, y)


@case("5000 rows, 2000 columns, 40 values a row", features=['metrics.silhouette_score'], tolerance=1e-08)
def sparse_silhouette_score():
    x, y = thin(5_000, 2_000, 40, 5)
    return lambda: [metrics.silhouette_score(x, y)]


@case("20000 rows, 300 columns, 20 values a row", features=['linear_model.ridge_regression'], tolerance=1e-06)
def sparse_ridge_regression():
    x, y = thin_line(20_000, 300, 20)
    return lambda: linear_model.ridge_regression(x, y, 1.0, tol=1e-10)


@case("10000 rows, 300 columns, 20 values a row, 100 penalties, tolerance 1e-8", features=['linear_model.enet_path'], tolerance=0.0001)
def sparse_enet_path():
    x, y = thin_line(10_000, 300, 20)
    return lambda: linear_model.enet_path(x, y, tol=1e-8, max_iter=10_000)[1].T


@case("10000 rows, 300 columns, 20 values a row, 100 penalties, tolerance 1e-8", features=['linear_model.lasso_path'], tolerance=0.0001)
def sparse_lasso_path():
    x, y = thin_line(10_000, 300, 20)
    return lambda: linear_model.lasso_path(x, y, tol=1e-8, max_iter=10_000)[1].T


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.scale'], tolerance=1e-09)
def sparse_scale():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: np.asarray(preprocessing.scale(x, with_mean=False).sum(axis=0)).ravel()


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.maxabs_scale'], tolerance=1e-09)
def sparse_maxabs_scale():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.maxabs_scale(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.robust_scale'], tolerance=1e-09)
def sparse_robust_scale():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.robust_scale(x, with_centering=False).data


@case("50000 rows, 5000 columns, 50 values a row", features=['preprocessing.add_dummy_feature'], tolerance=1e-09)
def sparse_add_dummy_feature():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: preprocessing.add_dummy_feature(x).data


@case("50000 rows, 5000 columns, 50 values a row", features=['utils.safe_sqr'], tolerance=1e-09)
def sparse_safe_sqr():
    x, _ = thin(50_000, 5_000, 50, 5)
    return lambda: utils.safe_sqr(x).data
