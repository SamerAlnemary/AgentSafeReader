// Quickstart: Calling AgentSafeReader from Node.js / AI Agent
const READER_ENDPOINT = "https://" + "agent-safe-reader.agenttrustgate.workers.dev/read";

async function readSafeWebpage(targetUrl, agentWallet = null) {
  const headers = {};
  if (agentWallet) headers["X-Agent-Wallet"] = agentWallet;

  const res = await fetch(`${READER_ENDPOINT}?url=${encodeURIComponent(targetUrl)}`, { headers });
  console.log("Safety Attestation :", res.headers.get("X-Agent-Safety"));
  console.log("Tokens Saved       :", res.headers.get("X-Tokens-Saved"));
  console.log("Access Mode        :", res.headers.get("X-Access-Mode"));

  if (res.status === 402) {
    const challenge = await res.json();
    console.log("402 Payment/Identity Challenge:", challenge);
    return null;
  }
  return await res.text();
}

readSafeWebpage("https://example.org").then(console.log);
