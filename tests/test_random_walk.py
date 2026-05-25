import numpy as np
from src.random_walk import max_displacement, final_position

def test_max_displacement_shape():
    walks = np.random.randn(5, 10)
    disp = max_displacement(walks)
    assert disp.shape == (5,)

def test_final_position():
    walks = np.array([[1,2,3],[4,5,6]])
    pos = final_position(walks)
    assert np.array_equal(pos, [3,6])
