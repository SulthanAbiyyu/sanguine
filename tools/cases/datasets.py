import numpy as np
from sklearn import datasets

from cases import case

@case("100000 rows, 10 columns, 5 blobs", features=['datasets.make_blobs'], tolerance=1e-12)
def make_blobs():
    pass
    return lambda: datasets.make_blobs(100_000, 10, centers=5, random_state=0)[0]

@case("1000000 rows, noise", features=['datasets.make_circles'], tolerance=1e-9)
def make_circles():
    pass
    return lambda: datasets.make_circles(1_000_000, noise=0.1, random_state=0)[0]

@case("1000000 rows, noise", features=['datasets.make_moons'], tolerance=1e-9)
def make_moons():
    pass
    return lambda: datasets.make_moons(1_000_000, noise=0.1, random_state=0)[0]

@case("100000 rows, 20 columns", features=['datasets.make_regression'], tolerance=1e-9)
def make_regression():
    pass
    return lambda: datasets.make_regression(100_000, 20, random_state=0)[1]

@case("1000 rows, 200 columns", features=['datasets.make_low_rank_matrix'], tolerance=1e-9)
def make_low_rank_matrix():
    pass
    return lambda: datasets.make_low_rank_matrix(1000, 200, random_state=0)

@case("100000 rows, 20 columns", features=['datasets.make_classification'], tolerance=1e-9)
def make_classification():
    pass
    return lambda: datasets.make_classification(100_000, random_state=0)[0]

@case("1000000 rows, 10 columns, noise", features=['datasets.make_friedman1'], tolerance=1e-9)
def make_friedman1():
    pass
    return lambda: datasets.make_friedman1(1_000_000, noise=1.0, random_state=0)[1]

@case("1000000 rows, noise", features=['datasets.make_friedman2'], tolerance=1e-9)
def make_friedman2():
    pass
    return lambda: datasets.make_friedman2(1_000_000, noise=1.0, random_state=0)[1]

@case("1000000 rows, noise", features=['datasets.make_friedman3'], tolerance=1e-9)
def make_friedman3():
    pass
    return lambda: datasets.make_friedman3(1_000_000, noise=1.0, random_state=0)[1]

@case("100000 rows", features=['datasets.make_hastie_10_2'], tolerance=1e-12)
def make_hastie_10_2():
    pass
    return lambda: datasets.make_hastie_10_2(100_000, random_state=0)[1]

@case("100000 rows, 10 columns", features=['datasets.make_sparse_uncorrelated'], tolerance=1e-9)
def make_sparse_uncorrelated():
    pass
    return lambda: datasets.make_sparse_uncorrelated(100_000, 10, random_state=0)[1]

@case("1000000 rows, noise", features=['datasets.make_s_curve'], tolerance=1e-9)
def make_s_curve():
    pass
    return lambda: datasets.make_s_curve(1_000_000, noise=0.1, random_state=0)[0]

@case("1000000 rows, noise", features=['datasets.make_swiss_roll'], tolerance=1e-9)
def make_swiss_roll():
    pass
    return lambda: datasets.make_swiss_roll(1_000_000, noise=0.1, random_state=0)[0]

@case("100000 rows, 10 columns", features=['datasets.make_gaussian_quantiles'], tolerance=1e-9)
def make_gaussian_quantiles():
    pass
    return lambda: datasets.make_gaussian_quantiles(n_samples=100_000, n_features=10, random_state=0)[0]

@case("2000 rows, 20 columns, 5 classes", features=['datasets.make_multilabel_classification'], tolerance=1e-12)
def make_multilabel_classification():
    pass
    return lambda: datasets.make_multilabel_classification(2000, random_state=0)[0]

@case("1000 rows, 1000 columns, 5 blocks", features=['datasets.make_biclusters'], tolerance=1e-12)
def make_biclusters():
    pass
    return lambda: datasets.make_biclusters((1000, 1000), 5, random_state=0)[0]

@case("1000 rows, 1000 columns, 25 blocks", features=['datasets.make_checkerboard'], tolerance=1e-12)
def make_checkerboard():
    pass
    return lambda: datasets.make_checkerboard((1000, 1000), 5, random_state=0)[0]

@case("5000 rows, 50 parts, 20 columns", features=['datasets.make_sparse_coded_signal'], tolerance=1e-9)
def make_sparse_coded_signal():
    pass
    return lambda: next(datasets.make_sparse_coded_signal(5000, n_components=50, n_features=20, n_nonzero_coefs=5, random_state=0))

@case("200 rows, compared by trace and size", features=['datasets.make_spd_matrix'], tolerance=1e-9)
def make_spd_matrix():
    pass
    return lambda: (lambda x: [np.trace(x), np.sum(x * x)])(datasets.make_spd_matrix(200, random_state=0))

