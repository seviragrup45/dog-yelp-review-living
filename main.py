#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one Yelp-style review from the dog's point of view to
/output/entry.txt. Deterministic: the same review every run.
"""

import os

RATING = "\u2605\u2605\u2605\u2605\u2606"
COMPLAINT = (
    "He locks the cheese drawer like a bank vault, sings off-key "
    "to the kettle, and steals my sunny rug spot"
)
WHY_I_STAY = (
    "but every night he leaves the last warm laundry pile for me. "
    "Renewing my lease."
)
REVIEW = f"{RATING} {COMPLAINT} \u2014 {WHY_I_STAY}"


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, "entry must be 1-199 characters"
    assert REVIEW.strip() and "\n" not in REVIEW, "entry must be one line"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
