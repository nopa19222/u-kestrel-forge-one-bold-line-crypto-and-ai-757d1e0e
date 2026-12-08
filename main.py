"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and
AI in 2027 to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "In 2027, an AI agent will settle a $1 billion crypto payment "
    "on-chain in seconds, with no human ever touching the keys."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200 and text, "entry outside 1-200 char gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
