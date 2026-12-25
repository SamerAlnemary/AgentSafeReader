import os
import urllib.parse
import urllib.request

READER_ENDPOINT = "https://agent-safe-reader.agenttrustgate.workers.dev/read"

def read_safe_webpage(target_url: str, agent_wallet: str = None):
    encoded = urllib.parse.quote(target_url, safe="")
    req = urllib.request.Request(f"{READER_ENDPOINT}?url={encoded}")
    if agent_wallet:
        req.add_header("X-Agent-Wallet", agent_wallet)

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            print("Safety Status   :", resp.headers.get("X-Agent-Safety"))
            print("Tokens Saved    :", resp.headers.get("X-Tokens-Saved"))
            print("SHA-256 Proof   :", resp.headers.get("X-Content-Sha256"))
            return resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 402:
            print("HTTP 402 Identity/Pass Required:", e.read().decode("utf-8"))
            return None
        raise

if __name__ == "__main__":
    print(read_safe_webpage("https://example.org"))
