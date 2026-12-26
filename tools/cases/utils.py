import numpy as np
from sklearn import utils
from sklearn.utils import arrayfuncs, class_weight, extmath, random  # noqa: F401

from cases import case
from cases.dummy import labels

@case("100000 labels, 5 classes", features=['utils.class_weight.compute_class_weight'], tolerance=1e-12)
def compute_class_weight():
    y = labels(100_000)
    return lambda: utils.class_weight.compute_class_weight("balanced", classes=np.arange(5.0), y=y)

@case("100000 labels, 5 classes", features=['utils.class_weight.compute_sample_weight'], tolerance=1e-12)
def compute_sample_weight():
    y = labels(100_000)
    return lambda: utils.class_weight.compute_sample_weight("balanced", y)

@case("20000 rows, 10 columns", features=['utils.resample'], tolerance=1e-12)
def resample():
    x = np.random.RandomState(0).randn(20_000, 10)
    return lambda: utils.resample(x, random_state=0)

@case("20000 rows, 10 columns", features=['utils.shuffle'], tolerance=1e-12)
def shuffle():
    x = np.random.RandomState(0).randn(20_000, 10)
    return lambda: utils.shuffle(x, random_state=0)

@case("5000 of 1000000", features=['utils.random.sample_without_replacement'], tolerance=1e-12)
def sample_without_replacement():
    pass
    return lambda: utils.random.sample_without_replacement(1_000_000, 5_000, random_state=0)

@case("100000 batches", features=['utils.gen_batches'], tolerance=1e-12)
def gen_batches():
    pass
    return lambda: [s.stop for s in utils.gen_batches(1_000_000, 10)]

@case("100000 slices", features=['utils.gen_even_slices'], tolerance=1e-12)
def gen_even_slices():
    pass
    return lambda: [s.stop for s in utils.gen_even_slices(1_000_000, 100_000)]

@case("20000 rows, 10 columns", features=['utils.extmath.density'], tolerance=1e-12)
def density():
    x = np.random.RandomState(0).randn(20_000, 10)
    return lambda: [utils.extmath.density(x)]

@case("20000 rows, 10 columns", features=['utils.arrayfuncs.min_pos'], tolerance=1e-12)
def min_pos():
    x = np.random.RandomState(0).randn(20_000, 10)
    return lambda: [utils.arrayfuncs.min_pos(x.ravel())]

@case("20000 rows, 10 columns", features=['utils.safe_sqr'], tolerance=1e-12)
def safe_sqr():
    x = np.random.RandomState(0).randn(20_000, 10)
    return lambda: utils.safe_sqr(x)

@case("100000 values, 5 distinct", features=['utils.extmath.weighted_mode'], tolerance=1e-12)
def weighted_mode():
    y = labels(100_000)
    w = np.random.RandomState(1).random_sample(100_000)
    return lambda: np.ravel(utils.extmath.weighted_mode(y, w))

@case("1000000 bytes", features=['utils.murmurhash3_32'], tolerance=1e-12)
def murmurhash3_32():
    data = bytes(i % 251 for i in range(1_000_000))
    return lambda: [utils.murmurhash3_32(data, seed=0, positive=True)]

@case("200 x 200", features=['utils.extmath.fast_logdet'], tolerance=1e-12)
def fast_logdet():
    a = np.random.RandomState(0).randn(200, 200) + 40 * np.eye(200)
    return lambda: [utils.extmath.fast_logdet(a)]

@case("2000 rows, 200 columns", features=['utils.extmath.randomized_range_finder'], tolerance=1e-9)
def randomized_range_finder():
    x = np.random.RandomState(0).randn(2_000, 200)
    return lambda: np.array([np.sum((utils.extmath.randomized_range_finder(x, size=20, n_iter=4, random_state=0).T @ x[:, 0]) ** 2)])

@case("2000 rows, 200 columns", features=['utils.extmath.randomized_svd'], tolerance=1e-9)
def randomized_svd():
    x = np.random.RandomState(0).randn(2_000, 200)
    return lambda: utils.extmath.randomized_svd(x, 10, random_state=0)[1]

