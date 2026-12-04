# Submission — Celo Corridor Agent

Event: **Agents Open for Business** (Loops House) · Celo mainnet (42220)
Project: `https://github.com/getontesting/bcelo`
Attribution tag (assigned by platform): **`celo_69fe50f9aa63`**
ERC-8004 agentId: **10077** · agent wallet: `0x2Ff10a4748902E82E82835Edef6d98c306e4ba38`
Payout wallet: `0x2Ff10a4748902E82E82835Edef6d98c306e4ba38`
X post: `https://x.com/CryptoBits03/status/2123859111054029181`

## Track 1 — Stablecoin Corridors (Textile FX)
Named user: **M RIFKI TRI ADITYA**, Jl Sinyal Gunung Gajah, freelance web3 developer
and airdrop enthusiast. Recipient wallet (outside team, not pre-funded):
`0x6cd38eddeb7c0972a93056e20b8e1b11eb141eef`.

Five rounds across **five corridors** via Textile FX RFQ, each approval + swap + payout,
all tagged `celo_69fe50f9aa63` (15 tagged transactions):

| Corridor | Swap tx | Payout tx |
|---|---|---|
| USDT → IDRX | `0xfadc5702d58a64c048b56316ad7731692305bd951544517479815833e2b2f955` | `0x85c03b3ad8ca8f72e0bc94ad0eb3c60a518efe238ae76e5f4f5ec11268520474` |
| USDT → cNGN | `0xf127380e1ced32795356a7a790ec02189f46c05f5464ed178ade8b821aca9bf5` | `0xbf43879aa64748a5e618815cf3c3ed4461936eaa83653212da3806c08ebdb938` |
| USDT → IDRX | `0x6f2b41dba7ff712c4c0b985c7b4447533afaf638c932add92bb6412cac3ba59d` | `0xcce959b492afc755fa1b66f2b9f3516c2ed5b39b4b3f88728def4164b997cb30` |
| USDT → wBRL | `0xf8e9207a93cf741bad9fcc1cda9722ae598f3e7b2cf8ce3e98695cd5e82cafc1` | `0x3988bf050c9f2c758a22e5709f9fa66395ee661e30e5f124e36cf4f0e89c4e59` |
| USDT → wCOP | `0x8d0af125a286d961412a08b20c1d7f2d1bc79c2f9c5a0e904fa138fdcb110731` | `0x24023a7b2c519283bbb89caf9e02914b3bc95d2726fad91dae43a704ac961a76` |

Other approval txs (all tagged, verified on-chain):
`0xc61631e126886878d41d90369ff92f9ace18dea63e831597905cf230855e7a1e`,
`0x048a98640a33ac314a14edf4da16839bee909512d3da2ebcaed1466178d9755b`,
`0xf1c545cabc77a907f6a5e5b8bae00ef3d485e065cbf6f285a145bd20aa662750`,
`0x4e915916feb976fd446708454e501cb718b64927aa6c01ee7d6e059cec23f90a`,
`0x22c42a535cc0f2feddb8895a5663e8da8fdc6535ed26a543b25b815e08bf5a3b`.
Verify any tag with: `python -m src.cli verify <tx>`

## Track 2 — Agent Vault + x402
- Agent Vault MCP signed in to `https://github.com/login` with mock tokens only;
  `fill_login` = `filled=2/2`, `observe_page` = `accountControl; looks signed in`.
  The agent never saw the real password.
- x402 payment: `0xf72b3bf1d7a6ce96b2c29b9b0dafb528ba0c5b0db8e425a6a9aba6f0eb29cd1e`
  (block 83290930), $0.10 USDT via the hosted Celo facilitator.
- **Real third-party use on `buy`:** `buy curl` paid $0.01 USDT for Chainstack Celo
  JSON-RPC through `gateway.usebuy.ai` — settlement tx
  `0xaa6b2919729b0f695bf1dab2b2789f50e578984e12a98d0a8092a62081fc2f21`,
  response `eth_chainId = 0xa4ec` (42220).
- Spend controls: $1/payment cap; test card only, no real card checkout.
- Public X post with @selfxyz @Celo and demo clip: see link above.

## Track 4 — Altana Agent Wallets
- Passkey smart wallet: `0xBf39b7f2211128b5148d45eA28b4052349d2aBe0`
- Activation tx: `0x36f126e4a9f23aec7d7f96c9b48b477641efe25d7bbab26c4ca63a45cf163384`
  (block 83294878, success)
- Session key id reported by the SDK:
  `0xffa9945f8e0c23a9abb9a33b015858d0cedd1ee0fe2bc13d341e0b9e83985eaf`
  (an SDK key id, not a transaction hash — it does not appear in calldata).
- Policy: spend cap 0.001 CELO/day, contract allowlist = the wallet itself,
  expiry 1 hour, revocable in one transaction.
- Product review: `https://github.com/getontesting/bcelo/issues/1`
- The issue describes the **private-key** `grantSession` path failing at the relay;
  the **passkey** path succeeded via
  `client.recoverFromPasskey({ rpId: 'docs.altana.network' })` on Celo.
- Revoke transaction:
  `0x52178b56abb5113aca0e26c623592b34d51f3f59f346e83de213252294fdb96c`
  (block 84419018, status 1). `client.revokeSession` returned `status: "revoked"`
  with the account leg CONFIRMED on chain 42220. Wallet + session + policy + revoke
  are all verified on-chain.

## ERC-8004 identity
- agentId 10077, owner `0x2Ff10a4748902E82E82835Edef6d98c306e4ba38`
- `tokenURI` (data URI, on-chain) updated to the real project name, description,
  endpoint `https://github.com/getontesting/bcelo`, `x402Support: true`, and
  `registrations.agentId = 10077`.
- Update tx: `0x58330de18318988e6e79a5e3dd697c0c00ea134885c9c5e2da0aa86add30c7d9`
  (tagged `celo_69fe50f9aa63`).

## Track 3 — Self Agent ID
Not entered: no supported passport document available.

## Reproduce
```bash
pip install -r requirements.txt
cd sidecars && npm install && cd ..
python -m src.cli onboarding
python -m src.cli verify 0xfadc5702d58a64c048b56316ad7731692305bd951544517479815833e2b2f955
```
