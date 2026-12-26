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
