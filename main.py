#!/usr/bin/env python3
# handwritten dec21 - One Packet, One Genius Upgrade
import os
import sys
from pathlib import Path

TEXT = "Whisk a spoon of peanut butter, chilli crisp and a squeeze of lime into the hot broth, then top with a jammy egg and spring onions for a glossy, spicy, restaurant-rich bowl."
MAX_CHARS = 180


# revision: packet gate, output unchanged
def check(text):
    return bool(text.strip()) and len(text) <= MAX_CHARS


def save(text):
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    file_path = directory / "entry.txt"
    file_path.write_text(text + "\n", encoding="utf-8")
    file_path.chmod(0o644)
    print("packet upgrade written", len(text))
    return 0


def main():
    if not check(TEXT):
        print("gate failed", file=sys.stderr)
        return 1
    return save(TEXT)


if __name__ == "__main__":
    sys.exit(main())
