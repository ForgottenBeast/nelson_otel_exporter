import requests
import time
from logging import getLogger
from functools import partial
from .rules import rule1

service_name = "nelson-exporter"
logger = getLogger(__name__)

def configure_rules(config, prometheus_server, loki_server):
    session = requests.Session()

    meter = get_meter(service_name)

    meter.create_observable_gauge(
            name = "nelson_exporter_rule1",
            callbacks = [partial(rule1, session = session, config = config, prometheus_server = prometheus_server, loki_server = loki_server)],
            description = "rule1 violations",
    )
