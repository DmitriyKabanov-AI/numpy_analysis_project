import numpy as np
import pytest
from src.stats import sample_mean, sample_var, pearson_corr

def test_sample_mean():
    arr = np.array([[1,2],[3,4]])
    assert np.allclose(sample_mean(arr), [2,3])

def test_pearson_corr_perfect():
    x = np.array([1,2,3,4])
    y = np.array([2,4,6,8])
    assert pearson_corr(x, y) == 1.0

def test_pearson_corr_uncorrelated():
    x = np.array([1,2,3,4])
    y = np.array([5,4,3,2])
    assert np.isclose(pearson_corr(x, y), -1.0, atol=1e-10)
