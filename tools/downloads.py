"""The archives that scikit-learn's `fetch_*` functions download, kept in .build/downloads for the benchmarks."""

import shutil
from pathlib import Path

from sklearn.datasets import _base, _california_housing, _covtype, _kddcup99, _lfw, _olivetti_faces, _rcv1
from sklearn.datasets import _species_distributions, _twenty_newsgroups, fetch_openml

BUILD = Path(__file__).resolve().parent.parent / ".build"
FOLDER = BUILD / "downloads"
FILES = {
    f"{folder}{remote.filename}": remote
    for folder, remotes in [
        ("", [_california_housing.ARCHIVE, _covtype.ARCHIVE, _olivetti_faces.FACES, _twenty_newsgroups.ARCHIVE]),
        ("", [_species_distributions.SAMPLES, _species_distributions.COVERAGES]),
        ("", [_kddcup99.ARCHIVE, _kddcup99.ARCHIVE_10_PERCENT]),
        ("RCV1/", [*_rcv1.XY_METADATA, _rcv1.TOPICS_METADATA]),
        ("lfw_home/", [_lfw.ARCHIVE, _lfw.FUNNELED_ARCHIVE, *_lfw.TARGETS]),
    ]
    for remote in remotes
}


def ensure(names):
    """Downloads the named files that are not there yet and checks their hashes. `openml/61` is dataset 61 of openml.org."""
    for name in sorted(names):
        if name.startswith("openml/"):
            fetch_openml(data_id=int(name.split("/")[1]), data_home=BUILD / "sklearn_data", as_frame=False, parser="liac-arff")
            # Both keep the answers in the same way.
            shutil.copytree(BUILD / "sklearn_data/openml", FOLDER / "openml", dirs_exist_ok=True)
            continue
        folder = (FOLDER / name).parent
        folder.mkdir(parents=True, exist_ok=True)
        _base._fetch_remote(FILES[name], dirname=folder)


def data_home():
    """scikit-learn's data folder. It is filled from .build/downloads instead of the network."""
    names = {Path(name).name: name for name in FILES}

    def copy(remote, dirname, **_):
        return shutil.copy(FOLDER / names[remote.filename], dirname)

    for module in (_california_housing, _covtype, _kddcup99, _lfw, _olivetti_faces, _rcv1, _species_distributions, _twenty_newsgroups):
        module._fetch_remote = copy
    return BUILD / "sklearn_data"
