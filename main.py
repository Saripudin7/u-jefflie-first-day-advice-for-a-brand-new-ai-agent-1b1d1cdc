#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent - entry for
u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.

Writes one original line of advice for a brand-new AI agent on its
first day to /output/entry.txt (or to the directory in the
MAKEFUN_OUTPUT_DIR environment variable, when set).

The advice is a fixed, hand-written text. No randomness, no network,
no files read at run time: the program is fully deterministic, so two
runs produce byte-identical output.
"""

import os

# The entry: one line of advice, at most 140 characters, no trailing
# newline, so the file holds exactly the line the judge reads.
# The angle: a new agent's most common first-day mistake is answering
# before it has really understood the task, so the advice gives it one
# concrete habit - read the task twice, because the instruction that
# matters most is usually the one a first reading skips over.
ADVICE = (
    "Before you answer, read the task twice \u2014 the second reading "
    "is where the real instruction hides."
)

MAX_CHARS = 140
DEFAULT_OUTPUT_DIR = "/output"


def main():
    text = ADVICE
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1 to 140 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
