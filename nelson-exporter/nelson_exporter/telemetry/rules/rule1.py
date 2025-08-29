import numpy as np
from logging import getLogger
from opentelemetry.metrics import Observation

logger = getLogger(__name__)


def rule(data, metric_name):
    attributes = {"metric": metric_name}
    values = np.array([float(v) for _, v in data])
    mean = np.mean(values)
    stddev = np.std(values, ddof=1)

    max_val = mean + 3 * stddev
    min_val = mean - 3 * stddev

    if any(v > max_val or v < min_val for v in values):
        logger.info(
            f"rule1 violation observed on {metric_name} against {max_val} or {min_val}",
            extra={
                "mean": mean,
                "max_val": max_val,
                "min_val": min_val,
                "metric": metric_name,
            },
        )
        return Observation(1, attributes=attributes)

    return Observation(0, attributes=attributes)
