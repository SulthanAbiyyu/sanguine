import numpy as np
from sklearn import inspection, tree

from cases import case

@case("A tree with 6 levels, 5000 rows, 20 columns", features=['inspection.permutation_importance'], tolerance=1e-9)
def permutation_importance():
    x = np.random.RandomState(0).standard_normal((5000, 20)); y = x[:, 0] * 2 - x[:, 1] + x[:, 2] * x[:, 3]
    m = tree.DecisionTreeRegressor(max_depth=6, random_state=0).fit(x, y)
    return lambda: inspection.permutation_importance(m, x, y, random_state=0)['importances_mean']

@case("A tree with 6 levels, 5000 rows, 20 columns", features=['inspection.partial_dependence'], tolerance=1e-9)
def partial_dependence():
    x = np.random.RandomState(0).standard_normal((5000, 20)); y = x[:, 0] * 2 - x[:, 1] + x[:, 2] * x[:, 3]
    m = tree.DecisionTreeRegressor(max_depth=6, random_state=0).fit(x, y)
    return lambda: inspection.partial_dependence(m, x, [2, 3], grid_resolution=20, method='brute')['average']