@case("100000 rows, 50 columns", features=['utils.assert_all_finite'], tolerance=0)
def assert_all_finite():
    x = np.random.RandomState(0).random_sample((100_000, 50))
    return lambda: [1.0, utils.assert_all_finite(x)][:1]

@case("three inputs, 1000 times", features=['utils.check_consistent_length'], tolerance=0)
def check_consistent_length():
    x = np.random.RandomState(0).random_sample((100_000, 50))
    return lambda: [1.0, [utils.check_consistent_length(x, x, x) for _ in range(1000)]][:1]

@case("100000 rows, 50 columns", features=['utils.check_array'], tolerance=0)
def check_array():
    x = np.random.RandomState(0).random_sample((100_000, 50))
    return lambda: [utils.check_array(x)[3, 3]]

@case("100000 rows, 50 columns", features=['utils.check_X_y'], tolerance=0)
def check_x_y():
    x = np.random.RandomState(0).random_sample((100_000, 50))
    y = x[:, 0].copy()
    return lambda: [utils.check_X_y(x, y)[0][3, 3]]

from sklearn.utils import graph, multiclass, sparsefuncs, sparsefuncs_fast, validation  # noqa: E402

@case("1000000 rows, copied", features=['utils.validation.column_or_1d'], tolerance=0)
def column_or_1d():
    x = np.random.RandomState(0).random_sample((1_000_000, 1))
    return lambda: validation.column_or_1d(x).copy()

@case("1000 numbers, one at a time", features=['utils.check_scalar'], tolerance=0)
def check_scalar():
    pass
    return lambda: [utils.check_scalar(i / 1000.0, "alpha", float, min_val=0.0, max_val=1.0, include_boundaries="left") for i in range(1000)]

@case("1000 x 1000, not symmetric", features=['utils.validation.check_symmetric'], tolerance=0)
def check_symmetric():
    x = np.random.RandomState(0).random_sample((1000, 1000))
    return lambda: validation.check_symmetric(x, raise_warning=False)

@case("1000000 labels, 5 classes", features=['utils.multiclass.type_of_target'], tolerance=0)
def type_of_target():
    y = labels(1_000_000)
    return lambda: [float(multiclass.type_of_target(y) == "multiclass")]

@case("100000 rows, 10 labels", features=['utils.multiclass.is_multilabel'], tolerance=0)
def is_multilabel():
    y = (labels(1_000_000) > 2.0).astype(float).reshape(100_000, 10)
    return lambda: [float(multiclass.is_multilabel(y))]

@case("1000000 labels, 5 classes", features=['utils.multiclass.unique_labels'], tolerance=0)
def unique_labels():
    y = labels(1_000_000)
    return lambda: multiclass.unique_labels(y)

from scipy import sparse


