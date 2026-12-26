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

def boundary_display(m, x):
    # What from_estimator does before it draws.
    low, high = x.min(axis=0) - 1.0, x.max(axis=0) + 1.0
    xx0, xx1 = np.meshgrid(np.linspace(low[0], high[0], 300), np.linspace(low[1], high[1], 300))
    response = m.predict_proba(np.c_[xx0.ravel(), xx1.ravel()]).reshape(300, 300, -1)
    return inspection.DecisionBoundaryDisplay(xx0=xx0, xx1=xx1, n_classes=2, response=response).response

@case("A tree with 8 levels on 300 by 300 points; no drawing on either side", features=['inspection.DecisionBoundaryDisplay'], tolerance=1e-9)
def DecisionBoundaryDisplay():
    x = np.random.RandomState(0).standard_normal((5000, 2)); y = (x[:, 0] * x[:, 1] > 0) * 1.0
    m = tree.DecisionTreeClassifier(max_depth=8, random_state=0).fit(x, y)
    return lambda: boundary_display(m, x)

def dependence_display(m, x):
    grids = [([0], 50), ([2, 3], 15)]
    results = [inspection.partial_dependence(m, x, f, grid_resolution=n, method='brute', kind='average') for f, n in grids]
    d = inspection.PartialDependenceDisplay(results, features=[(0,), (2, 3)], feature_names=[f'x{i}' for i in range(20)], target_idx=0, deciles={})
    return d.pd_results[1]['average']

@case("One column at 50 values and two at 15 by 15, 5000 rows; no drawing on either side", features=['inspection.PartialDependenceDisplay'], tolerance=1e-9)
def PartialDependenceDisplay():
    x = np.random.RandomState(0).standard_normal((5000, 20)); y = x[:, 0] * 2 - x[:, 1] + x[:, 2] * x[:, 3]
    m = tree.DecisionTreeRegressor(max_depth=8, min_samples_leaf=20, random_state=0).fit(x, y)
    return lambda: dependence_display(m, x)
