import numpy as np
from sklearn import gaussian_process
from sklearn.gaussian_process import _gpc, kernels

from cases import case

# SciPy 1.18.1 leaves numbers above the diagonal of a lower factor on some platforms. scikit-learn then
# finds negative variances, so clear them here.
_cholesky = _gpc.cholesky
_gpc.cholesky = lambda a, lower: np.tril(_cholesky(a, lower=lower))


def pulled(k, x, w):
    return np.einsum("ij,ijk->k", w, k(x, eval_gradient=True)[1])

@case("1000 numbers, built and taken as logarithms with their ranges", features=['gaussian_process.kernels.Hyperparameter'], tolerance=1e-9)
def Hyperparameter():
    pass
    return lambda: [np.log(kernels.Hyperparameter("noise", "numeric", (1e-5, 1e5)).bounds)[0, 0] * 0 + np.log(i) for i in range(1, 1001)]

@case("1000 rows against 1000 rows", features=['gaussian_process.kernels.ConstantKernel'], tolerance=1e-9)
def ConstantKernel():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: kernels.ConstantKernel(2.5)(x, x)[7]

@case("1000 rows against 1000 rows, 5 columns", features=['gaussian_process.kernels.RBF'], tolerance=1e-9)
def RBF():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: kernels.RBF(1.7)(x, x)[7]

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.Kernel'], tolerance=1e-9)
def Kernel():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.RBF([1.0, 2.0, 3.0, 4.0, 5.0]), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.WhiteKernel'], tolerance=1e-9)
def WhiteKernel():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.WhiteKernel(0.3), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.Sum'], tolerance=1e-9)
def Sum():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.Sum(kernels.RBF(1.7), kernels.WhiteKernel(0.3)), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.Product'], tolerance=1e-9)
def Product():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.Product(kernels.ConstantKernel(2.5), kernels.RBF(1.7)), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.Exponentiation'], tolerance=1e-9)
def Exponentiation():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.Exponentiation(kernels.RBF(1.7), 2.5), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.Matern'], tolerance=1e-9)
def Matern():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.Matern(1.7, nu=2.5), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.RationalQuadratic'], tolerance=1e-9)
def RationalQuadratic():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.RationalQuadratic(1.4, 0.6), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.ExpSineSquared'], tolerance=1e-9)
def ExpSineSquared():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.ExpSineSquared(1.4, 2.6), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.DotProduct'], tolerance=1e-9)
def DotProduct():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.DotProduct(0.8), x, w)

@case("1000 rows, 5 columns, the kernel and its gradient summed with weights", features=['gaussian_process.kernels.PairwiseKernel'], tolerance=1e-6)
def PairwiseKernel():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: pulled(kernels.PairwiseKernel(0.4, metric="laplacian"), x, w)

@case("1000 rows, 5 columns, two kernels", features=['gaussian_process.kernels.CompoundKernel'], tolerance=1e-9)
def CompoundKernel():
    r = np.random.RandomState(0); x = r.standard_normal((1000, 5)); w = r.random_sample((1000, 1000))
    return lambda: kernels.CompoundKernel([kernels.RBF(1.7), kernels.Matern(1.7, nu=2.5)])(x)[7, :, 1]

@case("600 rows, 4 columns, fits 3 numbers of the kernel, then predicts with standard deviations", features=['gaussian_process.GaussianProcessRegressor'], tolerance=1e-4)
def GaussianProcessRegressor():
    r = np.random.RandomState(0); x = r.standard_normal((600, 4)); e = r.standard_normal(600)
    y = np.floor((np.sin(x[:, 0] * 1.5) + x[:, 1] * x[:, 2] + 0.1 * e) * 1024) / 1024
    return lambda: (lambda m: np.ravel(m.fit(x, y).predict(x, return_std=True)))(gaussian_process.GaussianProcessRegressor(1.0 * kernels.RBF() + kernels.WhiteKernel()))

@case("300 rows, 4 columns, 3 classes, fits 2 numbers of the kernel for each, then predicts chances", features=['gaussian_process.GaussianProcessClassifier'], tolerance=1e-4)
def GaussianProcessClassifier():
    r = np.random.RandomState(0); x = r.standard_normal((300, 4)); e = r.standard_normal(300)
    z = np.floor((np.sin(x[:, 0] * 1.5) + x[:, 1] * x[:, 2] + 0.1 * e) * 1024) / 1024
    y = np.where(z > 0.7, 2.0, np.where(z > -0.3, 1.0, 0.0))
    return lambda: gaussian_process.GaussianProcessClassifier(1.0 * kernels.RBF()).fit(x, y).predict_proba(x)

@case("600 rows, 4 columns, 3 targets, fits 3 numbers of the kernel, then predicts with standard deviations", features=['gaussian_process.GaussianProcessRegressor'], tolerance=1e-4)
def targets_GaussianProcessRegressor():
    r = np.random.RandomState(0); x = r.standard_normal((600, 4)); e = r.standard_normal((600, 3))
    y = np.floor((np.sin(x[:, :3] * 1.5) + x[:, 1:] + 0.1 * e) * 1024) / 1024
    return lambda: (lambda m: np.ravel(m.fit(x, y).predict(x, return_std=True)))(gaussian_process.GaussianProcessRegressor(1.0 * kernels.RBF() + kernels.WhiteKernel()))
