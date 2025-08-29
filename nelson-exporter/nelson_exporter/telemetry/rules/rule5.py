import numpy as np
from logging import getLogger
from opentelemetry.metrics import Observation

logger = getLogger(__name__)

def rule(data, metric_name):
    attributes = {"metric":metric_name}
    values = np.array([float(v) for _, v in data])
    mean = np.mean(values)
    stddev = np.std(values, ddof=1)

    max_val = mean + 2 * stddev
    min_val = mean - 2 * stddev

    for i, v in enumerate(values):
        if i == 0:
            continue
        if v > max_val and values[i-1] > max_val:
            logger.info(f"rule5 violation observed on {metric_name}: {v} and {values[i-1]} against {max_val} or {min_val}", extra = {"mean":mean, "max_val":max_val, "min_val":min_val, "metric":metric_name})
            return Observation(1, attributes = attributes)
        elif v < min_val and values[i-1] < min_val:
            logger.info(f"rule5 violation observed on {metric_name}: {v} and {values[i-1]} against {max_val} or {min_val}", extra = {"mean":mean, "max_val":max_val, "min_val":min_val, "metric":metric_name})
            return Observation(-1, attributes = attributes)

    return Observation(0, attributes = attributes)