def scattered(rows):
    k = np.arange(rows * 20)
    values = np.random.RandomState(0).random_sample(rows * 20)
    return sparse.csr_matrix((values, k % 20 * 50 + k // 20 * (k % 20) % 50, 20 * np.arange(rows + 1)), shape=(rows, 1000))
@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs.mean_variance_axis'], tolerance=1e-10)
def mean_variance_axis():
    x = scattered(100_000)
    return lambda: np.add(*sparsefuncs.mean_variance_axis(x, axis=0))

@case("100000 rows with 20 values each, 1000 columns, after as many before", features=['utils.sparsefuncs.incr_mean_variance_axis'], tolerance=1e-10)
def incr_mean_variance_axis():
    x = scattered(100_000)
    before = sparsefuncs.mean_variance_axis(x, axis=0)
    return lambda: np.add(*sparsefuncs.incr_mean_variance_axis(x, axis=0, last_mean=before[0].copy(), last_var=before[1].copy(), last_n=100_000.0)[:2])

@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs.inplace_column_scale', 'utils.sparsefuncs.inplace_csr_column_scale'], tolerance=0)
def inplace_column_scale():
    x = scattered(100_000)
    scale = np.where(np.arange(1000) % 3 == 0, -1.0, 1.0)
    return lambda: (sparsefuncs.inplace_column_scale(x, scale), x.data[:1_980_000:99])[1]

@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs.inplace_row_scale'], tolerance=0)
def inplace_row_scale():
    x = scattered(100_000)
    scale = np.where(np.arange(100_000) % 3 == 0, -1.0, 1.0)
    return lambda: (sparsefuncs.inplace_row_scale(x, scale), x.data[:1_980_000:99])[1]

@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs_fast.inplace_csr_row_normalize_l1'], tolerance=1e-12)
def inplace_csr_row_normalize_l1():
    x = scattered(100_000)
    return lambda: (sparsefuncs_fast.inplace_csr_row_normalize_l1(x), x.data[:1_980_000:99])[1]

@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs_fast.inplace_csr_row_normalize_l2'], tolerance=1e-12)
def inplace_csr_row_normalize_l2():
    x = scattered(100_000)
    return lambda: (sparsefuncs_fast.inplace_csr_row_normalize_l2(x), x.data[:1_980_000:99])[1]

@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs.inplace_swap_row'], tolerance=0)
def inplace_swap_row():
    x = scattered(100_000)
    return lambda: (sparsefuncs.inplace_swap_row(x, 7, 99_000), x.data[:1_980_000:99])[1]

@case("100000 rows with 20 values each, 1000 columns", features=['utils.sparsefuncs.inplace_swap_column'], tolerance=0)
def inplace_swap_column():
    x = scattered(100_000)
    return lambda: (sparsefuncs.inplace_swap_column(x, 7, 900), x.indices[:1_980_000:99])[1]

@case("100000 rows with 20 values each, 1000 columns, times 20 columns", features=['utils.extmath.safe_sparse_dot'], tolerance=1e-12)
def safe_sparse_dot():
    x = scattered(100_000)
    b = np.random.RandomState(1).random_sample((1000, 20))
    return lambda: extmath.safe_sparse_dot(x, b)

@case("10000 nodes with 3 steps out of each", features=['utils.graph.single_source_shortest_path_length'], tolerance=0)
def single_source_shortest_path_length():
    k = np.arange(30_000)
    g = sparse.csr_matrix((np.ones(30_000), (k // 3, (k // 3 * (k % 3 + 2) + 1) % 10_000)), shape=(10_000, 10_000))
    return lambda: (lambda d: np.array([float(d.get(i, 0)) for i in range(10_000)]))(graph.single_source_shortest_path_length(g, 0))

from scipy import sparse

@case("A million rows, of which 40% stay", features=['utils.safe_mask'], tolerance=1e-12)
def safe_mask():
    mask = np.random.RandomState(0).random_sample(1_000_000) < 0.4; x = sparse.csr_array((1_000_000, 1))
    return lambda: utils.safe_mask(x, mask)

@case("50000 of 100000 rows, 10 columns, in random order", features=['utils.safe_indexing'], tolerance=1e-12)
def safe_indexing():
    r = np.random.RandomState(0); x = r.standard_normal((100_000, 10)); rows = r.randint(0, 100_000, 50_000)
    return lambda: utils._indexing._safe_indexing(x, rows)

@case("1000 generators from a seed, one number of each", features=['utils.check_random_state'], tolerance=1e-12)
def check_random_state():
    seeds = 1000
    return lambda: [utils.check_random_state(s).random_sample() for s in range(seeds)]

@case("1000 calls of a scaler that never learned", features=['exceptions.NotFittedError'], tolerance=1e-12)
def NotFittedError():
    from sklearn import exceptions, preprocessing
    x = np.ones((1, 1)); m = preprocessing.StandardScaler()
    def failures():
        count = 0
        for _ in range(1000):
            try:
                m.transform(x)
            except exceptions.NotFittedError:
                count += 1
        return [count]
    return failures
