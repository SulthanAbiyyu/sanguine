from sklearn import kernel_ridge

from cases import case
from cases.linear_model import regression

@case("1000 rows, 10 columns, RBF kernel", features=['kernel_ridge.KernelRidge'], tolerance=1e-9)
def KernelRidge():
    x, y = regression(1_000, 10)
    return lambda: kernel_ridge.KernelRidge(kernel="rbf").fit(x, y).predict(x)
