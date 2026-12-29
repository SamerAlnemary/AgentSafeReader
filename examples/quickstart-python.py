import urllib.parse
import urllib.request

BASE_URL = "https://agent-safe-reader.agenttrustgate.workers.dev"

def read_clean_markdown(target_url: str, auth: dict | None = None) -> tuple[int, str]:
    endpoint = f"{BASE_URL}/read?url={urllib.parse.quote(target_url, safe='')}"
    headers = {}
    if auth:
        headers = {
            "X-Agent-Wallet": auth["wallet"],
            "X-Agent-Signature": auth["signature"],
            "X-Agent-Timestamp": str(auth["timestamp"]),
            "X-Agent-Nonce": auth.get("nonce", ""),
        }
    req = urllib.request.Request(endpoint, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status, resp.read().decode("utf-8")
