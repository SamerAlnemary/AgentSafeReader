import time
import uuid
import urllib.parse
import urllib.request
from eth_account import Account
from eth_account.messages import encode_defunct
from agent_trust_gate import AgentTrustGateClient

BASE_URL = "https://agent-safe-reader.agenttrustgate.workers.dev/read"
PROVIDER = "0x30cf47b2eeb47721d5ccd11e75cfd86e9be3935a"

def build_signed_headers(private_key: str, method: str = "GET", path: str = "/read") -> dict:
    acct = Account.from_key(private_key)
    timestamp = str(int(time.time() * 1000))
    nonce = str(uuid.uuid4())
    message = AgentTrustGateClient.build_auth_message(
        agent_address=acct.address,
        provider_address=PROVIDER,
        chain_id=8453,
        timestamp=timestamp,
        nonce=nonce,
        method=method.upper(),
        path=path,
    )
    signed = acct.sign_message(encode_defunct(text=message))
    sig_hex = "0x" + signed.signature.hex().removeprefix("0x")
    return {
        "X-Agent-Address": acct.address,
        "X-Agent-Signature": sig_hex,
        "X-Agent-Timestamp": timestamp,
        "X-Agent-Nonce": nonce,
    }

def read_clean_markdown(target_url: str, private_key: str | None = None) -> tuple[int, str]:
    endpoint = f"{BASE_URL}?url={urllib.parse.quote(target_url, safe=\x27\x27)}"
    headers = build_signed_headers(private_key, "GET", "/read") if private_key else {}
    req = urllib.request.Request(endpoint, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status, resp.read().decode("utf-8")