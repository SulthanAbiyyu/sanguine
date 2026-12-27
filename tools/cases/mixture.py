import numpy as np
from sklearn import mixture

from cases import case


def clouds(rows, cols):
    r = np.random.RandomState(0)
    x = r.standard_normal((rows, cols)) * (1.0 + (np.arange(rows) % 4) / 4.0)[:, None]
    x += 2.0 * r.standard_normal((4, cols))[np.arange(rows) % 4]
    for j in range(1, cols):
        x[:, j] += 0.3 * x[:, j - 1]
    return x


@case("10000 rows, 10 columns, 4 clouds with own covariances, fit and score", features=['mixture.GaussianMixture'], tolerance=1e-6)
def GaussianMixture():
    x = clouds(10_000, 10)
    return lambda: mixture.GaussianMixture(4, random_state=0).fit(x).score_samples(x)

@case("10000 rows, 10 columns, at most 4 clouds and 20 rounds, fit and score", features=['mixture.BayesianGaussianMixture'], tolerance=1e-6)
def BayesianGaussianMixture():
    x = clouds(10_000, 10)
    return lambda: mixture.BayesianGaussianMixture(n_components=4, max_iter=20, random_state=0).fit(x).score_samples(x)

@case("10000 rows, 10 columns, 4 clouds from given weights, means and precisions, 20 rounds, fit and score", features=['mixture.GaussianMixture'], tolerance=1e-6)
def given_GaussianMixture():
    x = clouds(10_000, 10)
    start = dict(weights_init=np.full(4, 0.25), means_init=x[:4], precisions_init=np.stack([np.eye(10)] * 4))
    return lambda: mixture.GaussianMixture(4, max_iter=20, random_state=0, **start).fit(x).score_samples(x)
