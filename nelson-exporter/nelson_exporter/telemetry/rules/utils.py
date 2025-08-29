from logging import getLogger
from opentelemetry.metrics import Observation
import numpy as np

logger = getLogger(__name__)


def consecutive_beyond_stddev(
    values, min_consecutive, max_stddev, rulename, metric_name
):
    attributes = {"metric": metric_name}
    mean = np.mean(values)
    stddev = np.std(values, ddof=1)

    max_val = mean + (max_stddev * stddev)
    min_val = mean - (max_stddev * stddev)

    for i, v in enumerate(values):
        if i < min_consecutive:
            continue
        if all(x > max_val for x in values[i - min_consecutive : i]):
            logger.info(
                f"{rulename} violation observed on {metric_name}: {v} and {values[i - min_consecutive : i]} against {max_val} or {min_val}",
                extra={
                    "mean": mean,
                    "max_val": max_val,
                    "min_val": min_val,
                    "metric": metric_name,
                },
            )
            return Observation(1, attributes=attributes)
        elif all(v < min_val for v in values[i - min_consecutive : i]):
            logger.info(
                f"{rulename} violation observed on {metric_name}: {v} and {values[i - min_consecutive : i]} against {max_val} or {min_val}",
                extra={
                    "mean": mean,
                    "max_val": max_val,
                    "min_val": min_val,
                    "metric": metric_name,
                },
            )
            return Observation(-1, attributes=attributes)

    return Observation(0, attributes=attributes)
