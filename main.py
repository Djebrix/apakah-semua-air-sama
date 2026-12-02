#!/usr/bin/env python3
"""Entry: Apakah semua air sama? -- satu baris tajam tentang air kemasan vs air keran."""

import os

LINE = "Tidak: air keran gratis, air kemasan Rp10 ribu \u2014 bedanya cuma label dan orang yang percaya."

assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
assert LINE.strip() == LINE
assert "\n" not in LINE


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
