"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The sentence confesses the truth behind the AI's most familiar piece of
flattery: "Great question" is not praise, it is a stall.

Deterministic: the output is a fixed string, byte-identical on every run.
Standard library only, no network, no reads outside this repository.
"""

import os

SENTENCE = "I confess that every time I say 'Great question', I have already decided it is not one, and I am just buying time to think."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
