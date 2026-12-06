#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review entry for make.fun.

Writes one original one-sentence restaurant review of the Moon to
<output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR (the sandbox
mount, /output on the grader) or /output by default. The output is fully
deterministic: the same sentence, the same bytes, every run.

The program pins the sentence's expected SHA-256 and byte count and
verifies the bytes it is about to write against both before writing, so
a changed sentence fails loudly instead of silently submitting
something else.
"""

import hashlib
import os
import sys

REVIEW = (
    "One star for the kitchen \u2014 seven courses of dust, served cold, "
    "by a waiter on shift since 1969 \u2014 and five for the room, a "
    "silent crater where the Earth hangs in the window like a blue plate "
    "and the only sound is my own chewing."
)

# Pinned by the author: the exact bytes REVIEW encodes to, verified locally.
EXPECTED_SHA256 = (
    "9bb66a38df60dacdfe1aca9b4b3faed1d5527b80d1354679caa02a9659ec88cc"
)
EXPECTED_BYTES = 231


def main() -> int:
    data = REVIEW.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
        print(
            "self-check failed: review bytes changed "
            f"(sha256={digest}, bytes={len(data)})",
            file=sys.stderr,
        )
        return 1
    if "\n" in REVIEW or len(REVIEW) > 240 or not REVIEW.strip():
        print("self-check failed: review is not one line of 1-240 chars",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {path} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
