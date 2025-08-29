import numpy as np
from logging import getLogger
from opentelemetry.metrics import Observation

logger = getLogger(__name__)


def rule(data, metric_name):
    attributes = {"metric": metric_name}
    values = np.array([float(v) for _, v in data])
    total_increasing = 0
    total_decreasing = 0

    for i, v in enumerate(values):
        if i == 0:
            continue
        if v > values[i - 1]:
            total_increasing += 1
            total_decreasing = 0
            if total_increasing >= 6:
                logger.info(
                    f"rule3 violation observed on {metric_name}: upward trend",
                    extra={"metric": metric_name},
                )
                return Observation(1, attributes=attributes)
        elif v < values[i - 1]:
            total_increasing = 0
            total_decreasing += 1
            if total_decreasing >= 6:
                logger.info(
                    f"rule3 violation observed on {metric_name}: downward trend",
                    extra={"metric": metric_name},
                )
                return Observation(-1, attributes=attributes)
        else:
            total_increasing = 0
            total_decreasing = 0
    return Observation(0, attributes=attributes)
