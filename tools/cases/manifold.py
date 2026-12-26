import numpy as np
from sklearn import manifold, metrics

from cases import case

@case("A full graph of 2000 rows, 4 columns", features=['manifold.spectral_embedding'], tolerance=1e-6)
def spectral_embedding():
    x = np.random.RandomState(0).random_sample((2000, 3))
    graph = metrics.pairwise.rbf_kernel(x, gamma=2.0)
    return lambda: manifold.spectral_embedding(graph, n_components=4, random_state=0)

@case("5000 rows, 3 columns, 20 neighbours", features=['manifold.SpectralEmbedding'], tolerance=1e-6)
def SpectralEmbedding():
    x = np.random.RandomState(0).random_sample((5000, 3))
    return lambda: manifold.SpectralEmbedding(3, n_neighbors=20, random_state=0).fit(x).embedding_

import numpy as np
from sklearn import manifold

from cases import case

@case("1000 rows on a rolled up strip", features=['manifold.ClassicalMDS'], tolerance=1e-8)
def ClassicalMDS():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=1000)); z = 21 * r.uniform(size=1000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: manifold.ClassicalMDS().fit(x).embedding_

@case("1000 rows on a rolled up strip", features=['manifold.smacof'], tolerance=1e-6)
def smacof():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=1000)); z = 21 * r.uniform(size=1000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: [manifold.smacof(metrics.euclidean_distances(x), init=x[:, :2], max_iter=50, eps=0)[1]]

@case("1000 rows on a rolled up strip", features=['manifold.MDS'], tolerance=1e-5)
def MDS():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=1000)); z = 21 * r.uniform(size=1000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: [manifold.MDS(n_init=1).fit(x).stress_]

@case("1000 rows on a rolled up strip", features=['manifold.Isomap'], tolerance=1e-6)
def Isomap():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=1000)); z = 21 * r.uniform(size=1000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: manifold.Isomap(n_neighbors=8).fit(x).embedding_

@case("1000 rows on a rolled up strip", features=['manifold.locally_linear_embedding'], tolerance=1e-4)
def locally_linear_embedding():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=1000)); z = 21 * r.uniform(size=1000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: [manifold.locally_linear_embedding(x, n_neighbors=10, n_components=2, eigen_solver='arpack', tol=1e-10)[1]]

@case("1000 rows on a rolled up strip", features=['manifold.LocallyLinearEmbedding'], tolerance=1e-4)
def LocallyLinearEmbedding():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=1000)); z = 21 * r.uniform(size=1000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: [manifold.LocallyLinearEmbedding(n_neighbors=12, method='modified', tol=1e-10).fit(x).reconstruction_error_]

@case("3000 rows on a rolled up strip", features=['manifold.trustworthiness'], tolerance=1e-12)
def trustworthiness():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=3000)); z = 21 * r.uniform(size=3000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: [manifold.trustworthiness(x, x[:, :2])]

@case("2000 rows on a rolled up strip", features=['manifold.TSNE'], tolerance=5e-3)
def TSNE():
    r = np.random.RandomState(0); t = 4.7 * (1 + 2 * r.uniform(size=2000)); z = 21 * r.uniform(size=2000)
    x = np.c_[t * np.cos(t), z, t * np.sin(t)]
    return lambda: [manifold.trustworthiness(x, manifold.TSNE(random_state=0).fit_transform(x))]
