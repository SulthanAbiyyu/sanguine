import numpy as np
from sklearn import decomposition

from cases import case


def driven(rows, cols):
    r = np.random.RandomState(0)
    hidden = r.standard_normal((rows, 5))
    ways = r.standard_normal((5, cols))
    x = r.standard_normal((rows, cols))
    for h in range(5):
        x += np.outer(hidden[:, h] * (h + 1), ways[h])
    return x


def signals(rows, cols):
    r = np.random.RandomState(0)
    source = r.standard_normal((rows, cols)) ** 3
    return source @ r.standard_normal((cols, cols))


@case("20000 rows, 60 columns, 5 directions, fit and transform", features=['decomposition.PCA'], tolerance=1e-8)
def PCA_few():
    x = driven(20_000, 60)
    return lambda: decomposition.PCA(5).fit(x).transform(x)

@case("5000 rows, 200 columns, 5 vectors", features=['decomposition.TruncatedSVD'], tolerance=1e-6)
def TruncatedSVD():
    x = driven(5_000, 200)
    return lambda: decomposition.TruncatedSVD(5, random_state=0).fit_transform(x)

@case("20000 rows, 60 columns, 5 directions, fit and transform", features=['decomposition.IncrementalPCA'], tolerance=1e-8)
def IncrementalPCA():
    x = driven(20_000, 60)
    return lambda: decomposition.IncrementalPCA(5).fit(x).transform(x)

@case("1500 rows, 10 columns, 5 directions", features=['decomposition.KernelPCA'], tolerance=1e-6)
def KernelPCA():
    x = driven(1_500, 10)
    return lambda: decomposition.KernelPCA(5, kernel='rbf', gamma=0.01, random_state=0).fit_transform(x)

@case("5000 rows, 40 columns, 5 factors, with the likelihood of all rows", features=['decomposition.FactorAnalysis'], tolerance=1e-6)
def FactorAnalysis():
    x = driven(5_000, 40)
    return lambda: decomposition.FactorAnalysis(5, svd_method='lapack').fit(x).score_samples(x)

@case("20000 rows, 10 signals", features=['decomposition.FastICA'], tolerance=1e-6)
def FastICA_model():
    x = signals(20_000, 10)
    return lambda: decomposition.FastICA(fun='exp', random_state=0).fit_transform(x)

@case("20000 rows, 10 signals", features=['decomposition.fastica'], tolerance=1e-6)
def fastica():
    x = signals(20_000, 10)
    return lambda: decomposition.fastica(x, random_state=0)[2]

def topics(rows, cols):
    r = np.random.RandomState(0)
    w, h, noise = r.random_sample((rows, 10)), r.random_sample((10, cols)), r.random_sample((rows, cols))
    return (w * w) @ h + 0.5 * noise
@case("5000 rows, 200 columns, 10 parts, up to 50 rounds", features=['decomposition.NMF'], tolerance=1e-6)
def NMF():
    x = topics(5_000, 200)
    return lambda: (lambda m: (lambda w: [m.reconstruction_err_, w.sum()])(m.fit_transform(x)))(decomposition.NMF(10, max_iter=50, random_state=0))

@case("5000 rows, 200 columns, 10 given parts, up to 50 rounds", features=['decomposition.NMF'], tolerance=1e-6)
def given_NMF():
    x = topics(5_000, 200)
    w, h = np.random.RandomState(1).random_sample((5_000, 10)), np.random.RandomState(2).random_sample((10, 200))
    return lambda: (lambda m: (lambda w: [m.reconstruction_err_, w.sum()])(m.fit_transform(x, W=w.copy(), H=h.copy())))(decomposition.NMF(10, init="custom", max_iter=50, random_state=0))

@case("2000 rows, 200 columns, 10 parts, Kullback-Leibler, up to 50 rounds", features=['decomposition.non_negative_factorization'], tolerance=1e-6)
def non_negative_factorization():
    x = topics(2_000, 200)
    return lambda: (lambda f: [f[0].sum(), f[1].sum()])(decomposition.non_negative_factorization(x, n_components=10, max_iter=50, solver="mu", beta_loss=1, random_state=0))

@case("10000 rows, 200 columns, 10 parts, up to 10 rounds", features=['decomposition.MiniBatchNMF'], tolerance=1e-6)
def MiniBatchNMF():
    x = topics(10_000, 200)
    return lambda: (lambda m: (lambda w: [m.reconstruction_err_, w.sum()])(m.fit_transform(x)))(decomposition.MiniBatchNMF(10, max_iter=10, random_state=0))

