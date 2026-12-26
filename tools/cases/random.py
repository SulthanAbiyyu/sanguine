import numpy as np

from cases import case


@case("100000 normal draws, then 100000 uniform draws, from one seeded generator", tolerance=1e-14)
def random_state():
    def work():
        r = np.random.RandomState(1)
        return np.concatenate([r.randn(100_000), r.random_sample(100_000)])

    return work
