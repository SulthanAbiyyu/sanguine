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

def chained(rows, cols):
    x = np.random.RandomState(0).standard_normal((rows, cols))
    for j in range(1, cols):
        x[:, j] = 0.8 * x[:, j] + 0.6 * x[:, j - 1]
    return x
@case("1000 rows, 100 columns in a chain, alpha 0.05, gap below 1e-8", features=['covariance.GraphicalLasso'], tolerance=1e-5)
def GraphicalLasso():
    x = chained(1000, 100)
    return lambda: covariance.GraphicalLasso(0.05,tol=1e-8,enet_tol=1e-10,max_iter=1000).fit(x).precision_

@case("covariance of 100 columns in a chain, alpha 0.05, gap below 1e-8", features=['covariance.graphical_lasso'], tolerance=1e-5)
def graphical_lasso():
    a = covariance.empirical_covariance(chained(1000, 100))
    return lambda: covariance.graphical_lasso(a, 0.05,tol=1e-8,enet_tol=1e-10,max_iter=1000)[1]

@case("500 rows, 30 columns in a chain, 4 times 4 penalties, 5 folds, gap below 1e-8", features=['covariance.GraphicalLassoCV'], tolerance=1e-5)
def GraphicalLassoCV():
    x = chained(500, 30)
    return lambda: covariance.GraphicalLassoCV(tol=1e-8,enet_tol=1e-10,max_iter=1000).fit(x).precision_

def spoiled(rows, cols):
    x = chained(rows, cols)
    x[: rows // 10 * 10 : 10] = 3.0 * x[: rows // 10 * 10 : 10] + 8.0
    return x
@case("2000 rows, 10 columns, a tenth of the rows far away", features=['covariance.MinCovDet'], tolerance=1e-6)
def MinCovDet():
    x = spoiled(2000, 10)
    return lambda: covariance.MinCovDet(random_state=0).fit(x).dist_

@case("400 rows, 10 columns, a tenth of the rows far away", features=['covariance.EllipticEnvelope'], tolerance=1e-6)
def EllipticEnvelope():
    x = spoiled(400, 10)
    return lambda: covariance.EllipticEnvelope(random_state=0).fit(x).decision_function(x)

@case("1000 rows, 100 columns in a chain, alpha 0.2, by least angles, gap below 1e-8", features=['covariance.GraphicalLasso'], tolerance=1e-5)
def angles_GraphicalLasso():
    x = chained(1000, 100)
    return lambda: covariance.GraphicalLasso(0.2, mode="lars", tol=1e-8).fit(x).precision_
