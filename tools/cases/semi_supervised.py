import numpy as np
from sklearn import semi_supervised
from sklearn.linear_model import LogisticRegression

from cases import case
from cases.multiclass import camps

@case("3000 rows, 5 columns, 3 classes, a fifth labeled", features=['semi_supervised.LabelPropagation'], tolerance=1e-6)
def LabelPropagation():
    x, y = camps(3000, 5, 3)
    y[np.arange(3000) % 5 != 0] = -1
    return lambda: semi_supervised.LabelPropagation(gamma=0.5).fit(x, y).label_distributions_

@case("3000 rows, 5 columns, 3 classes, a fifth labeled", features=['semi_supervised.LabelSpreading'], tolerance=1e-6)
def LabelSpreading():
    x, y = camps(3000, 5, 3)
    y[np.arange(3000) % 5 != 0] = -1
    return lambda: semi_supervised.LabelSpreading(gamma=0.5).fit(x, y).label_distributions_
