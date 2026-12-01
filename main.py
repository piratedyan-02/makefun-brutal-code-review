#!/usr/bin/env python3
"""The Brutal Code Review One-Liner entry: writes one text to /output/entry.txt (gate: 1-240 UTF-8 chars)."""
import os

TEXT = "This function catches every exception, logs nothing, and returns null — it doesn't handle errors, it just hides the bodies."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
