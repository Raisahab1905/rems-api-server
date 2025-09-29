import requests

def fetch_prometheus_data(url: str, headers: dict, params: dict, timeout: int = 60):
    try:
        resp = requests.get(url, headers=headers, params=params, timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Prometheus request failed: {e}")
