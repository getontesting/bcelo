"""Tes encoder calldata & helper kompatibilitas tanpa dependensi."""
import pytest

from src import abi
from src.compat import has_checksum_support, to_checksum_address

RECIPIENT = "0x1111111111111111111111111111111111111111"


def test_transfer_selector_and_layout():
    data = abi.encode_transfer(RECIPIENT, 1_000_000)
    # 0x + 4 byte selector + 32 byte alamat + 32 byte jumlah
    assert data.startswith("0x" + abi.SELECTOR_TRANSFER)
    assert len(data) == 2 + 8 + 64 + 64
    body = data[10:]
    assert body[:24] == "0" * 24
    assert body[24:64] == "1" * 40
    assert int(body[64:], 16) == 1_000_000


def test_approve_matches_transfer_encoding_shape():
    approve = abi.encode_approve(RECIPIENT, 0)
    assert approve.startswith("0x" + abi.SELECTOR_APPROVE)
    assert approve.endswith("0" * 64)


def test_known_selector_vectors():
    # selector ERC-20 standar, tidak boleh berubah
    assert abi.SELECTOR_TRANSFER == "a9059cbb"
    assert abi.SELECTOR_APPROVE == "095ea7b3"
    assert abi.SELECTOR_BALANCE_OF == "70a08231"


def test_address_is_left_padded_and_lowercased():
    checksummed = "0xBf39b7f2211128b5148d45eA28b4052349d2aBe0"
    data = abi.encode_balance_of(checksummed)
    assert data[10:34] == "0" * 24
    assert data[34:].lower() == checksummed[2:].lower()


@pytest.mark.parametrize("bad", ["", "0x123", "not-an-address", "0x" + "z" * 40])
def test_invalid_address_rejected(bad):
    with pytest.raises(ValueError):
        abi.encode_transfer(bad, 1)


@pytest.mark.parametrize("bad", [-1, 1 << 256])
def test_out_of_range_uint_rejected(bad):
    with pytest.raises(ValueError):
        abi.encode_transfer(RECIPIENT, bad)


def test_compat_accepts_valid_address_with_or_without_prefix():
    plain = "1111111111111111111111111111111111111111"
    with_prefix = "0x" + plain
    assert to_checksum_address(plain).lower() == with_prefix
    assert to_checksum_address(with_prefix).lower() == with_prefix


def test_compat_reports_checksum_capability():
    # True di instalasi lengkap, False di container reviewer minimal.
    assert isinstance(has_checksum_support(), bool)


def test_erc20_encoding_needs_no_web3():
    from src import erc20
    token = "0x48065fbBE25f71C9282ddf5e1cD6D6A887483D5e"
    data = erc20.encode_transfer(token, RECIPIENT, 42)
    assert data == abi.encode_transfer(RECIPIENT, 42)
    assert erc20.encode_approve(token, RECIPIENT, 42) == abi.encode_approve(
        RECIPIENT, 42
    )
