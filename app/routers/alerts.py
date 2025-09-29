from fastapi import APIRouter, Request, Query
import time
from app.config import PROM_URL, HEADERS
from app.utils.query_builder import build_query_alerts
from app.utils.time_utils import to_unix
from app.utils.http_client import fetch_prometheus_data

router = APIRouter(prefix="/api/v1/alerts", tags=["Alerts"])

@router.get("")
def get_recent_alerts(request: Request):
    end = time.time()
    start = end - 300
    labels = {k: v for k, v in request.query_params.items() if k not in ["start", "end", "step"]}
    query = build_query_alerts(labels=labels)

    params = {"query": query, "start": start, "end": end, "step": request.query_params.get("step", "5s")}
    try:
        data = fetch_prometheus_data(PROM_URL, HEADERS, params, timeout=120)
        return {"alerts": data}
    except RuntimeError as e:
        return {"error": str(e)}

@router.get("/range")
def get_alerts_range(
    request: Request,
    start: str = Query(..., description="Start time YYYY-MM-DD HH:MM:SS"),
    end: str = Query(..., description="End time YYYY-MM-DD HH:MM:SS"),
    step: str = Query("5s", description="Query resolution step"),
):
    try:
        start_unix = to_unix(start)
        end_unix = to_unix(end)
        if end_unix <= start_unix:
            return {"error": "End time must be greater than start time"}

        labels = {k: v for k, v in request.query_params.items() if k not in ["start", "end", "step"]}
        query = build_query_alerts(labels=labels)
        params = {"query": query, "start": start_unix, "end": end_unix, "step": step}

        data = fetch_prometheus_data(PROM_URL, HEADERS, params, timeout=60)
        return {"alerts": data}
    except ValueError:
        return {"error": "Invalid time format. Use YYYY-MM-DD HH:MM:SS"}
    except RuntimeError as e:
        return {"error": str(e)}
