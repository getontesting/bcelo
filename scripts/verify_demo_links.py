"""Pastikan setiap hash yang tampil di demo benar-benar punya link CeloScan.

Halaman demo hanya menampilkan hash terpotong (mis. `0xfadc5702…f955`) dan
menggantungkan link pada objek `HASHES`. Kalau kuncinya tidak persis sama
dengan teks di tabel, hash tampil tanpa link dan juri tidak bisa memverifikasi.
Skrip ini gagal kalau ada yang tidak cocok, atau kalau prefix/suffix tidak
sesuai hash lengkapnya.
"""
from __future__ import annotations

import io
import re
import sys

ELLIPSIS = "\u2026"
SHORT = r"0x[0-9a-f]{8}" + ELLIPSIS + r"[0-9a-f]{3,4}"
PATH = "docs/index.html"


def main() -> int:
    text = io.open(PATH, encoding="utf-8", newline="").read()

    if "const HASHES={" not in text or "const DATA=[" not in text:
        print("FAIL: blok HASHES/DATA tidak ditemukan")
        return 1

    block = text.split("const HASHES={", 1)[1].split("};", 1)[0]
    pairs = re.findall(r'"(' + SHORT + r')"\s*:\s*"(0x[0-9a-f]{64})"', block)

    data = text.split("const DATA=[", 1)[1].split("];", 1)[0]
    used = set(re.findall(r'"(' + SHORT + r')"', data))
    mapped = {short for short, _ in pairs}

    inconsistent = [
        (short, full)
        for short, full in pairs
        if not (
            full.startswith(short.split(ELLIPSIS)[0])
            and full.endswith(short.split(ELLIPSIS)[1])
        )
    ]

    print(f"hash entries   : {len(pairs)}")
    print(f"abbrev in rows : {len(used)}")
    print(f"missing map    : {sorted(used - mapped) or 'none'}")
    print(f"unused entries : {sorted(mapped - used) or 'none'}")
    print(f"prefix/suffix  : {inconsistent or 'all consistent'}")

    ok = bool(pairs) and not (used - mapped) and not inconsistent
    ok = ok and len(pairs) == len(mapped) == len(used)
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
