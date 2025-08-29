from .utils import consecutive_beyond_stddev
import numpy as np


def rule(data, metric_name):
    values = np.array([float(v) for _, v in data])
    return consecutive_beyond_stddev(values, 4, 1, "rule6", metric_name)
