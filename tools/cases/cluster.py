import numpy as np
from sklearn import cluster

from cases import case


def clumps(rows, cols, count):
    i, j = np.arange(rows)[:, None], np.arange(cols)
    return np.random.RandomState(0).standard_normal((rows, cols)) + 3.0 * ((i % count) * (j + 1) % count)


@case("100000 rows, 20 columns, 20 centres", features=['cluster.kmeans_plusplus'], tolerance=1e-12)
def kmeans_plusplus():
    x = clumps(100_000, 20, 8)
    return lambda: cluster.kmeans_plusplus(x, 20, random_state=0)[1]

@case("100000 rows, 20 columns, 8 clusters", features=['cluster.KMeans'], tolerance=1e-9)
def KMeans():
    x = clumps(100_000, 20, 8)
    return lambda: (lambda m: [m.inertia_, m.n_iter_])(cluster.KMeans(8, random_state=0).fit(x))

@case("50000 rows, 20 columns, 100 clusters, against algorithm elkan", features=['cluster.KMeans'], tolerance=1e-9)
def many_KMeans():
    x = clumps(50_000, 20, 30)
    return lambda: (lambda m: [m.inertia_, m.n_iter_])(cluster.KMeans(100, algorithm="elkan", random_state=0).fit(x))

@case("100000 rows, 20 columns, 8 clusters", features=['cluster.k_means'], tolerance=1e-9)
def k_means():
    x = clumps(100_000, 20, 8)
    return lambda: cluster.k_means(x, 8, random_state=0)[0]

@case("100000 rows, 20 columns, 8 clusters", features=['cluster.MiniBatchKMeans'], tolerance=1e-9)
def MiniBatchKMeans():
    x = clumps(100_000, 20, 8)
    return lambda: (lambda m: [m.inertia_, m.n_steps_])(cluster.MiniBatchKMeans(8, random_state=0).fit(x))

@case("100000 rows, 20 columns, 8 clusters", features=['cluster.BisectingKMeans'], tolerance=1e-9)
def BisectingKMeans():
    x = clumps(100_000, 20, 8)
    return lambda: [cluster.BisectingKMeans(8, random_state=0).fit(x).inertia_]

@case("20000 rows, 3 columns, radius 0.4", features=['cluster.DBSCAN'], tolerance=1e-12)
def DBSCAN():
    x = clumps(20_000, 3, 8)
    return lambda: cluster.DBSCAN(eps=0.4).fit(x).labels_

@case("20000 rows, 3 columns, radius 0.4", features=['cluster.dbscan'], tolerance=1e-12)
def dbscan_function():
    x = clumps(20_000, 3, 8)
    return lambda: cluster.dbscan(x, eps=0.4)[1]

@case("3000 rows, 3 columns", features=['cluster.estimate_bandwidth'], tolerance=1e-9)
def estimate_bandwidth():
    x = clumps(3000, 3, 8)
    return lambda: [cluster.estimate_bandwidth(x)]

@case("3000 rows, 3 columns, bandwidth 2", features=['cluster.MeanShift'], tolerance=1e-9)
def MeanShift():
    x = clumps(3000, 3, 8)
    return lambda: cluster.MeanShift(bandwidth=2.0).fit(x).cluster_centers_

@case("3000 rows, 3 columns, bandwidth 2", features=['cluster.mean_shift'], tolerance=1e-12)
def mean_shift():
    x = clumps(3000, 3, 8)
    return lambda: cluster.mean_shift(x, bandwidth=2.0)[1]

@case("1500 rows, 3 columns", features=['cluster.AffinityPropagation'], tolerance=1e-12)
def AffinityPropagation():
    x = clumps(1500, 3, 8)
    return lambda: cluster.AffinityPropagation(random_state=0).fit(x).labels_

@case("1500 rows, Manhattan distance", features=['cluster.affinity_propagation'], tolerance=1e-12)
def affinity_propagation():
    x = clumps(1500, 3, 8)
    s = -np.abs(x[:, None] - x[None]).sum(axis=2)
    return lambda: cluster.affinity_propagation(s, random_state=0)[1]

@case("3000 rows, 10 columns", features=['cluster.ward_tree'], tolerance=1e-9)
def ward_tree():
    x = clumps(3000, 10, 8)
    return lambda: cluster.ward_tree(x, return_distance=True)[4]

