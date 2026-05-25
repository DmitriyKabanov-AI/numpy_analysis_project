import logging
import numpy as np

def setup_logger():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    return logging.getLogger(__name__)

def validate_numeric(arr, name="array"):
    if not isinstance(arr, np.ndarray):
        raise TypeError(f"{name} must be a numpy array")
    if arr.size == 0:
        raise ValueError(f"{name} is empty")
