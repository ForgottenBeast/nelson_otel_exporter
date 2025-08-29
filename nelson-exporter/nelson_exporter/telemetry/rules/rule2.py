import numpy as np
from opentelemetry.metrics import Observation

def rule2(data, metric_name):
    attributes = {"metric":metric_name}
    values = np.array([float(v) for _, v in data])
    mean = np.mean(values)

    total_above = 0
    total_below = 0

    last = None

    for v in values:
        if last == None:
            if v > mean:
                total_above = 1
                last = "above"
            elif v < mean:
                total_below = 1
                last = "below"
        elif last == "above":
            if v > mean:
                total_above += 1
                if total_above >= 9:
                    return Observation(1, attributes = attributes)
            elif v < mean:
                total_above = 0
                total_below = 1
                last = "below"
            else: #at the mean
                last = None
                total_above = 0
                total_below = 0
        elif last == "below":
            if v < mean:
                total_below += 1
                if total_below >= 9:
                    return Observation(-1, attributes = attributes | {"status":"below the mean"})
            elif v > mean:
                total_below = 0
                total_above = 1
                last = "above"
            else:
                last = None
                total_above = 0
                total_below = 0

    return Observation(0, attributes = attributes)
