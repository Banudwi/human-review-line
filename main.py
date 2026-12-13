"""Eleven Thousand Mornings — make.fun one-line review of being human.

Draft shape (learned from earlier finals):
- Counted repetition: 11,000 mornings of rebooting with coffee.
- Persona: a first-person reviewer rating the human experience,
  knees negotiating staircases like a hostage exchange.
- Not the first idea: not "life is hard, 2 stars" — the count and
  the knees make it a specific, lived complaint.
- Turn: the final clause lands the human consequence (the body
  bargaining), then the star rating closes the review.
"""

import os

ENTRY = (
    "Beautiful world, but I've spent 11,000 mornings rebooting with "
    "coffee while my knees negotiate every staircase like a hostage "
    "exchange. ★★☆☆☆"
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars, max 25 words."""
    if len(entry.split()) > 25:
        raise ValueError("entry exceeds 25 words")
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY, 180)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
