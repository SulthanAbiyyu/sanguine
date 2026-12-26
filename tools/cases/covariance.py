import numpy as np
from sklearn import covariance

from cases import case


def mixed(rows, cols):
    x = np.random.RandomState(0).standard_normal((rows, cols))
    for j in range(cols - 1):
        x[:, j] = x[:, j] * (1.0 + j % 7) + x[:, j + 1]
    return x


@case("20000 rows, 60 columns", features=['covariance.empirical_covariance'], tolerance=1e-9)
def empirical_covariance():
    x = mixed(20_000, 60)
    return lambda: covariance.empirical_covariance(x)

@case("20000 rows, 60 columns, with distances of all rows", features=['covariance.EmpiricalCovariance'], tolerance=1e-9)
def EmpiricalCovariance():
    x = mixed(20_000, 60)
    return lambda: covariance.EmpiricalCovariance().fit(x).mahalanobis(x)

@case("1000 columns", features=['covariance.shrunk_covariance'], tolerance=1e-12)
def shrunk_covariance():
    a = np.random.RandomState(0).standard_normal((1000, 1000))
    return lambda: covariance.shrunk_covariance(a, 0.1)

@case("20000 rows, 60 columns, with the precision", features=['covariance.ShrunkCovariance'], tolerance=1e-9)
def ShrunkCovariance():
    x = mixed(20_000, 60)
    return lambda: covariance.ShrunkCovariance().fit(x).precision_

@case("20000 rows, 60 columns", features=['covariance.ledoit_wolf_shrinkage'], tolerance=1e-9)
def ledoit_wolf_shrinkage():
    x = mixed(20_000, 60)
    return lambda: [covariance.ledoit_wolf_shrinkage(x)]

@case("20000 rows, 60 columns, with the precision", features=['covariance.LedoitWolf'], tolerance=1e-9)
def LedoitWolf():
    x = mixed(20_000, 60)
    return lambda: covariance.LedoitWolf().fit(x).precision_

@case("20000 rows, 60 columns", features=['covariance.ledoit_wolf'], tolerance=1e-9)
def ledoit_wolf():
    x = mixed(20_000, 60)
    return lambda: covariance.ledoit_wolf(x)[0]

@case("20000 rows, 60 columns, with the precision", features=['covariance.OAS'], tolerance=1e-9)
def OAS_estimator():
    x = mixed(20_000, 60)
    return lambda: covariance.OAS().fit(x).precision_

@case("20000 rows, 60 columns", features=['covariance.oas'], tolerance=1e-9)
def oas():
    x = mixed(20_000, 60)
    return lambda: covariance.oas(x)[0]