@case("200 rows", features=['datasets.make_sparse_spd_matrix'], tolerance=1e-9)
def make_sparse_spd_matrix():
    pass
    return lambda: datasets.make_sparse_spd_matrix(200, random_state=0)

@case("150 rows, 4 columns", features=['datasets.load_iris'], tolerance=0)
def load_iris():
    
    return lambda: datasets.load_iris().data

@case("178 rows, 13 columns", features=['datasets.load_wine'], tolerance=0)
def load_wine():
    
    return lambda: datasets.load_wine().data

@case("569 rows, 30 columns", features=['datasets.load_breast_cancer'], tolerance=0)
def load_breast_cancer():
    
    return lambda: datasets.load_breast_cancer().data

@case("442 rows, 10 columns, scaled", features=['datasets.load_diabetes'], tolerance=1e-12)
def load_diabetes():
    
    return lambda: datasets.load_diabetes().data

@case("20 rows, 3 columns, 3 targets", features=['datasets.load_linnerud'], tolerance=0)
def load_linnerud():
    
    return lambda: (lambda b: b.data * b.target)(datasets.load_linnerud())

@case("1797 rows, 64 columns", features=['datasets.load_digits'], tolerance=0)
def load_digits():
    
    return lambda: datasets.load_digits().data

import os
import tempfile

FOLDERS = []


def fresh_folder():
    # Python deletes the folder when the last reference is gone, at the end of the program.
    FOLDERS.append(tempfile.TemporaryDirectory())
    return FOLDERS[-1].name


@case("20000 rows, 50 columns, written and read back", features=['datasets.dump_svmlight_file'], tolerance=0)
def dump_svmlight_file():
    x = np.random.RandomState(0).random_sample((20_000, 50))
    y = np.arange(20_000) % 3
    path = fresh_folder() + "/rows.txt"
    return lambda: (datasets.dump_svmlight_file(x, y, path), np.fromfile(path, np.uint8))[1][:-1000:1000]

@case("20000 rows, 50 columns", features=['datasets.load_svmlight_file'], tolerance=0)
def load_svmlight_file():
    x = np.random.RandomState(0).random_sample((20_000, 50))
    y = np.arange(20_000) % 3
    path = fresh_folder() + "/rows.txt"
    datasets.dump_svmlight_file(x, y, path)
    return lambda: datasets.load_svmlight_file(path)[0].data

@case("20000 rows, 50 columns, packed by gzip", features=['datasets.load_svmlight_file'], tolerance=0)
def gz_load_svmlight_file():
    import gzip
    x = np.random.RandomState(0).random_sample((20_000, 50))
    path = fresh_folder() + "/rows.txt"
    datasets.dump_svmlight_file(x, np.arange(20_000) % 3, path)
    with open(path, "rb") as plain, gzip.open(path + ".gz", "wb") as packed:
        packed.write(plain.read())
    return lambda: datasets.load_svmlight_file(path + ".gz")[0].data

@case("300 times 100 rows with 20 columns, packed by bzip2", features=['datasets.load_svmlight_file'], tolerance=0)
def bz2_load_svmlight_file():
    import bz2
    v = np.random.RandomState(0).randint(0, 10000, (100, 20))
    text = "".join(f"{i % 3} " + " ".join(f"{j}:{v[i, j] / 1000:.3f}" for j in range(20)) + "\n" for i in range(100))
    path = fresh_folder() + "/rows.bz2"
    with open(path, "wb") as f:
        f.write(bz2.compress(text.encode()) * 300)
    return lambda: datasets.load_svmlight_file(path)[0].data

@case("two files of 20000 rows, 50 columns", features=['datasets.load_svmlight_files'], tolerance=0)
def load_svmlight_files():
    x = np.random.RandomState(0).random_sample((20_000, 50))
    y = np.arange(20_000) % 3
    path = fresh_folder() + "/rows.txt"
    datasets.dump_svmlight_file(x, y, path)
    return lambda: datasets.load_svmlight_files([path, path])[2].data

@case("4 folders of 100 files", features=['datasets.load_files'], tolerance=0)
def load_files():
    folder = fresh_folder()
    for k in range(4):
        os.makedirs(f"{folder}/kind{k}")
        for i in range(100):
            with open(f"{folder}/kind{k}/{i}.txt", "wb") as f:
                f.write(b"A" * (100 * (i + 1)))
    return lambda: np.array([len(d) for d in datasets.load_files(folder).data])

@case("a folder that is there", features=['datasets.get_data_home'], tolerance=0)
def get_data_home():
    folder = fresh_folder()
    return lambda: np.array([float(os.path.exists(datasets.get_data_home(folder)))])

@case("three folders, made and deleted", features=['datasets.clear_data_home'], tolerance=0)
def clear_data_home():
    folder = fresh_folder()
    home = folder + "/home"
    return lambda: np.array([float((os.makedirs(home + "/deep/er"), datasets.clear_data_home(home), os.path.exists(home))[2])])
