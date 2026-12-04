"""Validasi link transaksi di halaman demo.

Halaman demo menampilkan hash terpotong (mis. `0xfadc5702…f955`) dan
menggantungkan link CeloScan pada objek `HASHES`. Kalau kuncinya tidak persis
sama dengan teks di tabel, hash tampil tanpa link; kalau prefix/suffix salah
ketik, link mengarah ke transaksi yang tidak ada. Keduanya membuat juri tidak
bisa memverifikasi bukti on-chain, jadi keduanya harus gagal di test.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ELLIPSIS = "\u2026"
SHORT = r"0x[0-9a-f]{8}" + ELLIPSIS + r"[0-9a-f]{3,4}"
FULL = r"0x[0-9a-f]{64}"

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "docs" / "index.html"


@dataclass
class LinkReport:
    entries: int = 0
    referenced: int = 0
    missing: list[str] = field(default_factory=list)
    unused: list[str] = field(default_factory=list)
    inconsistent: list[tuple[str, str]] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return (
            self.entries > 0
            and not self.missing
            and not self.inconsistent
            and self.entries == self.referenced
        )


def check(text: str) -> LinkReport:
    """Periksa bahwa setiap hash tampil dengan link yang benar."""
    report = LinkReport()
    if "const HASHES={" not in text or "const DATA=[" not in text:
        return report

    block = text.split("const HASHES={", 1)[1].split("};", 1)[0]
    pairs = re.findall(rf'"({SHORT})"\s*:\s*"({FULL})"', block)

    rows = text.split("const DATA=[", 1)[1].split("];", 1)[0]
    used = set(re.findall(rf'"({SHORT})"', rows))
    mapped = {short for short, _ in pairs}

    report.entries = len(pairs)
    report.referenced = len(used)
    report.missing = sorted(used - mapped)
    report.unused = sorted(mapped - used)
    report.inconsistent = [
        (short, full)
        for short, full in pairs
        if not (
            full.startswith(short.split(ELLIPSIS)[0])
            and full.endswith(short.split(ELLIPSIS)[1])
        )
    ]
    return report


def check_file(path: Path | str = DEFAULT_PATH) -> LinkReport:
    return check(Path(path).read_text(encoding="utf-8"))
