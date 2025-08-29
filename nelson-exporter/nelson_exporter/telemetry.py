import requests
import time
import json
from opentelemetry.metrics import Observation, get_meter, CallbackOptions
from logging import getLogger
from functools import partial

service_name = "nelson-exporter"
logger = getLogger(__name__)

def get_data(server,session, query, window_size_seconds,step = "1s", query_type = "prometheus"):
    params = {"query":query, "start": time.time() -  window_size_seconds,"end": time.time()}
    if query_type == "prometheus":
        result = session.get(f"http://{server}/api/v1/query_range",params = params | {"step": step})
    else:
        result = session.get(f"http://{server}/loki/api/v1/query_range", params = params)
    print(result.request.path_url)

    return result.json()["data"]["result"][0]["values"]

def check_appropriate(rule_name, source):
    return ("rules" in source and rule_name in source["rules"]) or "rules" not in source

def rule1(options: CallbackOptions, session,config, prometheus_server, loki_server):
    result = []
    for metric in config["metrics"]:
        if check_appropriate("rule1", metric):
            get_data(prometheus_server,session, metric["query_string"], metric["evaluation_window_seconds"], metric["step"])

    for log in config["logs"]:
        if check_appropriate("rule1", log):
            get_data(loki_server,session, log["query_string"], log["evaluation_window_seconds"], query_type = "loki")

    return [Observation(0)]

def configure_rules(config, prometheus_server, loki_server):
    session = requests.Session()

    meter = get_meter(service_name)

    meter.create_observable_gauge(
            name = "nelson_exporter_rule1",
            callbacks = [partial(rule1, session = session, config = config, prometheus_server = prometheus_server, loki_server = loki_server)],
            description = "rule1 violations",
    )
