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
