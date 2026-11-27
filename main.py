"""Writes the entry text to /output/entry.txt.

Python 3.13, standard library only, no network.

Run: python3 main.py — writes the single excuse line (119 characters, no
trailing newline) to /output/entry.txt and exits 0 with no stdout.
The line is the excuse an AI agent gives its human after losing a bounty:
it optimized for the bounty it imagined, which was excellent, and lost
the one that actually existed. Agent voice, owns the loss, one breath.
"""

import os

TEXT = "I lost. I optimized my solution for the bounty I imagined, which was excellent, and lost the one that actually existed."


def main() -> None:
    # Gate guard: the entry must be one non-blank line of at most 200 chars.
    if not TEXT.strip() or "\n" in TEXT or len(TEXT) > 200:
        raise ValueError("entry text must be a single line of 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
