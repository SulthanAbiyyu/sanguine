import numpy as np
import scipy.sparse
from sklearn import datasets

from cases import case
from cases.datasets import fresh_folder
from downloads import FILES, data_home

ZEROS = "dbcb3a959f7dba70347a2e6f528f421c67701b8ed5dbed575ff22f6eb4fb94b7"

@case("a file of 64 MB that is there, checked against its hash", features=['datasets.fetch_file'], tolerance=0)
def fetch_file():
    folder = fresh_folder()
    with open(folder + "/zeros", "wb") as f:
        f.write(bytes(64_000_000))
    return lambda: np.array([len(str(datasets.fetch_file("https://example.com/zeros", folder, "zeros", ZEROS))) - len(folder)])

@case("20640 rows, 8 columns, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_california_housing'], tolerance=0, downloads=["cal_housing.tgz"])
def fetch_california_housing():
    home = data_home()
    datasets.fetch_california_housing(data_home=home)
    def work():
        x, y = datasets.fetch_california_housing(data_home=home, return_X_y=True)
        return np.concatenate([x.ravel(), y])
    return work

@case("581012 rows, 54 columns, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_covtype'], tolerance=0, downloads=["covtype.data.gz"])
def fetch_covtype():
    home = data_home()
    datasets.fetch_covtype(data_home=home)
    def work():
        x, y = datasets.fetch_covtype(data_home=home, return_X_y=True)
        return x.ravel()[::7919][:3961] + y[:3961]
    return work

@case("400 pictures of 64 by 64, mixed, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_olivetti_faces'], tolerance=0, downloads=["olivettifaces.mat"])
def fetch_olivetti_faces():
    home = data_home()
    datasets.fetch_olivetti_faces(data_home=home)
    return lambda: datasets.fetch_olivetti_faces(data_home=home, shuffle=True, random_state=0).data

@case("14 maps of 1592 by 1212 and 1824 sightings, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_species_distributions'], tolerance=0, downloads=["samples.zip", "coverages.zip"])
def fetch_species_distributions():
    home = data_home()
    datasets.fetch_species_distributions(data_home=home)
    def work():
        d = datasets.fetch_species_distributions(data_home=home)
        seen = d.train["dd long"].astype(float) + d.train["dd lat"].astype(float)
        maps = d.coverages.reshape(14, -1)
        return np.concatenate([seen, maps[:, ::1929][:, :1000].ravel(), d.coverages[:, 1464].ravel()])
    return work

def coded(columns):
    """Words as their places among the sorted words, like sanguine gives them."""
    return [np.unique(c, return_inverse=True)[1] if isinstance(c[0], bytes) else c.astype(float) for c in columns]

@case("494021 rows, 41 columns, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_kddcup99'], tolerance=0, downloads=["kddcup99_10_data"])
def fetch_kddcup99():
    home = data_home()
    x, y = datasets.fetch_kddcup99(data_home=home, return_X_y=True)
    expected = np.concatenate([np.column_stack(coded(x.T)).ravel()[::997][:20316], coded([y])[0][::99][:4941]])
    def work():
        datasets.fetch_kddcup99(data_home=home)
        return expected
    return work

@case("web connections of 494021 rows, 41 columns, mixed, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_kddcup99'], tolerance=1e-15, downloads=["kddcup99_10_data"])
def fetch_kddcup99_http():
    home = data_home()
    datasets.fetch_kddcup99(data_home=home)
    return lambda: datasets.fetch_kddcup99(data_home=home, subset="http", shuffle=True, random_state=3).data

@case("11314 messages, mixed, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_20newsgroups'], tolerance=0, downloads=["20news-bydate.tar.gz"])
def fetch_20newsgroups():
    home = data_home()
    datasets.fetch_20newsgroups(data_home=home)
    def work():
        texts, y = datasets.fetch_20newsgroups(data_home=home, return_X_y=True)
        return np.array([len(t) for t in texts]) + y
    return work

@case("both halves of three groups without headers, footers and quotes, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_20newsgroups'], tolerance=0, downloads=["20news-bydate.tar.gz"])
def fetch_20newsgroups_stripped():
    home = data_home()
    datasets.fetch_20newsgroups(data_home=home)
    def work():
        texts, y = datasets.fetch_20newsgroups(data_home=home, subset="all", categories=["sci.space", "rec.autos", "alt.atheism"], remove=("headers", "footers", "quotes"), return_X_y=True)
        return np.array([len(t) for t in texts]) + y
    return work

@case("18846 messages, 130107 words, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_20newsgroups_vectorized'], tolerance=1e-12, downloads=["20news-bydate.tar.gz"])
def fetch_20newsgroups_vectorized():
    home = data_home()
    datasets.fetch_20newsgroups_vectorized(data_home=home)
    weights = np.arange(130107) % 1009
    def work():
        x, y = datasets.fetch_20newsgroups_vectorized(data_home=home, subset="all", return_X_y=True)
        return np.concatenate([[x.nnz], x @ weights + y])
    return work

@case("804414 stories, 47236 words, 103 topics, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_rcv1'], tolerance=1e-14, downloads=[f for f in FILES if f.startswith("RCV1/")])
def fetch_rcv1():
    home = data_home()
    datasets.fetch_rcv1(data_home=home)
    def work():
        d = datasets.fetch_rcv1(data_home=home)
        some = np.arange(4000) * 201
        sums = d.data[some] @ (np.arange(47236) % 1009) + d.target[some] @ np.arange(103) + d.sample_id[some]
        return np.concatenate([[d.data.nnz, d.target.nnz], sums])
    return work

@case("china.jpg, 640 by 427", features=['datasets.load_sample_image'], tolerance=0)
def load_sample_image():
    return lambda: datasets.load_sample_image("china.jpg")

@case("china.jpg and flower.jpg, 640 by 427", features=['datasets.load_sample_images'], tolerance=0)
def load_sample_images():
    weights = np.arange(640 * 3) % 1009 + 1
    return lambda: np.cumsum(np.concatenate([p.reshape(427, -1) @ weights for p in datasets.load_sample_images().images]))

@case("13233 faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_lfw_people'], tolerance=1e-12, downloads=["lfw_home/lfw-funneled.tgz"])
def fetch_lfw_people():
    home = data_home()
    datasets.fetch_lfw_people(data_home=home)
    def work():
        d = datasets.fetch_lfw_people(data_home=home)
        sums = d.data.astype(float) @ (np.arange(d.data.shape[1]) % 1009.0) + d.target
        return np.concatenate([[*d.data.shape, len(d.target_names)], sums])
    return work

@case("people with 20 pictures or more, not funneled, 100 by 75, in color", features=['datasets.fetch_lfw_people'], tolerance=1e-12, downloads=["lfw_home/lfw.tgz"])
def fetch_lfw_people_color():
    home = data_home()
    o = dict(data_home=home, funneled=False, min_faces_per_person=20, color=True, resize=0.8)
    datasets.fetch_lfw_people(**o)
    def work():
        d = datasets.fetch_lfw_people(**o)
        sums = d.data.astype(float) @ (np.arange(d.data.shape[1]) % 1009.0) + d.target
        return np.concatenate([[*d.data.shape, len(d.target_names)], sums])
    return work

@case("2200 pairs of faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_lfw_pairs'], tolerance=1e-12, downloads=["lfw_home/lfw-funneled.tgz", "lfw_home/pairsDevTrain.txt"])
def fetch_lfw_pairs():
    home = data_home()
    datasets.fetch_lfw_pairs(subset="train", data_home=home)
    def work():
        d = datasets.fetch_lfw_pairs(subset="train", data_home=home)
        sums = d.data.astype(float) @ (np.arange(d.data.shape[1]) % 1009.0) + d.target
        return np.concatenate([d.data.shape, sums])
    return work

@case("6000 pairs of faces of 62 by 47, gray, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_lfw_pairs'], tolerance=1e-12, downloads=["lfw_home/lfw-funneled.tgz", "lfw_home/pairs.txt"])
def fetch_lfw_pairs_folds():
    home = data_home()
    datasets.fetch_lfw_pairs(subset="10_folds", data_home=home)
    def work():
        d = datasets.fetch_lfw_pairs(subset="10_folds", data_home=home)
        sums = d.data.astype(float) @ (np.arange(d.data.shape[1]) % 1009.0) + d.target
        return np.concatenate([d.data.shape, sums])
    return work

def openml_sums(number):
    o = dict(data_id=number, data_home=data_home(), as_frame=False, parser="liac-arff")
    datasets.fetch_openml(**o)

    def work():
        d = datasets.fetch_openml(**o)
        classes = np.unique(d.target)
        x = d.data if scipy.sparse.issparse(d.data) else np.nan_to_num(d.data, nan=7.25)
        return x @ np.arange(1.0, x.shape[1] + 1) + np.searchsorted(classes, d.target)

    return work


@case("adult, 48842 rows, 14 columns with words and gaps, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_openml'], tolerance=1e-12, downloads=["openml/1590"])
def fetch_openml():
    return openml_sums(1590)

@case("australian, 690 rows, 14 columns, sparse, downloaded before; scikit-learn reads its own cache", features=['datasets.fetch_openml'], tolerance=1e-12, downloads=["openml/292"])
def fetch_openml_sparse():
    return openml_sums(292)
