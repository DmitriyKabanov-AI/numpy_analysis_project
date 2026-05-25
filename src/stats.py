import numpy as np

def sample_mean(arr):
    return np.mean(arr, axis=0)

def sample_var(arr, ddof=1):
    return np.var(arr, axis=0, ddof=ddof)

def pearson_corr(x, y):
    x_centered = x - np.mean(x)
    y_centered = y - np.mean(y)
    r_num = np.sum(x_centered * y_centered)
    r_den = np.sqrt(np.sum(x_centered**2) * np.sum(y_centered**2))
    return r_num / r_den

def correlation_matrix(X):
    X_centered = X - np.mean(X, axis=0)
    cov = X_centered.T @ X_centered / (X.shape[0] - 1)
    std = np.sqrt(np.diag(cov))
    corr = cov / np.outer(std, std)
    return corr
