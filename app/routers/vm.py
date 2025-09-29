from fastapi import APIRouter, Request, Query
import time
import requests
from app.config import PROM_URL, HEADERS
from app.queries.vm_queries import QUERIES_VM

router = APIRouter(prefix="/api/v1/vm-summary", tags=["VM Summary"])

@router.get("")
def get_vm_summary(request: Request, job: str = Query(..., description="Target job name")):
    try:
        end = time.time()
        start = end - 300  # last 5 min window
        step = request.query_params.get("step", "30s")

        vm_summary = {}

        for metric_name, query_template in QUERIES_VM.items():
            query = query_template.format(job=job)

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

                value = None
                if r.get("values"):
                    value = r["values"][-1][1]  # last value
                elif r.get("value"):
                    value = r["value"][1]

                if instance not in vm_summary:
                    vm_summary[instance] = {
                        "instance": instance,
                        "nodename": nodename,
                        "cpu": None,
                        "memory": None,
                        "io": None,
                        "irq": None,
                        "uptime": None,
                    }

                vm_summary[instance][metric_name] = float(value) if value else None

        return {"vm": list(vm_summary.values())}

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}
