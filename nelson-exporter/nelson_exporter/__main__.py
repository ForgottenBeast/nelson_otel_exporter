from observlib import configure_telemetry
import time
import os
from .telemetry import configure_rules
import argparse
import yaml

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-c",
        "--config",
        action="store",
        help="config file",
        dest="config",
        required=True,
    )
    parser.add_argument(
        "-d",
        "--devmode",
        action="store_true",
        help="enable debug mode, increase telemetry",
        dest="debug",
    )
    parser.add_argument(
        "-p",
        "--prometheus-server",
        action="store",
        help="ip:port",
        default="localhost:9001",
        dest="prometheus",
    )
    parser.add_argument(
        "-l",
        "--loki",
        action="store",
        help="ip:port",
        default="localhost:3100",
        dest="loki",
    )

    args = parser.parse_args()


    attrs = {}
    sample_rate = 5
    if args.debug:
        attrs = {"environment":"dev"}
        sample_rate = 100

    pyroscope_server = None
    if args.debug:
        pyroscope_server = os.environ.get("PYROSCOPE_DEV_SERVER")
    else:
        pyroscope_server = os.environ.get("PYROSCOPE_SERVER")
        
    configure_telemetry(
        "nelson_rules_exporter",
        os.environ["OTEL_SERVER"],
        pyroscope_server,
        sample_rate,
        resource_attrs = attrs,
    )

    with open(args.config) as fh:
        config = yaml.safe_load(fh.read())
        configure_rules(config, args.prometheus, args.loki)
    while True:
        time.sleep(1)
