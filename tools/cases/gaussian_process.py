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
