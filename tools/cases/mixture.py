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
