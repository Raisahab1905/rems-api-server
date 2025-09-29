import os
from zoneinfo import ZoneInfo

# Prometheus configuration
PROM_URL = os.getenv("PROM_URL", "https://vm.k8s.opstree.dev/select/0/prometheus/api/v1/query_range")
HEADERS = {
    "Accept": "application/json",
    "User-Agent": "fastapi-client"
}

# Business timezone
BUSINESS_TZ_STR = os.getenv("BUSINESS_TZ", "Asia/Kolkata")
BUSINESS_TZ = ZoneInfo(BUSINESS_TZ_STR)
