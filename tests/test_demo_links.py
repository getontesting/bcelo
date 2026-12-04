"""Tes bahwa halaman demo tidak pernah menampilkan hash tanpa link valid."""
import pytest

from src.demo_links import ELLIPSIS, check, check_file


def _page(hash_map: str, rows: str) -> str:
    return f"const HASHES={{{hash_map}}};\nconst DATA=[{rows}];\n"


FULL_A = "0xfadc5702d58a64c048b56316ad7731692305bd951544517479815833e2b2f955"
SHORT_A = "0xfadc5702" + ELLIPSIS + "f955"


def test_consistent_map_passes():
    report = check(_page(f'"{SHORT_A}":"{FULL_A}"', f'["x","{SHORT_A}","y"]'))
    assert report.ok, report
    assert report.entries == 1
    assert report.referenced == 1


def test_row_without_a_map_entry_fails():
    report = check(_page("", f'["x","{SHORT_A}","y"]'))
    assert not report.ok
    assert report.missing == [SHORT_A]


def test_wrong_suffix_fails():
    # 9bf5 ditulis bf5f: link akan menunjuk transaksi yang tidak ada.
    wrong = "0xfadc5702" + ELLIPSIS + "bf5f"
    report = check(_page(f'"{wrong}":"{FULL_A}"', f'["x","{wrong}","y"]'))
    assert not report.ok
    assert report.inconsistent == [(wrong, FULL_A)]


def test_wrong_prefix_fails():
    wrong = "0xffffffff" + ELLIPSIS + "f955"
    report = check(_page(f'"{wrong}":"{FULL_A}"', f'["x","{wrong}","y"]'))
    assert not report.ok
    assert report.inconsistent


def test_map_entry_never_used_fails():
    orphan = "0x11111111" + ELLIPSIS + "2222"
    full = "0x11111111" + "0" * 56
    report = check(_page(f'"{orphan}":"{full}"', f'["x","{SHORT_A}","y"]'))
    assert not report.ok
    assert report.unused == [orphan]


def test_missing_blocks_fail_closed():
    assert not check("<html>nothing here</html>").ok


def test_real_demo_page_is_consistent():
    """Halaman yang benar-benar dikirim ke juri."""
    report = check_file()
    assert report.ok, (
        f"entries={report.entries} referenced={report.referenced} "
        f"missing={report.missing} unused={report.unused} "
        f"inconsistent={report.inconsistent}"
    )
    # 14 tx/address link + beberapa hash yang memang bukan link.
    assert report.entries >= 10
