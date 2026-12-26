import numpy as np
from sklearn import preprocessing

from cases import case


def samples(rows, cols):
    return np.random.RandomState(0).randn(rows, cols)

@case("20000 rows, 20 columns", features=['preprocessing.StandardScaler', 'base.TransformerMixin'], tolerance=1e-12)
def standard_scaler():
    x = samples(20_000, 20)
    return lambda: preprocessing.StandardScaler().fit_transform(x)

@case("20000 rows, 20 columns", features=['preprocessing.scale'], tolerance=1e-12)
def scale():
    x = samples(20_000, 20)
    return lambda: preprocessing.scale(x)

@case("20000 rows, 20 columns", features=['preprocessing.MinMaxScaler'], tolerance=1e-12)
def min_max_scaler():
    x = samples(20_000, 20)
    return lambda: preprocessing.MinMaxScaler().fit_transform(x)

@case("20000 rows, 20 columns", features=['preprocessing.minmax_scale'], tolerance=1e-12)
def minmax_scale():
    x = samples(20_000, 20)
    return lambda: preprocessing.minmax_scale(x, (-1, 1))

@case("20000 rows, 20 columns", features=['preprocessing.MaxAbsScaler'], tolerance=1e-12)
def max_abs_scaler():
    x = samples(20_000, 20)
    return lambda: preprocessing.MaxAbsScaler().fit_transform(x)

@case("20000 rows, 20 columns", features=['preprocessing.maxabs_scale'], tolerance=1e-12)
def maxabs_scale():
    x = samples(20_000, 20)
    return lambda: preprocessing.maxabs_scale(x)

@case("20000 rows, 20 columns", features=['preprocessing.RobustScaler'], tolerance=1e-12)
def robust_scaler():
    x = samples(20_000, 20)
    return lambda: preprocessing.RobustScaler().fit_transform(x)

@case("20000 rows, 20 columns", features=['preprocessing.robust_scale'], tolerance=1e-12)
def robust_scale():
    x = samples(20_000, 20)
    return lambda: preprocessing.robust_scale(x)

@case("20000 rows, 20 columns", features=['preprocessing.normalize'], tolerance=1e-12)
def normalize():
    x = samples(20_000, 20)
    return lambda: preprocessing.normalize(x)

@case("20000 rows, 20 columns", features=['preprocessing.Normalizer'], tolerance=1e-12)
def normalizer():
    x = samples(20_000, 20)
    return lambda: preprocessing.Normalizer("l1").fit_transform(x)

@case("20000 rows, 20 columns", features=['preprocessing.binarize'], tolerance=1e-12)
def binarize():
    x = samples(20_000, 20)
    return lambda: preprocessing.binarize(x, threshold=0.5)

@case("20000 rows, 20 columns", features=['preprocessing.Binarizer'], tolerance=1e-12)
def binarizer():
    x = samples(20_000, 20)
    return lambda: preprocessing.Binarizer().fit_transform(x)

@case("20000 rows, 20 columns", features=['preprocessing.add_dummy_feature'], tolerance=1e-12)
def add_dummy_feature():
    x = samples(20_000, 20)
    return lambda: preprocessing.add_dummy_feature(x)

@case("500 x 500 kernel", features=['preprocessing.KernelCenterer'], tolerance=1e-10)
def kernel_centerer():
    x = samples(500, 500)
    return lambda: preprocessing.KernelCenterer().fit_transform(x)

def categories(rows, cols, bound):
    return np.random.RandomState(0).randint(0, bound, (rows, cols)).astype(float)


@case("100000 labels, 10 classes", features=['preprocessing.LabelEncoder'], tolerance=1e-12)
def label_encoder():
    y = categories(100_000, 1, 10).ravel()
    return lambda: preprocessing.LabelEncoder().fit_transform(y)

@case("100000 labels, 10 classes", features=['preprocessing.label_binarize'], tolerance=1e-12)
def label_binarize():
    y = categories(100_000, 1, 10).ravel()
    return lambda: preprocessing.label_binarize(y, classes=np.arange(10.0))

@case("100000 labels, 10 classes", features=['preprocessing.LabelBinarizer'], tolerance=1e-12)
def label_binarizer():
    y = categories(100_000, 1, 10).ravel()
    return lambda: preprocessing.LabelBinarizer().fit_transform(y)

@case("10000 rows, 3 labels each, 20 classes", features=['preprocessing.MultiLabelBinarizer'], tolerance=1e-12)
def multi_label_binarizer():
    sets = categories(10_000, 3, 20).astype(int).tolist()
    return lambda: preprocessing.MultiLabelBinarizer().fit_transform(sets)

@case("20000 rows, 10 columns, 8 categories", features=['preprocessing.OrdinalEncoder'], tolerance=1e-12)
def ordinal_encoder():
    x = categories(20_000, 10, 8)
    return lambda: preprocessing.OrdinalEncoder().fit_transform(x)

@case("20000 rows, 10 columns, 8 categories", features=['preprocessing.OneHotEncoder'], tolerance=1e-12)
def one_hot_encoder():
    x = categories(20_000, 10, 8)
    return lambda: preprocessing.OneHotEncoder(sparse_output=False).fit_transform(x)

@case("20000 rows, 10 columns", features=['preprocessing.PolynomialFeatures'], tolerance=1e-12)
def polynomial_features():
    x = samples(20_000, 10)
    return lambda: preprocessing.PolynomialFeatures(3).fit_transform(x)

@case("20000 rows, 10 columns", features=['preprocessing.FunctionTransformer'], tolerance=1e-12)
def function_transformer():
    x = samples(20_000, 10)
    return lambda: preprocessing.FunctionTransformer(np.square, validate=True).fit_transform(x)

@case("20000 rows, 10 columns", features=['preprocessing.KBinsDiscretizer'], tolerance=1e-12)
def k_bins_discretizer():
    x = samples(20_000, 10)
    return lambda: preprocessing.KBinsDiscretizer(encode="ordinal").fit_transform(x)

@case("20000 rows, 10 columns", features=['preprocessing.QuantileTransformer'], tolerance=1e-9)
def quantile_transformer():
    x = samples(20_000, 10)
    return lambda: preprocessing.QuantileTransformer(output_distribution="normal", random_state=0).fit_transform(x)

@case("20000 rows, 10 columns", features=['preprocessing.quantile_transform'], tolerance=1e-9)
def quantile_transform():
    x = samples(20_000, 10)
    return lambda: preprocessing.quantile_transform(x, n_quantiles=100, subsample=None)

@case("20000 rows, 10 columns", features=['preprocessing.PowerTransformer'], tolerance=1e-6)
def power_transformer():
    x = samples(20_000, 10)
    return lambda: preprocessing.PowerTransformer().fit_transform(x)

@case("20000 rows, 10 columns", features=['preprocessing.power_transform'], tolerance=1e-6)
def power_transform():
    x = np.exp(samples(20_000, 10))
    return lambda: preprocessing.power_transform(x, method="box-cox")

@case("20000 rows, 10 columns", features=['preprocessing.SplineTransformer'], tolerance=1e-12)
def spline_transformer():
    x = samples(20_000, 10)
    return lambda: preprocessing.SplineTransformer().fit_transform(x)

@case("20000 rows, 10 columns, 50 categories", features=['preprocessing.TargetEncoder'], tolerance=1e-12)
def target_encoder():
    x = categories(20_000, 10, 50)
    y = samples(20_000, 1).ravel() * 1.5 - x[:, 0]
    return lambda: preprocessing.TargetEncoder().fit(x, y).transform(x)
