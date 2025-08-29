import time


def get_data(
    server, session, query, window_size_seconds, step="1s", query_type="prometheus"
):
    params = {
        "query": query,
        "start": time.time() - window_size_seconds,
        "end": time.time(),
    }
    if query_type == "prometheus":
        result = session.get(
            f"http://{server}/api/v1/query_range", params=params | {"step": step}
        )
    else:
        result = session.get(f"http://{server}/loki/api/v1/query_range", params=params)
    return result.json()["data"]["result"][0]["values"]


def check_appropriate(rule_name, source):
    return ("rules" in source and rule_name in source["rules"]) or "rules" not in source
