from langchain.tools import BaseTool
import requests
from assistant.config import MCP_API_URL, OPENAI_API_KEY

class CheckCpuTool(BaseTool):
    name = "check_cpu"
    description = "Get current CPU usage for a server."

    def _run(self, server: str) -> str:
        resp = requests.get(f"{MCP_API_URL}/check_cpu", params={"server": server},
                            headers={"x-api-key": OPENAI_API_KEY})
        data = resp.json()
        return f"Server {data['server']} CPU: {data['cpu_percent']}%"

    async def _arun(self, server: str) -> str:
        return self._run(server)
