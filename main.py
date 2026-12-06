#!/usr/bin/env python3
"""One Sentence Moon Restaurant — make.fun entry.

Writes exactly one sentence, a one-star/five-star review of a restaurant
on the Moon, to /output/entry.txt. Fully deterministic: the exact bytes
are pinned below and verified on every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "One star for the kitchen \u2014 seven courses of dust, served cold, "
    "by a waiter on shift since 1969 \u2014 and five for the room, "
    "a silent crater where the Earth hangs in the window like a blue "
    "plate and the only sound is my own chewing."
)

EXPECTED_SHA256 = "9bb66a38df60dacdfe1aca9b4b3faed1d5527b80d1354679caa02a9659ec88cc"
EXPECTED_BYTES = 231


def main() -> int:
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    written = open(out_path, "rb").read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    # The sentence is one review with two verdicts: one star for the
    # kitchen (dust, served cold, a waiter on shift since 1969) and
    # five stars for the room (a silent crater, Earth in the window
    # like a blue plate). The joke is the split, not the setting.
    print(f"entry: {ENTRY}")
    print(
        f"wrote {len(written)} bytes to {out_path} "
        f"(sha256 {hashlib.sha256(written).hexdigest()})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
