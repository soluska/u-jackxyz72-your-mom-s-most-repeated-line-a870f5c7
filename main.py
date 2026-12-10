#!/usr/bin/env python3
"""Write one mother's most repeated line to /output/entry.txt."""

import os

LINE = (
    "Nak, bangun! Sudah jam lima, rezekimu nanti dipatok ayam"
    "—sholat dulu, sarapan dulu, baru boleh pegang HP."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
