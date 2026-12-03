import numpy as np


def numpy_stats():
    arr = np.array([3, 7, 1, 9, 4])
    return {"mean": float(arr.mean()), "std": float(arr.std()), "max": int(arr.max())}
