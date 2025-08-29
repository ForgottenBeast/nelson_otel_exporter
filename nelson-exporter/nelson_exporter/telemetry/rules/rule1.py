from opentelemetry.metrics import Observation, get_meter, CallbackOptions
from nelson_exporter.telemetry.utils import get_data, check_appropriate

def rule1(options: CallbackOptions, session,config, prometheus_server, loki_server):
    result = []
    for metric in config["metrics"]:
        if check_appropriate("rule1", metric):
            get_data(prometheus_server,session, metric["query_string"], metric["evaluation_window_seconds"], metric["step"])

    for log in config["logs"]:
        if check_appropriate("rule1", log):
            get_data(loki_server,session, log["query_string"], log["evaluation_window_seconds"], query_type = "loki")

    return [Observation(0)]


