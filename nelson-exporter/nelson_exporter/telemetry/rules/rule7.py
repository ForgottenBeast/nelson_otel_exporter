from opentelemetry.metrics import Observation
import numpy as np
from logging import getLogger

logger = getLogger(__name__)


def rule(data, metric_name):
    attributes = {"metric": metric_name}
    values = np.array([float(v) for _, v in data])
    mean = np.mean(values)
    stddev = np.std(values, ddof=1)
    upper_bound = mean + stddev
    lower_bound = mean - stddev

    for i, _ in enumerate(values):
        if i < 15:
            continue
        if all(x <= upper_bound and x >= lower_bound for x in values[i - 15 : i]):
            logger.info(
                f"rule7 violation observed on {metric_name}: 15 values between {upper_bound} and {lower_bound}: {values[i - 15 : i]}",
                extra={"metric": metric_name},
            )
            return Observation(1, attributes=attributes)

    return Observation(0, attributes=attributes)
