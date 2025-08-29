import numpy as np
from logging import getLogger
from opentelemetry.metrics import Observation

logger = getLogger(__name__)


def rule(data, metric_name):
    attributes = {"metric": metric_name}
    values = np.array([float(v) for _, v in data])
    last_direction = None
    total_oscillations = 0

    for i, v in enumerate(values):
        if i == 0:
            continue
        if v > values[i - 1]:
            if last_direction == "down":
                total_oscillations += 1
            else:
                total_oscillations = 0
            last_direction = "up"
        elif v < values[i - 1]:
            if last_direction == "up":
                total_oscillations += 1
            else:
                total_oscillations = 0
            last_direction = "down"
        else:
            last_direction = None
            total_oscillations = 0

        if total_oscillations >= 14:
            logger.info(
                f"rule4 violation detected on {metric_name}, too many oscillations",
                extra={"metric": metric_name},
            )
            return Observation(1, attributes=attributes)

    return Observation(0, attributes=attributes)
