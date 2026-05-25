import numpy as np
from src.la import eigenvalues_sorted

def test_eigenvalues_sorted_real():
    A = np.array([[2, 0], [0, 1]])
    ev = eigenvalues_sorted(A)
    assert np.allclose(ev, [2, 1])
