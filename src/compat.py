"""Kompatibilitas opsional untuk lingkungan tanpa dependensi.

Test suite harus bisa jalan di container reviewer yang hanya punya `pytest`
(tanpa `web3`, `eth-utils`, `dotenv`, `mcp`). Modul yang butuh library berat
meng-import lewat `try/except` dan jatuh ke fallback murni-Python di sini.
"""
from __future__ import annotations

import re

_ADDRESS_RE = re.compile(r"^0x[0-9a-fA-F]{40}$")

try:  # pragma: no cover - tersedia di instalasi normal
    from eth_utils import to_checksum_address as _to_checksum_address
except ImportError:  # pragma: no cover - jalur CI tanpa eth-utils
    _to_checksum_address = None


def to_checksum_address(address: str) -> str:
    """EIP-55 checksum kalau `eth-utils` ada, kalau tidak normalisasi hex."""
    if _to_checksum_address is None:
        raw = address.strip()
        if not raw.lower().startswith("0x"):
            raw = "0x" + raw
        if not _ADDRESS_RE.match(raw):
            raise ValueError(f"Alamat tidak valid: {address!r}")
        return "0x" + raw[2:].lower()
    return _to_checksum_address(address)


def has_checksum_support() -> bool:
    return _to_checksum_address is not None
