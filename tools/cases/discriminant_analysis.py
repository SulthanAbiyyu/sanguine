import numpy as np
from sklearn import discriminant_analysis

from cases import case


def grouped(rows, cols):
    r = np.random.RandomState(0)
    x = r.standard_normal((rows, cols))
    x += r.standard_normal((5, cols))[np.arange(rows) % 5]
    for j in range(1, cols):
        x[:, j] += 0.3 * x[:, j - 1]
    return x, np.arange(rows) % 5.0


@case("20000 rows, 40 columns, 5 classes, fit and chances", features=['discriminant_analysis.LinearDiscriminantAnalysis'], tolerance=1e-8)
def LinearDiscriminantAnalysis():
    x, y = grouped(20_000, 40)
    return lambda: discriminant_analysis.LinearDiscriminantAnalysis().fit(x, y).predict_proba(x)

@case("20000 rows, 40 columns, 5 classes, fit and chances", features=['discriminant_analysis.QuadraticDiscriminantAnalysis'], tolerance=1e-8)
def QuadraticDiscriminantAnalysis():
    x, y = grouped(20_000, 40)
    return lambda: discriminant_analysis.QuadraticDiscriminantAnalysis().fit(x, y).predict_proba(x)
