# 04 - PROTOCOL INTEGRATION CONTRACT (AgentTrustGate v3.0)
Version: 1.0.0-Baseline | Network: Base Mainnet (Chain ID: 8453)

## 1. Verified Contract & Oracle Endpoints
- Core Contract: 0x3db1C9EAC03636C3738864e9Ee5275FB8035b148
- Chainlink ETH/USD Feed: 0x71041dddad3595F9CEd3DcCFBe3D1F4b0a16Bb70
- USDC Token (6 dec): 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913
- DAI Token (18 dec): 0x50c5725949A6F0c72E6C4a641F24049A917DB0Cb

## 2. Read-Only Edge RPC Calls (Zero Gas)
- hasSiteAccess(address agent, address provider) -> bool
- getAgentTrustStatus(address agent) -> (uint8 tier, uint256 reputation, uint256 expiry, uint256 erc8004Id, bool isSuspended)
