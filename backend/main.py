from fastapi import FastAPI, HTTPException, Request
from backend.utils import get_cpu_usage, restart_service

app = FastAPI()

API_KEY = "CHANGE_ME"

def auth(request: Request):
    key = request.headers.get("x-api-key")
    if key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

@app.get("/check_cpu")
async def check_cpu(server: str, request: Request):
    auth(request)
    usage = get_cpu_usage(server)
    return {"server": server, "cpu_percent": usage}

@app.post("/restart_service")
async def api_restart(payload: dict, request: Request):
    auth(request)
    service = payload.get("service")
    if not service:
        raise HTTPException(400, "service name required")
    result = restart_service(service)
    return {"service": service, "status": result}

@app.post("/webhook")
async def grafana_webhook(request: Request):
    auth(request)
    data = await request.json()
    # TODO: parse alert and push into vector DB or notify via LangChain Agent
    return {"status": "received"}
