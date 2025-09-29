from fastapi import APIRouter, Request, Query
import time
import requests
from app.config import PROM_URL, HEADERS
from app.utils.query_builder import build_query_alerts
from app.utils.time_utils import to_unix
from app.utils.http_client import fetch_prometheus_data
from app.queries import vm_queries,node_queries

router = APIRouter(prefix="/api/v1/node-summary", tags=["Node Summary"])

@router.get("")
def get_nodes_summary(request: Request):
    try:
        end = time.time()
        start = end - 300  # last 5 min window
        step = request.query_params.get("step", "30s")

        node_summary = {}

        for metric_name, query in node_queries.NODE_QUERIES.items():
            params = {
                "query": query,
                "start": start,
                "end": end,
                "step": step,
            }

            resp = requests.get(PROM_URL, headers=HEADERS, params=params, timeout=60)
            resp.raise_for_status()
            results = resp.json()["data"]["result"]

            for r in results:
                labels = r.get("metric", {})
                instance = labels.get("instance", "unknown")
                nodename = labels.get("nodename", instance)

                # take the latest value in the range
                value = None
                if r.get("values"):
                    value = r["values"][-1][1]
                elif r.get("value"):
                    value = r["value"][1]

                if instance not in node_summary:
                    node_summary[instance] = {
                        "instance": instance,
                        "nodename": nodename,
                        "memory": None,
                        "cpu": None,
                        "disk": None,
                        "uptime": None,
                    }

                node_summary[instance][metric_name] = float(value) if value else None

        return {"nodes": list(node_summary.values())}

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}