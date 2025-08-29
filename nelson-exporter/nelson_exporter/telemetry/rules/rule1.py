import numpy as np
from opentelemetry.metrics import Observation

def rule1(data, metric_name):
    attributes = {"metric":metric_name}
    values = np.array([float(v) for _, v in data])
    mean = np.mean(values)
    stddev = np.std(values, ddof=1)

    max_val = mean + 3 * stddev
    min_val = mean - 3 * stddev

    if any( v > max_val or v < min_val for v in values):
        return Observation(1, attributes = attributes)

    return Observation(0, attributes = attributes)
