const BASE_URL = "https://agent-safe-reader.agenttrustgate.workers.dev";

export async function readCleanMarkdown(targetUrl, auth = null) {
  const endpoint = `${BASE_URL}/read?url=${encodeURIComponent(targetUrl)}`;
  const headers = auth
    ? {
        "X-Agent-Wallet": auth.wallet,
        "X-Agent-Signature": auth.signature,
        "X-Agent-Timestamp": String(auth.timestamp),
        "X-Agent-Nonce": auth.nonce || ""
      }
    : {};
  const response = await fetch(endpoint, { headers });
  return { status: response.status, safety: response.headers.get("X-Agent-Safety"), body: await response.text() };
}
