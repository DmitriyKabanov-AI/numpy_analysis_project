import numpy as np

def max_displacement(walks):
    return np.max(np.abs(walks), axis=1)

def final_position(walks):
    return walks[:, -1]

def hitting_time(walks, threshold=5):
    mask = np.abs(walks) >= threshold
    hit = np.argmax(mask, axis=1)
    hit[~np.any(mask, axis=1)] = np.inf
    return hit
