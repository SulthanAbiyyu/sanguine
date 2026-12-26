"""The scikit-learn side of every benchmark case. Each file registers its cases with `@case`."""

import importlib
import pkgutil
from dataclasses import dataclass
from typing import Callable

REGISTRY = {}


@dataclass(frozen=True)
class Case:
    name: str
    module: str
    features: tuple[str, ...]
    workload: str
    tolerance: float
    setup: Callable
    downloads: tuple[str, ...] = ()


def case(workload, features=(), tolerance=1e-9, downloads=()):
    """Register a function that builds its data and returns the zero-argument call to time.

    That call returns an array to compare with sanguine's output. `tolerance` bounds the largest
    difference, relative to the reference value or to 1, whichever is greater. `downloads` names the
    files of `downloads.py` that the case reads.
    """

    def register(setup):
        home = setup.__module__.rsplit(".", 1)[-1]
        module = features[0].split(".")[0] if features else home
        if setup.__name__ in REGISTRY:
            raise ValueError(f"two cases are named {setup.__name__}")
        REGISTRY[setup.__name__] = Case(setup.__name__, module, tuple(features), workload, tolerance, setup, tuple(downloads))
        return setup

    return register


for info in pkgutil.iter_modules(__path__):
    importlib.import_module(f"{__name__}.{info.name}")
