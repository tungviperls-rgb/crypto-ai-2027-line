"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single concrete, specific, plausible prediction about crypto
and AI in 2027 to /output/entry.txt (1-200 characters).
"""

import os

ENTRY = (
    "In 2027, an autonomous AI trading agent will lose $100 million "
    "in a single flash crash \u2014 and its owner will sue the model "
    "maker, not the exchange."
)


def main():
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
