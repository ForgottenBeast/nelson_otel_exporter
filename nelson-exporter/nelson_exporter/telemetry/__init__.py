import requests
from logging import getLogger
from functools import partial
from .rules import rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8
from opentelemetry.metrics import get_meter
from .utils import check_appropriate, get_data
from opentelemetry.metrics import CallbackOptions

service_name = "nelson-exporter"
logger = getLogger(__name__)


def observe(
    options: CallbackOptions,
    rule_name,
    rule_func,
    session,
    config,
    prometheus_server,
    loki_server,
):
    result = []
    for metric in config["metrics"]:
        if check_appropriate(rule_name, metric):
            result.append(
                rule_func(
                    get_data(
                        prometheus_server,
                        session,
                        metric["query_string"],
                        metric["evaluation_window_seconds"],
                        metric["step"],
                    ),
                    metric["name"],
                )
            )

    for log in config["logs"]:
        if check_appropriate(rule_name, log):
            result.append(
                rule_func(
                    get_data(
                        loki_server,
                        session,
                        log["query_string"],
                        log["evaluation_window_seconds"],
                        query_type="loki",
                    ),
                    log["name"],
                )
            )

    return result


def configure_rules(config, prometheus_server, loki_server):
    session = requests.Session()

    meter = get_meter(service_name)

    meter.create_observable_gauge(
        name="nelson_exporter_rule1",
        callbacks=[
            partial(
                observe,
                rule_name="rule1",
                rule_func=rule1,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule1 violations",
    )

    meter.create_observable_gauge(
        name="nelson_exporter_rule2",
        callbacks=[
            partial(
                observe,
                rule_name="rule2",
                rule_func=rule2,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule2 violations, 1 is 3stddev above the mean, -1 is below",
    )

    meter.create_observable_gauge(
        name="nelson_exporter_rule3",
        callbacks=[
            partial(
                observe,
                rule_name="rule3",
                rule_func=rule3,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule3 violations, 1 is upward trend, 2 is downward trend",
    )

    meter.create_observable_gauge(
        name="nelson_exporter_rule4",
        callbacks=[
            partial(
                observe,
                rule_name="rule4",
                rule_func=rule4,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule4 violations, alternating directions",
    )
    meter.create_observable_gauge(
        name="nelson_exporter_rule5",
        callbacks=[
            partial(
                observe,
                rule_name="rule5",
                rule_func=rule5,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule5 violations, two points or beyond 2stddev, 1 is above, -1 is below",
    )
    meter.create_observable_gauge(
        name="nelson_exporter_rule6",
        callbacks=[
            partial(
                observe,
                rule_name="rule6",
                rule_func=rule6,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule6 violations, 4 points or beyond 1stddev, 1 is above, -1 is below",
    )
    meter.create_observable_gauge(
        name="nelson_exporter_rule7",
        callbacks=[
            partial(
                observe,
                rule_name="rule7",
                rule_func=rule7,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule7 violations, 15 points within 1stddev",
    )
    meter.create_observable_gauge(
        name="nelson_exporter_rule8",
        callbacks=[
            partial(
                observe,
                rule_name="rule8",
                rule_func=rule8,
                session=session,
                config=config,
                prometheus_server=prometheus_server,
                loki_server=loki_server,
            )
        ],
        description="rule8 violations, 8 points jumping around the mean beyond 1stddev",
    )
