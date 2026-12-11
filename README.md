# Agents Open for Business — entry (Celo)

**Live demo:** https://celo-corridor-agent-demo.onrender.com/

Entry hackathon Loops House. Karena tanpa paspor, **Track 3 (Self Agent ID) tidak
diikuti**. Yang dikerjakan:

| Track | Fokus | Status |
|---|---|---|
| 1 — Stablecoin Corridors | Textile FX, USD₮ → IDRX, bayar penerima eksternal | ✅ Python |
| 2 — Agent Vault + x402 | Login ke website biasa + bayar per-request | ✅ Python + sidecar Node |
| 4 — Altana Agent Wallets | Session key: spend cap, allowlist, expiry, revoke | ✅ Python + sidecar Bun |

## Hasil

Submitted 7 Des 2026. Dari 157 proyek, 19 menerima bounty/XP; entry ini
**tidak terpilih** di Track 1, 2, maupun 4 (pengumuman 11 Des 2026). Semua
bukti on-chain di bawah tetap valid dan bisa diverifikasi di CeloScan.

## Timeline
- 20 Nov: enroll + attribution tag + ERC-8004
- 24 Nov & 4 Des: AskBots review
- 7 Des 09:00 GMT: submission close
- 11 Des: pengumuman pemenang (tidak masuk daftar pemenang)

## Setup

```bash
python -m pip install -r requirements.txt
cp .env.example .env            # isi sesuai kredensial kamu
cd sidecars && npm install && cd ..   # untuk x402 + Altana
pytest -q
```

### Test tanpa dependensi

Test suite sengaja **tidak butuh `web3`, `eth-utils`, `dotenv`, `mcp`, atau
akses jaringan**. CI menjalankannya di dua lingkungan: container minimal yang
hanya punya `pytest`, dan instalasi lengkap dari `requirements.txt`.

```bash
python -m pytest -q     # 35 passed, tanpa .env dan tanpa RPC
```

Modul yang butuh library berat meng-import-nya secara lokal, dan
`src/compat.py` menyediakan fallback murni-Python. Kalau paket opsional tidak
ada, perintah yang benar-benar memerlukannya (mis. `signin`) berhenti dengan
pesan jelas, bukan `ImportError` saat import modul.

## Perintah

```bash
python -m src.cli onboarding            # checklist: apa yang masih harus kamu lakukan
python -m src.cli check                 # validasi env + chain + kode
python -m src.cli register-agent        # [WAJIB] daftar ERC-8004 di Celo mainnet
python -m src.cli registry              # cek agentId wallet kamu
python -m src.cli quote                 # [T1] firm quote, tanpa broadcast
python -m src.cli pay --dry-run          # [T1] simulasi alur
python -m src.cli pay                    # [T1] eksekusi + verifikasi tag

python -m src.cli signin --dry-run       # [T2] lihat urutan MCP
python -m src.cli av-catalog             # [T2] cetak mock token Agent Vault
python -m src.cli signin                 # [T2] login via Agent Vault
python -m src.cli x402-seller --dry-run  # [T2] simulasi seller lokal
python -m src.cli x402-seller            # [T2] jalankan seller di :3402
python -m src.cli x402 http://localhost:3402/premium   # [T2] bayar (terminal 2)

python -m src.cli altana --dry-run       # [T4] simulasi session key
python -m src.cli altana                 # [T4] grant -> execute -> revoke

python -m src.cli verify 0x...           # cek tag sebuah tx
```

## Arsitektur

- **`src/` (Python)** — orkestrasi + attribution tag ERC-8021 murni Python.
  Semua transaksi Track 1 dan calldata Track 4 ditandai di sini sebelum dikirim.
- **`src/erc8004.py`** — registrasi identitas (wajib). File registrasi disimpan
  sebagai `data:` URI di calldata, jadi tidak perlu hosting; `register-agent`
  otomatis mengisi `registrations.agentId` lalu memanggil `setAgentURI`.
- **`sidecars/x402-buyer.mjs`** — buyer resmi `@x402/fetch` v2. Tidak
  hand-assemble payload 402. Asset USDT & USDC Celo mainnet, spend control
  eksplisit (`$1` / `100000` atomic).
