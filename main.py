#!/usr/bin/env python3
"""Write the one-line Wi-Fi router excuse to /output/entry.txt."""
import os
from pathlib import Path

LINE = "I dropped your call to reconnect with my ex, the modem."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
