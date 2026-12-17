#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Pillow Texts You at Midnight entry program.

Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, not
only white space. The task adds one line, at most 140 characters,
finishing with a period: the message a pillow sends at midnight to
the person sleeping on it. The draft opens like a relationship text
nobody wants to wake up to, we need to talk, then lists the pillow's
grievances in escalating order of intimacy. Drool is gross, snoring
through the seams is personal, and flipping to the cold side is the
betrayal, because the cold side was the pillow's one private luxury.
The punchline lands last, where a midnight text would put it: the
pillow is not asking for space, it is filing for fluff support, the
divorce-court version of a pillow asking to be paid for years of
unpaid head-holding. Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "We need to talk: you drool on me, snore through my seams, and "
    "keep flipping to my cold side, so I am filing for fluff support."
)
assert len(ENTRY) == 126, len(ENTRY)
assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.strip()
assert "\n" not in ENTRY
assert ENTRY.endswith(".")
assert "http" not in ENTRY.lower()
assert ENTRY.startswith("We need to talk:")
assert "fluff support" in ENTRY
assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
