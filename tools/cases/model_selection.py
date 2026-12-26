import numpy as np
from sklearn import model_selection

from cases import case


def classes_of(rows, count):
    return np.random.RandomState(0).randint(count, size=rows).astype(float)


def summary(splits):
    return np.array([v for split in splits for part in split for v in (len(part), part[len(part) // 2])], dtype=float)

@case("200000 rows, 5 shuffled splits", features=['model_selection.KFold'], tolerance=1e-12)
def KFold():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.KFold(shuffle=True, random_state=0).split(y))

@case("200000 rows, 5 splits", features=['model_selection.StratifiedKFold'], tolerance=1e-12)
def StratifiedKFold():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.StratifiedKFold().split(y, y))

@case("200000 rows, 1000 groups, 5 splits", features=['model_selection.GroupKFold'], tolerance=1e-12)
def GroupKFold():
    groups = classes_of(200_000, 1_000)
    return lambda: summary(model_selection.GroupKFold().split(groups, groups=groups))

@case("20000 rows, 200 groups, 5 splits", features=['model_selection.StratifiedGroupKFold'], tolerance=1e-12)
def StratifiedGroupKFold():
    y = classes_of(20_000, 5)
    groups = np.arange(20_000) % 200
    return lambda: summary(model_selection.StratifiedGroupKFold().split(y, y, groups))

@case("2000 rows", features=['model_selection.LeaveOneOut'], tolerance=1e-12)
def LeaveOneOut():
    y = np.zeros(2_000)
    return lambda: summary(model_selection.LeaveOneOut().split(y))

@case("100 rows, every pair", features=['model_selection.LeavePOut'], tolerance=1e-12)
def LeavePOut():
    y = np.zeros(100)
    return lambda: summary(model_selection.LeavePOut(2).split(y))

@case("200000 rows, 5 groups", features=['model_selection.LeaveOneGroupOut'], tolerance=1e-12)
def LeaveOneGroupOut():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.LeaveOneGroupOut().split(y, groups=y))

@case("200000 rows, every pair of 5 groups", features=['model_selection.LeavePGroupsOut'], tolerance=1e-12)
def LeavePGroupsOut():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.LeavePGroupsOut(2).split(y, groups=y))

@case("200000 rows, 4 parts", features=['model_selection.PredefinedSplit'], tolerance=1e-12)
def PredefinedSplit():
    y = classes_of(200_000, 5)
    parts = np.where(y == 4, -1, y)
    return lambda: summary(model_selection.PredefinedSplit(parts).split())

@case("20000 rows, 5 splits, 10 times", features=['model_selection.RepeatedKFold'], tolerance=1e-12)
def RepeatedKFold():
    y = np.zeros(20_000)
    return lambda: summary(model_selection.RepeatedKFold(random_state=0).split(y))

@case("20000 rows, 5 splits, 10 times", features=['model_selection.RepeatedStratifiedKFold'], tolerance=1e-12)
def RepeatedStratifiedKFold():
    y = classes_of(20_000, 5)
    return lambda: summary(model_selection.RepeatedStratifiedKFold(random_state=0).split(y, y))

@case("200000 rows, 10 splits", features=['model_selection.ShuffleSplit'], tolerance=1e-12)
def ShuffleSplit():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.ShuffleSplit(random_state=0).split(y))

@case("200000 rows, 5 classes, 10 splits", features=['model_selection.StratifiedShuffleSplit'], tolerance=1e-12)
def StratifiedShuffleSplit():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.StratifiedShuffleSplit(random_state=0).split(y, y))

@case("200000 rows, 1000 groups, 5 splits", features=['model_selection.GroupShuffleSplit'], tolerance=1e-12)
def GroupShuffleSplit():
    groups = classes_of(200_000, 1_000)
    return lambda: summary(model_selection.GroupShuffleSplit(random_state=0).split(groups, groups=groups))

@case("200000 rows, 5 splits", features=['model_selection.TimeSeriesSplit'], tolerance=1e-12)
def TimeSeriesSplit():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.TimeSeriesSplit().split(y))

@case("200000 rows, 5 splits", features=['model_selection.check_cv'], tolerance=1e-12)
def check_cv():
    y = classes_of(200_000, 5)
    return lambda: summary(model_selection.check_cv(5, y, classifier=True).split(y, y))

@case("100000 rows, 10 columns", features=['model_selection.train_test_split'], tolerance=1e-12)
def train_test_split():
    x = np.random.RandomState(0).randn(100_000, 10)
    return lambda: model_selection.train_test_split(x, x[:, 0], random_state=0)[1]

@case("8000 combinations of 3 settings", features=['model_selection.ParameterGrid'], tolerance=1e-12)
def ParameterGrid():
    steps = np.arange(20.0)
    return lambda: np.array([p["a"] + 100.0 * p["b"] + 10_000.0 * p["c"] for p in model_selection.ParameterGrid({"a": steps, "b": steps, "c": steps})])

@case("1000 of 8000 combinations", features=['model_selection.ParameterSampler'], tolerance=1e-12)
def ParameterSampler():
    steps = np.arange(20.0)
    return lambda: np.array([p["a"] + 100.0 * p["b"] + 10_000.0 * p["c"] for p in model_selection.ParameterSampler({"a": list(steps), "b": list(steps), "c": list(steps)}, 1_000, random_state=0)])
