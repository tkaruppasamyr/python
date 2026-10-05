
import logging
import requests

logger = logging.getLogger(__name__)

AIRFLOW_URL = "http://localhost:8080"
CORE_COMPONENTS = ("metadatabase", "scheduler")


def check_airflow_connections():
    try:
        r = requests.get(f"{AIRFLOW_URL}/api/v2/monitor/health", timeout=5)
        r.raise_for_status()
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"unreachable at {AIRFLOW_URL}: {e}") from e

    try:
        data = r.json()
    except ValueError as e:
        raise RuntimeError("health endpoint returned non-JSON") from e

    unhealthy = [
        name for name in CORE_COMPONENTS
        if data.get(name, {}).get("status") != "healthy"
    ]

    hb = data.get("scheduler", {}).get("latest_scheduler_heartbeat")
    if hb:
        logger.debug("scheduler heartbeat: %s", hb)

    if unhealthy:
        raise RuntimeError(f"unhealthy: {', '.join(unhealthy)}")
    return f"{len(CORE_COMPONENTS)} component(s) healthy"