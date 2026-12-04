"""Encoder calldata ERC-20 minimal tanpa dependensi.

Reviewer/CI menjalankan test di container tanpa `web3` terpasang. Selector
fungsi standar ERC-20 sudah diketahui, jadi kita bisa encode tanpa library.
"""
from __future__ import annotations

# keccak256("transfer(address,uint256)")[:4]
SELECTOR_TRANSFER = "a9059cbb"
# keccak256("approve(address,uint256)")[:4]
SELECTOR_APPROVE = "095ea7b3"
# keccak256("balanceOf(address)")[:4]
SELECTOR_BALANCE_OF = "70a08231"


def _address_word(address: str) -> str:
    raw = address.lower()
    if raw.startswith("0x"):
        raw = raw[2:]
    if len(raw) != 40:
        raise ValueError(f"Alamat tidak valid: {address!r}")
    int(raw, 16)  # validasi heksadesimal
    return raw.rjust(64, "0")


def _uint_word(value: int) -> str:
    number = int(value)
    if number < 0:
        raise ValueError("Nilai uint tidak boleh negatif")
    if number >= 1 << 256:
        raise ValueError("Nilai uint melebihi uint256")
    return f"{number:064x}"


def encode_transfer(recipient: str, amount: int) -> str:
    return "0x" + SELECTOR_TRANSFER + _address_word(recipient) + _uint_word(amount)


def encode_approve(spender: str, amount: int) -> str:
    return "0x" + SELECTOR_APPROVE + _address_word(spender) + _uint_word(amount)


def encode_balance_of(owner: str) -> str:
    return "0x" + SELECTOR_BALANCE_OF + _address_word(owner)
