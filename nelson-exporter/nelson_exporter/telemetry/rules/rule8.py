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
        if i < 8:
            continue

        total_above = 0
        total_below = 0
        for point in values[i - 8 : i]:
            if point > upper_bound:
                total_above += 1
            elif point < lower_bound:
                total_below += 1
            else:
                break
        if (
            total_above + total_below == 8
        ):  # all points accounted for and all of them outside the single stddev band
            logger.info(
                "rule8 violation observed on {metric_name}: 8 values alternating around the mean beyond 1 stddev",
                extra={"metric": metric_name},
            )
            return Observation(1, attributes=attributes)

    return Observation(0, attributes=attributes)
