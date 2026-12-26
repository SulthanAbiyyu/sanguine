import numpy as np
from sklearn import kernel_approximation

from cases import case

@case("20000 rows, 20 columns, 300 rows picked", features=['kernel_approximation.Nystroem'], tolerance=1e-7)
def Nystroem():
    x = np.random.RandomState(0).standard_normal((20000, 20))
    return lambda: kernel_approximation.Nystroem(n_components=300, random_state=0).fit(x).transform(x)

@case("20000 rows, 50 columns to 200", features=['kernel_approximation.RBFSampler'], tolerance=1e-9)
def RBFSampler():
    x = np.random.RandomState(0).standard_normal((20000, 50))
    return lambda: kernel_approximation.RBFSampler(gamma=0.02, n_components=200, random_state=0).fit(x).transform(x)

@case("20000 rows, 50 columns to 200", features=['kernel_approximation.SkewedChi2Sampler'], tolerance=1e-9)
def SkewedChi2Sampler():
    x = np.random.RandomState(0).standard_normal((20000, 50))
    x = np.abs(x)
    return lambda: kernel_approximation.SkewedChi2Sampler(n_components=200, random_state=0).fit(x).transform(x)

@case("20000 rows, 50 columns to 150", features=['kernel_approximation.AdditiveChi2Sampler'], tolerance=1e-9)
def AdditiveChi2Sampler():
    x = np.random.RandomState(0).standard_normal((20000, 50))
    x = np.abs(x)
    return lambda: kernel_approximation.AdditiveChi2Sampler().fit(x).transform(x)

@case("5000 rows, 300 columns to 500, degree 2", features=['kernel_approximation.PolynomialCountSketch'], tolerance=1e-9)
def PolynomialCountSketch():
    x = np.random.RandomState(0).standard_normal((5000, 300))
    return lambda: kernel_approximation.PolynomialCountSketch(n_components=500, gamma=0.01, coef0=1.0, random_state=0).fit(x).transform(x)
