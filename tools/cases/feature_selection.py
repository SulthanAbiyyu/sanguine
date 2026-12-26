import numpy as np
from sklearn import feature_selection, linear_model, model_selection

from cases import case


def kinds(rows, cols):
    x = np.random.RandomState(0).standard_normal((rows, cols))
    y = np.arange(rows) % 4
    x[:, ::3] += y[:, None] * 0.02
    return x, y.astype(float)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.f_classif'], tolerance=1e-7)
def f_classif():
    x, y = kinds(20_000, 100)
    return lambda: np.concatenate(feature_selection.f_classif(x, y))

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.chi2'], tolerance=1e-7)
def chi2():
    x, y = kinds(20_000, 100)
    x = np.abs(x)
    return lambda: np.concatenate(feature_selection.chi2(x, y))

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.r_regression'], tolerance=1e-9)
def r_regression():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.r_regression(x, y)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.f_regression'], tolerance=1e-7)
def f_regression():
    x, y = kinds(20_000, 100)
    return lambda: np.concatenate(feature_selection.f_regression(x, y))

@case("3000 rows, 8 columns, 4 classes", features=['feature_selection.mutual_info_classif'], tolerance=1e-7)
def mutual_info_classif():
    x, y = kinds(3000, 8)
    return lambda: feature_selection.mutual_info_classif(x, y, random_state=0)

@case("3000 rows, 8 columns, a number as the target", features=['feature_selection.mutual_info_regression'], tolerance=1e-7)
def mutual_info_regression():
    x, y = kinds(3000, 8)
    return lambda: feature_selection.mutual_info_regression(x, x[:, 0], random_state=0)

@case("Takes 34 of 100 columns out of 20000 rows and puts them back", features=['feature_selection.SelectorMixin'], tolerance=1e-14)
def SelectorMixin():
    x, y = kinds(20_000, 100)

    class Own(feature_selection.SelectorMixin):
        n_features_in_ = 100

        def _get_support_mask(self):
            return np.arange(100) % 3 == 0

        def __sklearn_is_fitted__(self):
            return True

        def __sklearn_tags__(self):
            from sklearn.utils import InputTags, Tags, TargetTags
            return Tags(estimator_type=None, target_tags=TargetTags(required=False), input_tags=InputTags())

    m = Own()
    return lambda: m.inverse_transform(m.transform(x))

@case("20000 rows, 100 columns", features=['feature_selection.VarianceThreshold'], tolerance=1e-9)
def VarianceThreshold():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.VarianceThreshold().fit(x).variances_

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.GenericUnivariateSelect'], tolerance=0)
def GenericUnivariateSelect():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.GenericUnivariateSelect(mode='k_best', param=20).fit(x, y).get_support(indices=True)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.SelectPercentile'], tolerance=0)
def SelectPercentile():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.SelectPercentile().fit(x, y).get_support(indices=True)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.SelectKBest'], tolerance=0)
def SelectKBest():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.SelectKBest().fit(x, y).get_support(indices=True)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.SelectFpr'], tolerance=0)
def SelectFpr():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.SelectFpr().fit(x, y).get_support(indices=True)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.SelectFdr'], tolerance=0)
def SelectFdr():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.SelectFdr().fit(x, y).get_support(indices=True)

@case("20000 rows, 100 columns, 4 classes", features=['feature_selection.SelectFwe'], tolerance=0)
def SelectFwe():
    x, y = kinds(20_000, 100)
    return lambda: feature_selection.SelectFwe().fit(x, y).get_support(indices=True)

def leaning(rows, cols):
    r = np.random.RandomState(0)
    x = r.standard_normal((rows, cols))
    return x, r.standard_normal(rows) + x @ (1 / np.arange(1, cols + 1))

@case("5000 rows, 30 columns, Ridge", features=['feature_selection.SelectFromModel'], tolerance=0)
def SelectFromModel():
    x, y = leaning(5000, 30)
    return lambda: feature_selection.SelectFromModel(linear_model.Ridge()).fit(x, y).get_support(indices=True)

@case("5000 rows, 30 columns, Ridge", features=['feature_selection.RFE'], tolerance=0)
def RFE():
    x, y = leaning(5000, 30)
    return lambda: feature_selection.RFE(linear_model.Ridge(), n_features_to_select=5).fit(x, y).ranking_

@case("5000 rows, 30 columns, Ridge, 5 splits", features=['feature_selection.RFECV'], tolerance=1e-9)
def RFECV():
    x, y = leaning(5000, 30)
    return lambda: (m := feature_selection.RFECV(linear_model.Ridge(), cv=model_selection.KFold(5)).fit(x, y)) and np.ravel([m.cv_results_[f'split{i}_test_score'] for i in range(5)])

@case("2000 rows, 3 of 12 columns, Ridge, 5 splits", features=['feature_selection.SequentialFeatureSelector'], tolerance=0)
def SequentialFeatureSelector():
    x, y = leaning(2000, 12)
    return lambda: feature_selection.SequentialFeatureSelector(linear_model.Ridge(), n_features_to_select=3, cv=model_selection.KFold(5)).fit(x, y).get_support(indices=True)
