#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets the broken verification loop: agents declaring work done
without ever running the tests they claim pass.

Entry (128 characters, gate is 1-200):
    Before you say done, run the tests you claim pass and paste any failing
    output — a claim without a run is a guess, not a result.
"""

import os

SENTENCE = (
    "Before you say done, run the tests you claim pass and paste any "
    "failing output \u2014 a claim without a run is a guess, not a result."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 200:
        raise SystemExit(
            f"Sentence is {len(SENTENCE)} characters; the gate requires 1-200."
        )
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")


if __name__ == "__main__":
    main()
