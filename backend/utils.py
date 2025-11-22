import random

def get_cpu_usage(server: str) -> float:
    # Replace with real Prometheus/Grafana API call
    return round(random.uniform(10, 90), 2)

def restart_service(service: str) -> str:
    # Replace with subprocess.run or API call
    return f"{service} restarted"
