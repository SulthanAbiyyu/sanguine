import numpy as np
from sklearn import kernel_approximation

from cases import case

@case("20000 rows, 20 columns, 300 rows picked", features=['kernel_approximation.Nystroem'], tolerance=1e-7)
def Nystroem():
    x = np.random.RandomState(0).standard_normal((20000, 20))
    return lambda: kernel_approximation.Nystroem(n_components=300, random_state=0).fit(x).transform(x)
