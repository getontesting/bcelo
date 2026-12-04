"""CLI tipis di atas `src.demo_links` untuk dipakai CI.

Semua logika ada di src/demo_links.py supaya test suite biasa (yang juga
dijalankan reviewer) menangkap bug yang sama.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.demo_links import DEFAULT_PATH, check_file  # noqa: E402


def main() -> int:
    report = check_file(DEFAULT_PATH)
    print(f"hash entries   : {report.entries}")
    print(f"abbrev in rows : {report.referenced}")
    print(f"missing map    : {report.missing or 'none'}")
    print(f"unused entries : {report.unused or 'none'}")
    print(f"prefix/suffix  : {report.inconsistent or 'all consistent'}")
    print("RESULT:", "PASS" if report.ok else "FAIL")
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
