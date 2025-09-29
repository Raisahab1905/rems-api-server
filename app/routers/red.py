from fastapi import APIRouter, Request, Query
import time
import requests
from app.config import PROM_URL, HEADERS
from app.utils.query_builder import build_query_alerts
from app.utils.time_utils import to_unix
from app.utils.http_client import fetch_prometheus_data
from app.queries import vm_queries
from app.queries import red_queries
from typing import Optional,List

router = APIRouter(prefix="/api/v1/red-metrics", tags=["RED Metrics"])

@router.get("")
def get_red_metrics(
    application_group: str,
    service_name: str,
    metrics: List[str] = Query(...)
):
    try:
        end = time.time()
        start = end - 300
        step = "30s"

        results = {}
        for metric in metrics:
            query_template = red_queries.RED_QUERIES.get(metric)
            if not query_template:
                results[metric] = {"error": "Unsupported metric"}
                continue

            query = query_template.format(
                application_group=application_group,
                service_name=service_name
            )

            params = {"query": query, "start": start, "end": end, "step": step}

            try:
                resp = requests.get(PROM_URL, headers=HEADERS, params=params, timeout=60)
                resp.raise_for_status()
                data = resp.json()["data"]["result"]

                metric_values = []
                for r in data:
                    if r.get("values"):
                        metric_values.append({
                            "labels": r.get("metric", {}),
                            "value": float(r["values"][-1][1])
                        })
                    elif r.get("value"):
                        metric_values.append({
                            "labels": r.get("metric", {}),
                            "value": float(r["value"][1])
                        })

                results[metric] = metric_values

            except requests.exceptions.RequestException as e:
                results[metric] = {"error": str(e)}

        return {
            "application_group": application_group,
            "service_name": service_name,
            "metrics": results
        }

    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}