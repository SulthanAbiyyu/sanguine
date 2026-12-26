import numpy as np
from sklearn import metrics
from sklearn.base import BaseEstimator, ClassifierMixin

from cases import case


def regression_pair(n, positive=False):
    r = np.random.RandomState(0)
    y_true = r.randn(n)
    y_pred = y_true + 0.1 * r.randn(n)
    return (np.abs(y_true) + 0.1, np.abs(y_pred) + 0.1) if positive else (y_true, y_pred)


@case("100000 targets and predictions", features=["metrics.mean_absolute_error"], tolerance=1e-12)
def mean_absolute_error():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.mean_absolute_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.mean_squared_error"], tolerance=1e-12)
def mean_squared_error():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.mean_squared_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.root_mean_squared_error"], tolerance=1e-12)
def root_mean_squared_error():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.root_mean_squared_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.mean_absolute_percentage_error"], tolerance=1e-12)
def mean_absolute_percentage_error():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.mean_absolute_percentage_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.max_error"], tolerance=1e-12)
def max_error():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.max_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.r2_score"], tolerance=1e-12)
def r2_score():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.r2_score(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.explained_variance_score"], tolerance=1e-12)
def explained_variance_score():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.explained_variance_score(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.mean_squared_log_error"], tolerance=1e-12)
def mean_squared_log_error():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.mean_squared_log_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.root_mean_squared_log_error"], tolerance=1e-12)
def root_mean_squared_log_error():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.root_mean_squared_log_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.mean_pinball_loss"], tolerance=1e-12)
def mean_pinball_loss():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.mean_pinball_loss(y_true, y_pred, alpha=0.1)

@case("100000 targets and predictions", features=["metrics.median_absolute_error"], tolerance=1e-12)
def median_absolute_error():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.median_absolute_error(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.d2_pinball_score"], tolerance=1e-12)
def d2_pinball_score():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.d2_pinball_score(y_true, y_pred, alpha=0.1)

@case("100000 targets and predictions", features=["metrics.d2_absolute_error_score"], tolerance=1e-12)
def d2_absolute_error_score():
    y_true, y_pred = regression_pair(100_000)
    return lambda: metrics.d2_absolute_error_score(y_true, y_pred)

@case("100000 targets and predictions, power 1.7", features=["metrics.mean_tweedie_deviance"], tolerance=1e-11)
def mean_tweedie_deviance():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.mean_tweedie_deviance(y_true, y_pred, power=1.7)


@case("100000 targets and predictions, power 1.5", tolerance=1e-11)
def mean_tweedie_deviance_sqrt():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.mean_tweedie_deviance(y_true, y_pred, power=1.5)

@case("100000 targets and predictions", features=["metrics.mean_poisson_deviance"], tolerance=1e-12)
def mean_poisson_deviance():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.mean_poisson_deviance(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.mean_gamma_deviance"], tolerance=1e-12)
def mean_gamma_deviance():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.mean_gamma_deviance(y_true, y_pred)

@case("100000 targets and predictions", features=["metrics.d2_tweedie_score"], tolerance=1e-12)
def d2_tweedie_score():
    y_true, y_pred = regression_pair(100_000, positive=True)
    return lambda: metrics.d2_tweedie_score(y_true, y_pred, power=1)

def label_pair(n, classes):
    r = np.random.RandomState(0)
    y_true = r.randint(0, classes, n)
    other = r.randint(0, classes, n)
    return y_true, np.where(r.random_sample(n) < 0.7, y_true, other)

@case("100000 labels in 10 classes", features=['metrics.confusion_matrix'], tolerance=1e-12)
def confusion_matrix():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.confusion_matrix(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.accuracy_score'], tolerance=1e-12)
def accuracy_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.accuracy_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.zero_one_loss'], tolerance=1e-12)
def zero_one_loss():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.zero_one_loss(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.hamming_loss'], tolerance=1e-12)
def hamming_loss():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.hamming_loss(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.balanced_accuracy_score'], tolerance=1e-12)
def balanced_accuracy_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.balanced_accuracy_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.cohen_kappa_score'], tolerance=1e-12)
def cohen_kappa_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.cohen_kappa_score(y_true, y_pred, weights="quadratic")

@case("100000 labels in 10 classes", features=['metrics.matthews_corrcoef'], tolerance=1e-12)
def matthews_corrcoef():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.matthews_corrcoef(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.multilabel_confusion_matrix'], tolerance=1e-12)
def multilabel_confusion_matrix():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.multilabel_confusion_matrix(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.precision_recall_fscore_support'], tolerance=1e-12)
def precision_recall_fscore_support():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.precision_recall_fscore_support(y_true, y_pred, average=None)

@case("100000 labels in 10 classes", features=['metrics.precision_score'], tolerance=1e-12)
def precision_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.precision_score(y_true, y_pred, average="macro")

@case("100000 labels in 10 classes", features=['metrics.recall_score'], tolerance=1e-12)
def recall_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.recall_score(y_true, y_pred, average="macro")

@case("100000 labels in 10 classes", features=['metrics.fbeta_score'], tolerance=1e-12)
def fbeta_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.fbeta_score(y_true, y_pred, average="macro", beta=0.5)

@case("100000 labels in 10 classes", features=['metrics.f1_score'], tolerance=1e-12)
def f1_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.f1_score(y_true, y_pred, average="macro")

@case("100000 labels in 10 classes", features=['metrics.jaccard_score'], tolerance=1e-12)
def jaccard_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.jaccard_score(y_true, y_pred, average="macro")

@case("100000 labels in 2 classes", features=['metrics.class_likelihood_ratios'], tolerance=1e-12)
def class_likelihood_ratios():
    y_true, y_pred = label_pair(100_000, 2)
    return lambda: metrics.class_likelihood_ratios(y_true, y_pred)

def class_probabilities(n, classes):
    r = np.random.RandomState(0)
    y_true = r.randint(0, classes, n)
    proba = r.random_sample((n, classes))
    proba[np.arange(n), y_true] += 1
    return y_true, proba / proba.sum(axis=1, keepdims=True)


def binary_scores(n):
    r = np.random.RandomState(0)
    y_true = r.randint(0, 2, n)
    return y_true, y_true + r.randn(n)

@case("20000 samples, 5 classes", features=['metrics.log_loss'], tolerance=1e-12)
def log_loss():
    y_true, proba = class_probabilities(20_000, 5)
    return lambda: metrics.log_loss(y_true, proba)

@case("20000 samples, 5 classes", features=['metrics.brier_score_loss'], tolerance=1e-12)
def brier_score_loss():
    y_true, proba = class_probabilities(20_000, 5)
    return lambda: metrics.brier_score_loss(y_true, proba)

@case("20000 samples, 5 classes", features=['metrics.d2_log_loss_score'], tolerance=1e-12)
def d2_log_loss_score():
    y_true, proba = class_probabilities(20_000, 5)
    return lambda: metrics.d2_log_loss_score(y_true, proba)

@case("20000 samples, 5 classes", features=['metrics.d2_brier_score'], tolerance=1e-12)
def d2_brier_score():
    y_true, proba = class_probabilities(20_000, 5)
    return lambda: metrics.d2_brier_score(y_true, proba)

@case("20000 samples, 5 classes", features=['metrics.hinge_loss'], tolerance=1e-12)
def hinge_loss():
    y_true, proba = class_probabilities(20_000, 5)
    return lambda: metrics.hinge_loss(y_true, proba)

@case("20000 samples, 5 classes", features=['metrics.top_k_accuracy_score'], tolerance=1e-12)
def top_k_accuracy_score():
    y_true, proba = class_probabilities(20_000, 5)
    return lambda: metrics.top_k_accuracy_score(y_true, proba, k=2)

@case("50000 binary labels and distinct scores", features=['metrics.confusion_matrix_at_thresholds'], tolerance=1e-12)
def confusion_matrix_at_thresholds():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.confusion_matrix_at_thresholds(y_true, score)[2]

@case("A curve of 50000 points", features=['metrics.auc'], tolerance=1e-12)
def auc():
    _, score = binary_scores(50_000)
    x = np.arange(50_000.0)
    return lambda: metrics.auc(x, score)

@case("50000 binary labels and distinct scores", features=['metrics.roc_curve'], tolerance=1e-12)
def roc_curve():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.roc_curve(y_true, score)[1]

@case("50000 binary labels and distinct scores", features=['metrics.roc_auc_score'], tolerance=1e-12)
def roc_auc_score():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.roc_auc_score(y_true, score)

@case("50000 binary labels and distinct scores", features=['metrics.precision_recall_curve'], tolerance=1e-12)
def precision_recall_curve():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.precision_recall_curve(y_true, score)[0]

@case("50000 binary labels and distinct scores", features=['metrics.average_precision_score'], tolerance=1e-12)
def average_precision_score():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.average_precision_score(y_true, score)

@case("50000 binary labels and distinct scores", features=['metrics.det_curve'], tolerance=1e-12)
def det_curve():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.det_curve(y_true, score)[1]

@case("100000 labels in 10 classes", features=['metrics.cluster.contingency_matrix'], tolerance=1e-12)
def contingency_matrix():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.cluster.contingency_matrix(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.cluster.pair_confusion_matrix'], tolerance=1e-12)
def pair_confusion_matrix():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.cluster.pair_confusion_matrix(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.rand_score'], tolerance=1e-12)
def rand_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.rand_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.adjusted_rand_score'], tolerance=1e-12)
def adjusted_rand_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.adjusted_rand_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.fowlkes_mallows_score'], tolerance=1e-12)
def fowlkes_mallows_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.fowlkes_mallows_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.mutual_info_score'], tolerance=1e-12)
def mutual_info_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.mutual_info_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.homogeneity_completeness_v_measure'], tolerance=1e-12)
def homogeneity_completeness_v_measure():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.homogeneity_completeness_v_measure(y_true, y_pred, beta=2.0)[2]

@case("100000 labels in 10 classes", features=['metrics.homogeneity_score'], tolerance=1e-12)
def homogeneity_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.homogeneity_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.completeness_score'], tolerance=1e-12)
def completeness_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.completeness_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.v_measure_score'], tolerance=1e-12)
def v_measure_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.v_measure_score(y_true, y_pred)

@case("100000 labels in 10 classes", features=['metrics.normalized_mutual_info_score'], tolerance=1e-12)
def normalized_mutual_info_score():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.normalized_mutual_info_score(y_true, y_pred)

@case("20000 labels in 10 classes", features=['metrics.adjusted_mutual_info_score'], tolerance=1e-10)
def adjusted_mutual_info_score():
    y_true, y_pred = label_pair(20_000, 10)
    return lambda: metrics.adjusted_mutual_info_score(y_true, y_pred)

def relevance_pair(rows, cols, grades):
    r = np.random.RandomState(0)
    relevance = r.randint(0, grades, (rows, cols))
    return relevance, relevance + r.randn(rows, cols)

@case("5000 queries with 20 documents, relevance 0 to 4", features=['metrics.dcg_score'], tolerance=1e-12)
def dcg_score():
    relevance, scores = relevance_pair(5_000, 20, 5)
    return lambda: metrics.dcg_score(relevance, scores, k=10)

@case("5000 queries with 20 documents, relevance 0 to 4", features=['metrics.ndcg_score'], tolerance=1e-12)
def ndcg_score():
    relevance, scores = relevance_pair(5_000, 20, 5)
    return lambda: metrics.ndcg_score(relevance, scores, k=10)

@case("5000 samples with 20 labels", features=['metrics.coverage_error'], tolerance=1e-12)
def coverage_error():
    relevant, scores = relevance_pair(5_000, 20, 2)
    return lambda: metrics.coverage_error(relevant, scores)

@case("5000 samples with 20 labels", features=['metrics.label_ranking_average_precision_score'], tolerance=1e-12)
def label_ranking_average_precision_score():
    relevant, scores = relevance_pair(5_000, 20, 2)
    return lambda: metrics.label_ranking_average_precision_score(relevant, scores)

@case("5000 samples with 20 labels", features=['metrics.label_ranking_loss'], tolerance=1e-12)
def label_ranking_loss():
    relevant, scores = relevance_pair(5_000, 20, 2)
    return lambda: metrics.label_ranking_loss(relevant, scores)

def two_samples(rows, cols):
    r = np.random.RandomState(0)
    return r.randn(rows, cols), r.randn(rows, cols)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise_distances'], tolerance=1e-12)
def pairwise_distances():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances(x, y, metric="chebyshev")

@case("1000 by 1000 rows, 20 columns", features=["metrics.pairwise_distances"], tolerance=1e-12)
def pairwise_distances_minkowski():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances(x, y, metric="minkowski", p=3)

@case("1000 by 1000 rows, 20 columns", features=["metrics.pairwise_distances"], tolerance=1e-12)
def pairwise_distances_canberra():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances(x, y, metric="canberra")

@case("1000 by 1000 rows, 20 columns", features=["metrics.pairwise_distances"], tolerance=1e-12)
def pairwise_distances_braycurtis():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances(x, y, metric="braycurtis")

@case("1000 by 1000 rows, 20 columns", features=["metrics.pairwise_distances"], tolerance=1e-12)
def pairwise_distances_correlation():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances(x, y, metric="correlation")

@case("1000 by 1000 rows, 20 columns", features=["metrics.pairwise_distances"], tolerance=1e-12)
def pairwise_distances_hamming():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances(x, y, metric="hamming")

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.euclidean_distances'], tolerance=1e-10)
def euclidean_distances():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.euclidean_distances(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.manhattan_distances'], tolerance=1e-10)
def manhattan_distances():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.manhattan_distances(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.cosine_distances'], tolerance=1e-10)
def cosine_distances():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.cosine_distances(x, y)

@case("1000 by 1000 rows, 20 columns, 1 in 7 missing", features=['metrics.pairwise.nan_euclidean_distances'], tolerance=1e-10)
def nan_euclidean_distances():
    x, y = two_samples(1_000, 20)
    x.flat[::7] = np.nan
    return lambda: metrics.pairwise.nan_euclidean_distances(x, y)

@case("1000 by 1000 positions", features=['metrics.pairwise.haversine_distances'], tolerance=1e-12)
def haversine_distances():
    x, y = two_samples(1_000, 2)
    return lambda: metrics.pairwise.haversine_distances(x, y)

@case("Row sums of 1000 by 1000 distances, 100 rows at a time", features=['metrics.pairwise_distances_chunked'], tolerance=1e-10)
def pairwise_distances_chunked():
    x, y = two_samples(1_000, 20)
    return lambda: np.concatenate([d.sum(axis=1) for d in metrics.pairwise_distances_chunked(x, y, working_memory=0.8)])

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise_distances_argmin_min'], tolerance=1e-10)
def pairwise_distances_argmin_min():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances_argmin_min(x, y)[1]

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise_distances_argmin'], tolerance=1e-12)
def pairwise_distances_argmin():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise_distances_argmin(x, y, metric="manhattan")

@case("20000 row pairs, 20 columns", features=['metrics.pairwise.paired_distances'], tolerance=1e-12)
def paired_distances():
    x, y = two_samples(20_000, 20)
    return lambda: metrics.pairwise.paired_distances(x, y)

@case("20000 row pairs, 20 columns", features=['metrics.pairwise.paired_euclidean_distances'], tolerance=1e-12)
def paired_euclidean_distances():
    x, y = two_samples(20_000, 20)
    return lambda: metrics.pairwise.paired_euclidean_distances(x, y)

@case("20000 row pairs, 20 columns", features=['metrics.pairwise.paired_manhattan_distances'], tolerance=1e-12)
def paired_manhattan_distances():
    x, y = two_samples(20_000, 20)
    return lambda: metrics.pairwise.paired_manhattan_distances(x, y)

@case("20000 row pairs, 20 columns", features=['metrics.pairwise.paired_cosine_distances'], tolerance=1e-12)
def paired_cosine_distances():
    x, y = two_samples(20_000, 20)
    return lambda: metrics.pairwise.paired_cosine_distances(x, y)

@case("Five metrics looked up by name, 300 by 300 rows, 2 columns", features=['metrics.pairwise.distance_metrics'], tolerance=1e-10)
def distance_metrics():
    x, y = two_samples(300, 2)
    return lambda: [metrics.pairwise.distance_metrics()[name](x, y).sum()
                    for name in ("euclidean", "manhattan", "cosine", "nan_euclidean", "haversine")]

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.pairwise_kernels'], tolerance=1e-12)
def pairwise_kernels():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.pairwise_kernels(x, y, metric="rbf", gamma=0.1)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.linear_kernel'], tolerance=1e-12)
def linear_kernel():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.linear_kernel(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.polynomial_kernel'], tolerance=1e-12)
def polynomial_kernel():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.polynomial_kernel(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.rbf_kernel'], tolerance=1e-12)
def rbf_kernel():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.rbf_kernel(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.laplacian_kernel'], tolerance=1e-12)
def laplacian_kernel():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.laplacian_kernel(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.sigmoid_kernel'], tolerance=1e-12)
def sigmoid_kernel():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.sigmoid_kernel(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.cosine_similarity'], tolerance=1e-12)
def cosine_similarity():
    x, y = two_samples(1_000, 20)
    return lambda: metrics.pairwise.cosine_similarity(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.additive_chi2_kernel'], tolerance=1e-12)
def additive_chi2_kernel():
    x, y = map(np.abs, two_samples(1_000, 20))
    return lambda: metrics.pairwise.additive_chi2_kernel(x, y)

@case("1000 by 1000 rows, 20 columns", features=['metrics.pairwise.chi2_kernel'], tolerance=1e-12)
def chi2_kernel():
    x, y = map(np.abs, two_samples(1_000, 20))
    return lambda: metrics.pairwise.chi2_kernel(x, y)

@case("Every kernel by name, 300 by 300 rows, 20 columns", features=['metrics.pairwise.kernel_metrics'], tolerance=1e-10)
def kernel_metrics():
    x, y = map(np.abs, two_samples(300, 20))
    return lambda: [metrics.pairwise.kernel_metrics()[name](x, y).sum() for name in
                    ("linear", "polynomial", "rbf", "laplacian", "sigmoid", "cosine", "additive_chi2", "chi2")]

def labelled_points(rows, cols, clusters):
    r = np.random.RandomState(0)
    labels = r.randint(0, clusters, rows)
    return r.randn(rows, cols) + labels[:, None], labels

@case("2000 samples, 10 columns, 5 clusters", features=['metrics.silhouette_samples'], tolerance=1e-9)
def silhouette_samples():
    x, labels = labelled_points(2_000, 10, 5)
    return lambda: metrics.silhouette_samples(x, labels)

@case("2000 samples, 10 columns, 5 clusters", features=['metrics.silhouette_score'], tolerance=1e-9)
def silhouette_score():
    x, labels = labelled_points(2_000, 10, 5)
    return lambda: metrics.silhouette_score(x, labels)

@case("20000 samples, 10 columns, 5 clusters", features=['metrics.calinski_harabasz_score'], tolerance=1e-12)
def calinski_harabasz_score():
    x, labels = labelled_points(20_000, 10, 5)
    return lambda: metrics.calinski_harabasz_score(x, labels)

@case("20000 samples, 10 columns, 5 clusters", features=['metrics.davies_bouldin_score'], tolerance=1e-12)
def davies_bouldin_score():
    x, labels = labelled_points(20_000, 10, 5)
    return lambda: metrics.davies_bouldin_score(x, labels)

@case("Two sets of 20 biclusters of a 300 by 200 matrix", features=['metrics.consensus_score'], tolerance=1e-12)
def consensus_score():
    r = np.random.RandomState(0)
    a_rows, a_cols, b_rows, b_cols = [r.random_sample((20, cols)) < 0.2 for cols in (300, 200, 300, 200)]
    a, b = (a_rows, a_cols), (b_rows, b_cols)
    return lambda: metrics.consensus_score(a, b)

@case("Accuracy at 500 thresholds", features=['metrics.metric_at_thresholds'], tolerance=1e-12)
def metric_at_thresholds():
    y_true, score = binary_scores(500)
    return lambda: metrics.metric_at_thresholds(y_true, score, metrics.accuracy_score)[0]

@case("100000 labels in 10 classes", features=['metrics.classification_report'], tolerance=1e-12)
def classification_report():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: list(metrics.classification_report(y_true, y_pred, digits=3).encode())

@case("1000 x 1000 rows, 100 columns of zeros and ones", features=["metrics.DistanceMetric"], tolerance=1e-12)
def DistanceMetric_jaccard():
    x = (np.random.RandomState(0).random_sample((1_000, 100)) < 0.3).astype(float)
    metric = metrics.DistanceMetric.get_metric("jaccard")
    return lambda: metric.pairwise(x, x)

@case("1000 x 1000 rows, 20 columns", features=["metrics.DistanceMetric"], tolerance=1e-12)
def DistanceMetric_mahalanobis():
    x = np.random.RandomState(0).randn(1_000, 20)
    v = np.eye(20) + 0.3 * (np.eye(20, k=1) + np.eye(20, k=-1))
    metric = metrics.DistanceMetric.get_metric("mahalanobis", VI=v)
    return lambda: metric.pairwise(x, x)

class Fixed(ClassifierMixin, BaseEstimator):
    """A model for the classes 0 and 1 whose answers are known beforehand."""

    def __init__(self, sure):
        self.sure = sure
        self.labels = (sure >= 0.5).astype(float)
        self.classes_ = np.array([0.0, 1.0])

    def fit(self, x, y):
        return self

    def predict(self, x):
        return self.labels

    def decision_function(self, x):
        return self.sure


def two_class_answers(n):
    r = np.random.RandomState(0)
    y = (r.random_sample(n) < 0.5).astype(float)
    return y, Fixed(y + r.randn(n))

@case("F2 of 100000 predictions", features=["metrics.make_scorer"], tolerance=1e-12)
def make_scorer():
    y, model = two_class_answers(100_000)
    scorer = metrics.make_scorer(metrics.fbeta_score, beta=2)
    return lambda: scorer(model, None, y)

@case("roc_auc of 100000 rows, by name", features=["metrics.get_scorer"], tolerance=1e-12)
def get_scorer():
    y, model = two_class_answers(100_000)
    return lambda: metrics.get_scorer("roc_auc")(model, None, y)

@case("all names but the four for several labels per row", features=["metrics.get_scorer_names"], tolerance=0)
def get_scorer_names():
    return lambda: np.array([len(n) for n in metrics.get_scorer_names() if not n.endswith("_samples")])

@case("4 scores of 100000 rows", features=["metrics.check_scoring"], tolerance=1e-12)
def check_scoring():
    y, model = two_class_answers(100_000)
    names = ["roc_auc", "average_precision", "accuracy", "f1"]
    return lambda: list(metrics.check_scoring(model, scoring=names)(model, None, y).values())

@case("100000 labels in 10 classes; no drawing on either side", features=['metrics.ConfusionMatrixDisplay'], tolerance=1e-12)
def ConfusionMatrixDisplay():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: metrics.ConfusionMatrixDisplay(metrics.confusion_matrix(y_true, y_pred, normalize='true')).confusion_matrix

def roc_display(y_true, score):
    fpr, tpr, _ = metrics.roc_curve(y_true, score)
    d = metrics.RocCurveDisplay(fpr=fpr, tpr=tpr, roc_auc=metrics.auc(fpr, tpr))
    return np.concatenate([np.ravel(d.roc_auc), np.ravel(d.tpr)])

@case("50000 binary labels and distinct scores; no drawing on either side", features=['metrics.RocCurveDisplay'], tolerance=1e-12)
def RocCurveDisplay():
    y_true, score = binary_scores(50_000)
    return lambda: roc_display(y_true, score)

def precision_recall_display(y_true, score):
    precision, recall, _ = metrics.precision_recall_curve(y_true, score)
    d = metrics.PrecisionRecallDisplay(precision, recall, average_precision=metrics.average_precision_score(y_true, score))
    return np.concatenate([np.ravel(d.average_precision), np.ravel(d.precision)])

@case("50000 binary labels and distinct scores; no drawing on either side", features=['metrics.PrecisionRecallDisplay'], tolerance=1e-12)
def PrecisionRecallDisplay():
    y_true, score = binary_scores(50_000)
    return lambda: precision_recall_display(y_true, score)

@case("50000 binary labels and distinct scores; no drawing on either side", features=['metrics.DetCurveDisplay'], tolerance=1e-12)
def DetCurveDisplay():
    y_true, score = binary_scores(50_000)
    return lambda: metrics.DetCurveDisplay(**dict(zip(('fpr', 'fnr'), metrics.det_curve(y_true, score)))).fnr

def prediction_error_display(y_true, y_pred):
    rows = np.random.RandomState(0).choice(np.arange(len(y_true)), size=50_000)
    return metrics.PredictionErrorDisplay(y_true=y_true[rows], y_pred=y_pred[rows]).y_pred

@case("50000 rows drawn out of 100000; no drawing on either side", features=['metrics.PredictionErrorDisplay'], tolerance=1e-12)
def PredictionErrorDisplay():
    y_true, y_pred = label_pair(100_000, 10)
    return lambda: prediction_error_display(y_true, y_pred)
