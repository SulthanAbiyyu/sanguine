import numpy as np
from sklearn import calibration
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

from cases import case
from cases.multiclass import camps

@case("1000000 rows, 20 bins", features=['calibration.calibration_curve'], tolerance=1e-9)
def calibration_curve():
    r = np.random.RandomState(0)
    t = r.random_sample(1_000_000)
    y = (r.random_sample(1_000_000) < t).astype(float)
    return lambda: np.concatenate(calibration.calibration_curve(y, t, n_bins=20, strategy='uniform'))

@case("20000 rows, 20 columns, 2 classes, LogisticRegression, 5 splits", features=['calibration.CalibratedClassifierCV'], tolerance=1e-5)
def CalibratedClassifierCV():
    x, y = camps(20_000, 20, 2)
    return lambda: calibration.CalibratedClassifierCV(LogisticRegression(tol=1e-8, max_iter=1000), cv=StratifiedKFold(5)).fit(x, y).predict_proba(x)

@case("1000000 rows, 20 bins; no drawing on either side", features=['calibration.CalibrationDisplay'], tolerance=1e-9)
def CalibrationDisplay():
    r = np.random.RandomState(0); t = r.random_sample(1_000_000)
    y = (r.random_sample(1_000_000) < t).astype(float)
    def display():
        d = calibration.CalibrationDisplay(*calibration.calibration_curve(y, t, n_bins=20, strategy='uniform'), t)
        return np.concatenate([d.prob_true, d.prob_pred])
    return display