def worded(rows, cols, count):
    r = np.random.RandomState(0)
    words = r.standard_normal((count, cols))
    words /= np.sqrt((words**2).sum(axis=1))[:, None]
    code = r.standard_normal((rows, count))
    code[r.random_sample((rows, count)) >= 0.1] = 0
    return code @ words + 0.02 * r.standard_normal((rows, cols)), words
@case("2000 rows, 64 columns, 50 words, lasso by angles", features=['decomposition.sparse_encode'], tolerance=1e-8)
def sparse_encode():
    x, words = worded(2_000, 64, 50)
    return lambda: decomposition.sparse_encode(x, words, algorithm="lasso_lars", alpha=0.1)

@case("5000 rows, 64 columns, 50 words, matching pursuit", features=['decomposition.SparseCoder'], tolerance=1e-8)
def SparseCoder():
    x, words = worded(5_000, 64, 50)
    return lambda: decomposition.SparseCoder(words).transform(x)

@case("1000 rows, 64 columns, 20 words, 10 rounds", features=['decomposition.DictionaryLearning'], tolerance=1e-6)
def DictionaryLearning():
    x, _ = worded(1_000, 64, 20)
    return lambda: decomposition.DictionaryLearning(20, alpha=0.1, max_iter=10, random_state=0).fit(x).components_

@case("1000 rows, 64 columns, 20 given words, lasso by descent, 10 rounds", features=['decomposition.DictionaryLearning'], tolerance=1e-6)
def given_DictionaryLearning():
    x, words = worded(1_000, 64, 20)
    code = np.random.RandomState(1).standard_normal((1_000, 20))
    return lambda: decomposition.DictionaryLearning(20, alpha=0.1, max_iter=10, fit_algorithm="cd", dict_init=words.copy(), code_init=code.copy(), random_state=0).fit(x).components_

@case("300 rows, 20 columns, 5 words, up to 100 rounds", features=['decomposition.dict_learning'], tolerance=1e-4)
def dict_learning():
    x, _ = worded(300, 20, 5)
    return lambda: decomposition.dict_learning(x, 5, alpha=0.5, random_state=0)[1]

@case("5000 rows, 64 columns, 20 words, up to 5 rounds", features=['decomposition.MiniBatchDictionaryLearning'], tolerance=1e-6)
def MiniBatchDictionaryLearning():
    x, _ = worded(5_000, 64, 20)
    return lambda: decomposition.MiniBatchDictionaryLearning(20, alpha=0.1, max_iter=5, random_state=0).fit(x).components_

@case("2000 rows, 30 columns, 10 words, up to 100 rounds", features=['decomposition.dict_learning_online'], tolerance=1e-5)
def dict_learning_online():
    x, _ = worded(2_000, 30, 10)
    return lambda: decomposition.dict_learning_online(x, 10, alpha=0.1, random_state=0)[1]

@case("500 rows, 100 columns, 5 directions, up to 20 rounds", features=['decomposition.SparsePCA'], tolerance=1e-6)
def SparsePCA():
    x = driven(500, 100)
    return lambda: decomposition.SparsePCA(5, max_iter=20, random_state=0).fit(x).components_

@case("500 rows, 300 columns, 5 directions, up to 10 rounds", features=['decomposition.MiniBatchSparsePCA'], tolerance=1e-6)
def MiniBatchSparsePCA():
    x = driven(500, 300)
    return lambda: decomposition.MiniBatchSparsePCA(5, max_iter=10, random_state=0).fit(x).components_

from scipy import sparse  # noqa: E402


def word_table(rows):
    u = np.random.RandomState(0).random_sample((rows, 1000))
    often = np.where(np.arange(1000) // 100 == np.arange(rows)[:, None] % 10, 0.33, 0.03)
    return sparse.csr_matrix(np.where(u < often, 1 + np.floor(3 * u / often), 0))
@case("2000 texts of about 60 different words out of 1000, 10 topics", features=['decomposition.LatentDirichletAllocation'], tolerance=1e-6)
def LatentDirichletAllocation():
    x = word_table(2_000)
    return lambda: decomposition.LatentDirichletAllocation(random_state=0).fit(x).components_
