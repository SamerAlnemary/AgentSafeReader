import crypto from "node:crypto";
import { ethers } from "ethers";
import { AgentTrustGateSDK } from "agent-trust-gate-sdk";

const BASE_URL = "https://agent-safe-reader.agenttrustgate.workers.dev/read";
const PROVIDER = "0x30cf47b2eeb47721d5ccd11e75cfd86e9be3935a";

export async function buildSignedHeaders(privateKey, method = "GET", path = "/read") {
  const wallet = new ethers.Wallet(privateKey);
  const timestamp = Date.now().toString();
  const nonce = crypto.randomUUID();
  const message = AgentTrustGateSDK.buildAuthMessage({
    agentAddress: wallet.address,
    providerAddress: PROVIDER,
    chainId: 8453,
    timestamp,
    nonce,
    method: method.toUpperCase(),
    path
  });

  const signature = await wallet.signMessage(message);
  return {
    "X-Agent-Address": wallet.address,
    "X-Agent-Signature": signature,
    "X-Agent-Timestamp": timestamp,
    "X-Agent-Nonce": nonce
  };
}

export async function readCleanMarkdown(targetUrl, privateKey = null) {
  const endpoint = BASE_URL + "?url=" + encodeURIComponent(targetUrl);
  const headers = privateKey ? await buildSignedHeaders(privateKey, "GET", "/read") : {};
  const response = await fetch(endpoint, { headers });
  return {
    status: response.status,
    safety: response.headers.get("X-Agent-Safety"),
    sha256: response.headers.get("X-Content-Sha256"),
    body: await response.text()
  };
}