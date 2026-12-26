import numpy as np
from sklearn import linear_model, model_selection
from sklearn.experimental import enable_halving_search_cv  # noqa: F401

from cases import case
from cases.linear_model import classification, regression

@case("20000 rows, 20 columns, 5 splits, ridge", features=['model_selection.cross_val_score'], tolerance=1e-9)
def cross_val_score():
    x, y = regression(20_000, 20)
    return lambda: model_selection.cross_val_score(linear_model.Ridge(), x, y)

@case("20000 rows, 20 columns, 5 splits, ridge", features=['model_selection.cross_validate'], tolerance=1e-9)
def cross_validate():
    x, y = regression(20_000, 20)
    return lambda: model_selection.cross_validate(linear_model.Ridge(), x, y, return_train_score=True, return_estimator=True)["train_score"]

@case("20000 rows, 20 columns, 5 splits, ridge", features=['model_selection.cross_val_predict'], tolerance=1e-9)
def cross_val_predict():
    x, y = regression(20_000, 20)
    return lambda: model_selection.cross_val_predict(linear_model.Ridge(), x, y)

@case("20000 rows, 20 columns, 5 splits, ridge", features=['model_selection.learning_curve'], tolerance=1e-9)
def learning_curve():
    x, y = regression(20_000, 20)
    return lambda: model_selection.learning_curve(linear_model.Ridge(), x, y)[2]

@case("20000 rows, 20 columns, 5 splits, ridge", features=['model_selection.validation_curve'], tolerance=1e-9)
def validation_curve():
    x, y = regression(20_000, 20)
    return lambda: model_selection.validation_curve(linear_model.Ridge(), x, y, param_name="alpha", param_range=[0.1, 1.0, 10.0])[1]

@case("20000 rows, 20 columns, 5 splits, ridge", features=['model_selection.permutation_test_score'], tolerance=1e-9)
def permutation_test_score():
    x, y = regression(20_000, 20)
    return lambda: model_selection.permutation_test_score(linear_model.Ridge(), x, y, n_permutations=10, random_state=0)[1]

@case("20000 rows, 20 columns, 5 splits, ridge with 9 settings", features=['model_selection.GridSearchCV'], tolerance=1e-9)
def GridSearchCV():
    x, y = regression(20_000, 20)
    return lambda: model_selection.GridSearchCV(linear_model.Ridge(), {"alpha": [0.01, 0.1, 0.5, 1.0, 5.0, 10.0, 50.0, 100.0, 1_000.0]}).fit(x, y).cv_results_["mean_test_score"]

@case("20000 rows, 20 columns, 5 splits, ridge with 9 settings", features=['model_selection.RandomizedSearchCV'], tolerance=1e-9)
def RandomizedSearchCV():
    x, y = regression(20_000, 20)
    return lambda: model_selection.RandomizedSearchCV(linear_model.Ridge(), {"alpha": [0.01, 0.1, 0.5, 1.0, 5.0, 10.0, 50.0, 100.0, 1_000.0]}, n_iter=5, random_state=0).fit(x, y).cv_results_["mean_test_score"]

@case("20000 rows, 20 columns, 5 splits, ridge with 9 settings", features=['model_selection.HalvingGridSearchCV'], tolerance=1e-9)
def HalvingGridSearchCV():
    x, y = regression(20_000, 20)
    return lambda: model_selection.HalvingGridSearchCV(linear_model.Ridge(), {"alpha": [0.01, 0.1, 0.5, 1.0, 5.0, 10.0, 50.0, 100.0, 1_000.0]}, random_state=0).fit(x, y).cv_results_["mean_test_score"][-1:]

@case("20000 rows, 20 columns, 5 splits, ridge with 9 settings", features=['model_selection.HalvingRandomSearchCV'], tolerance=1e-9)
def HalvingRandomSearchCV():
    x, y = regression(20_000, 20)
    return lambda: model_selection.HalvingRandomSearchCV(linear_model.Ridge(), {"alpha": [0.01, 0.1, 0.5, 1.0, 5.0, 10.0, 50.0, 100.0, 1_000.0]}, min_resources=2_000, random_state=0).fit(x, y).cv_results_["mean_test_score"][-1:]

@case("20000 rows, 20 columns, 2 classes, ridge", features=['model_selection.FixedThresholdClassifier'], tolerance=1e-12)
def FixedThresholdClassifier():
    x, y = classification(20_000, 20, 2)
    return lambda: model_selection.FixedThresholdClassifier(linear_model.RidgeClassifier(), threshold=0.2).fit(x, y).predict(x)

@case("20000 rows, 20 columns, 2 classes, ridge", features=['model_selection.TunedThresholdClassifierCV'], tolerance=1e-9)
def TunedThresholdClassifierCV():
    x, y = classification(20_000, 20, 2)
    return lambda: (lambda m: np.array([m.best_threshold_, m.best_score_]))(model_selection.TunedThresholdClassifierCV(linear_model.RidgeClassifier()).fit(x, y))

def learning_display(x, y):
    sizes, train, test = model_selection.learning_curve(linear_model.Ridge(), x, y, train_sizes=[1_600, 5_200, 8_800, 12_400, 16_000])
    return model_selection.LearningCurveDisplay(train_sizes=sizes, train_scores=train, test_scores=test).test_scores

@case("Ridge on 20000 rows, 20 columns, 5 divisions; no drawing on either side", features=['model_selection.LearningCurveDisplay'], tolerance=1e-9)
def LearningCurveDisplay():
    x, y = regression(20_000, 20)
    return lambda: learning_display(x, y)

def validation_display(x, y):
    values = [0.1, 1.0, 10.0]
    train, test = model_selection.validation_curve(linear_model.Ridge(), x, y, param_name='alpha', param_range=values)
    return model_selection.ValidationCurveDisplay(param_name='alpha', param_range=values, train_scores=train, test_scores=test).test_scores

@case("Ridge on 20000 rows, 20 columns, 5 divisions; no drawing on either side", features=['model_selection.ValidationCurveDisplay'], tolerance=1e-9)
def ValidationCurveDisplay():
    x, y = regression(20_000, 20)
    return lambda: validation_display(x, y)
