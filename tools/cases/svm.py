import numpy as np
from sklearn import svm

from cases import case

@case("4000 rows, 10 columns, three classes", features=['svm.SVC'], tolerance=0.0)
def SVC():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 10)); e = r.standard_normal(4000)
    y = np.where(x[:, 0] * x[:, 1] + x[:, 2] + 0.5 * e > 0.7, 2.0, np.where(x[:, 3] + 0.5 * e > 0, 1.0, 0.0))
    return lambda: svm.SVC().fit(x, y).predict(x)

@case("4000 rows, 10 columns, three classes", features=['svm.NuSVC'], tolerance=0.0)
def NuSVC():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 10)); e = r.standard_normal(4000)
    y = np.where(x[:, 0] * x[:, 1] + x[:, 2] + 0.5 * e > 0.7, 2.0, np.where(x[:, 3] + 0.5 * e > 0, 1.0, 0.0))
    return lambda: svm.NuSVC().fit(x, y).predict(x)

@case("4000 rows, 10 columns", features=['svm.SVR'], tolerance=1e-2)
def SVR():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 10)); e = r.standard_normal(4000)
    y = np.floor((np.sin(x[:, 0] * 1.5) + x[:, 1] * x[:, 2] + 0.2 * e) * 1024) / 1024
    return lambda: svm.SVR().fit(x, y).predict(x)

@case("4000 rows, 10 columns", features=['svm.NuSVR'], tolerance=1e-2)
def NuSVR():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 10)); e = r.standard_normal(4000)
    y = np.floor((np.sin(x[:, 0] * 1.5) + x[:, 1] * x[:, 2] + 0.2 * e) * 1024) / 1024
    return lambda: svm.NuSVR().fit(x, y).predict(x)

@case("4000 rows, 10 columns", features=['svm.OneClassSVM'], tolerance=1e-2)
def OneClassSVM():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 10))
    return lambda: svm.OneClassSVM(nu=0.1).fit(x).score_samples(x)

@case("20000 rows, 50 columns, three classes", features=['svm.LinearSVC'], tolerance=1e-5)
def LinearSVC():
    r = np.random.RandomState(0); x = r.standard_normal((20000, 50)); e = r.standard_normal(20000)
    y = np.where(x[:, 0] + x[:, 1] + 0.5 * e > 0.7, 2.0, np.where(x[:, 3] + 0.5 * e > 0, 1.0, 0.0))
    return lambda: svm.LinearSVC().fit(x, y).coef_

@case("20000 rows, 50 columns", features=['svm.LinearSVR'], tolerance=1e-6)
def LinearSVR():
    r = np.random.RandomState(0); x = r.standard_normal((20000, 50)); e = r.standard_normal(20000)
    y = np.floor((x[:, 0] - 2 * x[:, 1] + 0.5 * x[:, 2] + 0.3 * e) * 1024) / 1024
    return lambda: svm.LinearSVR(random_state=1).fit(x, y).coef_

@case("20000 rows, 50 columns, three classes", features=['svm.l1_min_c'], tolerance=1e-12)
def l1_min_c():
    r = np.random.RandomState(0); x = r.standard_normal((20000, 50)); e = r.standard_normal(20000)
    y = np.where(x[:, 0] + 0.5 * e > 0.7, 2.0, np.where(x[:, 3] > 0, 1.0, 0.0))
    return lambda: [svm.l1_min_c(x, y)]

@case("4000 rows, 10 columns, three classes, a kernel of the caller", features=['svm.SVC'], tolerance=0.0)
def own_SVC():
    r = np.random.RandomState(0); x = r.standard_normal((4000, 10)); e = r.standard_normal(4000)
    y = np.where(x[:, 0] * x[:, 1] + x[:, 2] + 0.5 * e > 0.7, 2.0, np.where(x[:, 3] + 0.5 * e > 0, 1.0, 0.0))
    fading = lambda a, b: 1 / (1 + 0.1 * ((a * a).sum(1)[:, None] + (b * b).sum(1) - 2 * a @ b.T))
    return lambda: svm.SVC(kernel=fading).fit(x, y).predict(x)