@case("3000 rows, 10 columns, average linkage", features=['cluster.AgglomerativeClustering'], tolerance=1e-12)
def AgglomerativeClustering():
    x = clumps(3000, 10, 8)
    return lambda: cluster.AgglomerativeClustering(8, linkage='average').fit(x).labels_

@case("200 rows, 1500 columns to 20", features=['cluster.FeatureAgglomeration'], tolerance=1e-9)
def FeatureAgglomeration():
    x = clumps(200, 1500, 8)
    return lambda: cluster.FeatureAgglomeration(20).fit_transform(x)

@case("20000 rows, 3 columns, threshold 1", features=['cluster.Birch'], tolerance=1e-9)
def Birch():
    x = clumps(20_000, 3, 8)
    return lambda: np.sort(cluster.Birch(threshold=1.0, n_clusters=None).fit(x).subcluster_centers_[:, 0])

@case("3000 rows, 3 columns, Manhattan distance", features=['cluster.compute_optics_graph'], tolerance=1e-12)
def compute_optics_graph():
    x = clumps(3000, 3, 8)
    return lambda: cluster.compute_optics_graph(x, min_samples=5, max_eps=np.inf, metric='manhattan', p=2, metric_params=None, algorithm='auto', leaf_size=30, n_jobs=None)[0]

def made_walk(rows):
    r = np.random.RandomState(0)
    reach, core = r.random_sample(rows), r.random_sample(rows)
    return np.minimum(reach + np.arange(rows) % 1000 * 0.01, 9.0), core, r.permutation(rows)


@case("1000000 rows", features=['cluster.cluster_optics_dbscan'], tolerance=1e-12)
def cluster_optics_dbscan():
    reach, core, order = made_walk(1_000_000)
    return lambda: cluster.cluster_optics_dbscan(reachability=reach, core_distances=core, ordering=order, eps=0.5)

@case("20000 rows", features=['cluster.cluster_optics_xi'], tolerance=1e-12)
def cluster_optics_xi():
    reach, core, order = made_walk(20_000)
    before = np.full(20_000, -1)
    return lambda: cluster.cluster_optics_xi(reachability=reach, predecessor=before, ordering=order, min_samples=5, predecessor_correction=False)[0]

@case("3000 rows, 3 columns, Manhattan distance", features=['cluster.OPTICS'], tolerance=1e-12)
def OPTICS():
    x = clumps(3000, 3, 8)
    return lambda: cluster.OPTICS(metric='manhattan').fit(x).labels_

@case("10000 rows, 5 columns", features=['cluster.HDBSCAN'], tolerance=0)
def HDBSCAN():
    x = clumps(10_000, 5, 8)
    return lambda: cluster.HDBSCAN(copy=True).fit(x).labels_

@case("2000 rows, 3 columns, 5 clusters", features=['cluster.SpectralClustering'], tolerance=0)
def SpectralClustering():
    x = clumps(2000, 3, 5)
    return lambda: cluster.SpectralClustering(5, gamma=0.2, random_state=0).fit(x).labels_

@case("A full graph of 2000 rows, 5 clusters", features=['cluster.spectral_clustering'], tolerance=0)
def spectral_clustering():
    from sklearn import metrics
    x = clumps(2000, 3, 5)
    graph = metrics.pairwise.rbf_kernel(x, gamma=0.2)
    return lambda: cluster.spectral_clustering(graph, n_clusters=5, assign_labels='cluster_qr', random_state=0)

def board(rows, cols):
    noise = np.random.RandomState(0).random_sample((rows, cols))
    return noise + (np.arange(rows)[:, None] % 5 + 1) * (np.arange(cols) % 4 + 1)


@case("2000 rows, 400 columns", features=['cluster.SpectralCoclustering'], tolerance=0)
def SpectralCoclustering():
    x = board(2000, 400)
    return lambda: cluster.SpectralCoclustering(4, random_state=0).fit(x).row_labels_

@case("1000 rows, 200 columns, 5 by 4 clusters", features=['cluster.SpectralBiclustering'], tolerance=0)
def SpectralBiclustering():
    x = board(1000, 200)
    return lambda: cluster.SpectralBiclustering((5, 4), random_state=0).fit(x).row_labels_
