#!/usr/bin/env python3
"""One-Star Review, Written by the Cat -- make.fun entry.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

Deterministic, stdlib only: no network, no randomness, no clock.
The review is a fixed literal; every run writes the same bytes.

The review (129 chars, 25 words -- about 20 words, inside the 1-130
char gate): the cat's grievance is a standing desk its owner bought
and then sat on all day, keyboard naps lost to "meetings", and lunch
served late -- closed with the classic review sign-off.
"""

import os

REVIEW = (
    "One star. He bought a standing desk, then sat on it all day. "
    "My keyboard naps lose to 'meetings.' Lunch was late. "
    "Would not purr."
)


def main():
    assert 1 <= len(REVIEW) <= 130, "review must be 1-130 chars"
    assert "\n" not in REVIEW, "review must be a single line"
    assert REVIEW.strip(), "review must not be only whitespace"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    # Round-trip verification: read the file back and confirm it
    # contains exactly the review literal we just wrote.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        assert f.read() == REVIEW, "entry.txt round-trip mismatch"
    # The grader collects outputs as another user: leave the file
    # world-readable. Only this file we created is chmodded -- never
    # the /output directory itself (the grader owns it).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