- **`sidecars/x402-seller.mjs`** — seller resmi `@x402/hono` v2. Endpoint
  `GET /premium` dihargai $0.10 USDT, difasilitasi `api.x402.celo.org`.
  Diperlukan `X402_API_KEY` (buat di x402.celo.org dengan GitHub sign-in untuk
  credit mainnet). Ini memberi kita endpoint berbayar nyata untuk Track 2.
- **`sidecars/altana-agent-wallet.ts`** — SDK `@altananetwork/sdk` dengan chain
  `CELO`: `createWallet` → `grantSession` (spend cap, allowlist kontrak, expiry)
  → `execute` → `revokeSession`. Policy diverifikasi onchain.
- **`src/agent_vault.py`** — klien MCP Python menjalankan MCP server resmi Agent
  Vault (`@agentvault/mcp`) lewat stdio, lalu memanggil `get_token_catalog`,
  `open_page`, `fill_login`, `click`, `get_session_outcome`, `close_session`.

## Catatan penting

- **Attribution code harus yang diasign saat enroll.** Kode self-derived tidak
  dikredit. `check` membandingkannya dengan `codeFromRepo(GITHUB_REPO)`.
- Tag di **calldata transaksi**, bukan di contract, dan **tidak bisa ditambah
  belakangan**.
- **Jangan menambah suffix dua kali** — `append_tag()` me-merge otomatis. Kalau
  pakai API key Textile, jangan kirim `includeAttribution`.
- Celo **mainnet** saja (42220). Sandbox Textile (BSC/Base Sepolia) hanya latihan.
- `RECIPIENT_ADDRESS` harus di luar tim dan tidak kamu fund sebelumnya.
- x402 **belum** membawa tag; daftarkan **PayTo address** saat sign-up facilitator.
- Untuk Agent Vault, sign-in saja sudah memenuhi syarat track; checkout kartu
  opsional. Jangan pakai kartu asli di `/demo-checkout`.

## Kredensial yang dibutuhkan (diisi di `.env`, jangan di-commit)

- `TAKER_PRIVATE_KEY`, `PAYOUT_ADDRESS`, `ATTRIBUTION_CODE`, `RECIPIENT_ADDRESS`
- Track 2: `AGENTVAULT_API_KEY` + token login dari dashboard Agent Vault;
  `BUYER_PRIVATE_KEY` (berisi USDC Celo) untuk x402
- Track 4: `ALTANA_ADMIN_PRIVATE_KEY` (admin wallet milik orang, bukan agent)

## Status on-chain (Celo mainnet, terverifikasi)
- ERC-8004 **agentId 10077**, owner = wallet agent
  `0x2Ff10a4748902E82E82835Edef6d98c306e4ba38` (`ownerOf(10077)`)
- Attribution tag **`celo_69fe50f9aa63`** — kode yang diasign platform Loops
  (bukan kode self-derived; cek dengan `loops project get`)
- Track 1: **15 transaksi bertag** (5 approval + 5 swap + 5 payout) di 5 koridor
  Textile FX (IDRX, cNGN, wBRL, wCOP). Contoh swap USDT→IDRX
  `0xfadc5702d58a64c048b56316ad7731692305bd951544517479815833e2b2f955`,
  payout ke penerima eksternal
  `0x85c03b3ad8ca8f72e0bc94ad0eb3c60a518efe238ae76e5f4f5ec11268520474`
  (daftar lengkap ada di `SUBMISSION.md`)
- Track 2: x402 $0.10 USDT `0xf72b3bf1d7a6ce96b2c29b9b0dafb528ba0c5b0db8e425a6a9aba6f0eb29cd1e`
  (blok 83290930); pembelian berbayar nyata $0.01 USDT
  `0xaa6b2919729b0f695bf1dab2b2789f50e578984e12a98d0a8092a62081fc2f21`
- Track 4: Altana passkey wallet `0xBf39b7f2211128b5148d45eA28b4052349d2aBe0`;
  aktivasi session key
  `0x36f126e4a9f23aec7d7f96c9b48b477641efe25d7bbab26c4ca63a45cf163384`;
  revoke `0x52178b56abb5113aca0e26c623592b34d51f3f59f346e83de213252294fdb96c`
  (blok 84419018, status 1)
- Demo: https://celo-corridor-agent-demo.onrender.com/
- Submission dikirim lewat `scripts/update_submission.py` (dijalankan `--confirm`
  oleh pemilik akun)

Self Agent ID tidak diikuti (tidak ada paspor yang didukung).
