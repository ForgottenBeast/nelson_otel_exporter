import requests
import time
import json
from opentelemetry.metrics import Observation, get_meter, CallbackOptions
from logging import getLogger
from functools import partial

service_name = "nelson-exporter"
logger = getLogger(__name__)

def normalize(data):
    result = []
    return


def get_data(server, query, window_size_seconds, query_type = "prometheus"):
    global session
    params = {"query":query, "start": time.time() -  window_size_seconds,"end": time.time()}
    if query_type == "prometheus":
        result = session.get(f"http://{server}/api/v1",params = params)
    else:
        result = session.get(f"http://{server}/loki/api/v1/query_range", params = params)

    return normalize(json.loads(result))

def rule1(options: CallbackOptions, session,config, prometheus_server, loki_server):
    return [Observation(0)]

def configure_rules(config, prometheus_server, loki_server):
    session = requests.Session()

    meter = get_meter(service_name)

    meter.create_observable_gauge(
            name = "nelson_exporter_rule1",
            callbacks = [partial(rule1, session = session, config = config, prometheus_server = prometheus_server, loki_server = loki_server)],
            description = "rule1 violations",
    )
