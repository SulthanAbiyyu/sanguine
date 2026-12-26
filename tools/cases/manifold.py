import numpy as np
from sklearn import manifold, metrics

from cases import case

@case("A full graph of 2000 rows, 4 columns", features=['manifold.spectral_embedding'], tolerance=1e-6)
def spectral_embedding():
    x = np.random.RandomState(0).random_sample((2000, 3))
    graph = metrics.pairwise.rbf_kernel(x, gamma=2.0)
    return lambda: manifold.spectral_embedding(graph, n_components=4, random_state=0)
