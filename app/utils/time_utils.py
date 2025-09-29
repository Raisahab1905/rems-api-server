from datetime import datetime, timezone
from app.config import BUSINESS_TZ

def to_unix(ts: str) -> float:
    dt = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
    dt_local = dt.replace(tzinfo=BUSINESS_TZ)
    dt_utc = dt_local.astimezone(timezone.utc)
    return dt_utc.timestamp()
