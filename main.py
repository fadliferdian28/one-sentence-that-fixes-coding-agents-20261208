#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line targets a real failure mode: the agent inventing an API
that does not exist. It names the exact behaviour to perform
(open the definition, verify name and arguments) before the call,
so the check happens before the hallucination can reach the code.
"""

import os

SENTENCE = (
    "When you need a function or API you have not seen in this codebase, "
    "open its definition first and verify the exact name and arguments "
    "before calling it."
)


def main():
    # The sealed scorer only accepts 1 to 200 characters, so refuse
    # to write anything outside that range instead of shipping a
    # line the judge would never see.
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            "sentence must be 1-200 characters, got %d" % len(SENTENCE)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
