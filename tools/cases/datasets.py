import numpy as np
from sklearn import datasets

from cases import case

@case("100000 rows, 10 columns, 5 blobs", features=['datasets.make_blobs'], tolerance=1e-12)
def make_blobs():
    pass
    return lambda: datasets.make_blobs(100_000, 10, centers=5, random_state=0)[0]
