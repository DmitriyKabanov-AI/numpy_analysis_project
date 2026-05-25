import numpy as np

def eigenvalues_sorted(A):
    eigvals = np.linalg.eigvals(A)
    return np.sort(eigvals.real)[::-1]

def svd_analysis(X):
    U, s, Vt = np.linalg.svd(X, full_matrices=False)
    return s

def pseudoinverse(A):
    return np.linalg.pinv(A)
