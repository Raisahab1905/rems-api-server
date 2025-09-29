from typing import Optional

def build_query_alerts(base: str = "ALERTS", labels: Optional[dict] = None) -> str:
    if not labels:
        return f"{base}{{}}"
    label_str = ",".join(f'{key}="{val}"' for key, val in labels.items())
    return f"{base}{{{label_str}}}"
