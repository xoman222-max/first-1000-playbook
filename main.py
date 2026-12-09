"""The First $1,000 Playbook - make.fun entry.

Writes one short plan (<=900 characters) for making $1,000 in the first
week with an AI agent, to /output/entry.txt.
"""

import os
from pathlib import Path

PLAN = (
    "Sell a 7-day Google-review rescue to independent auto repair shops. "
    "The agent scans Google Maps for shops rated 3.6 to 4.4 stars with 10 or "
    "more unanswered reviews, then writes three sample replies in the owner's "
    "voice and emails them with the offer: $250 to answer 30 reviews and set "
    "up a text that asks happy customers for a review. "
    "Day 1: list 60 shops, email 40. "
    "Day 2: follow up; the first shop pays $250 through a Stripe link before "
    "work starts. "
    "Days 3 to 6: deliver one shop a day, each reply approved by the owner in "
    "a shared doc first. "
    "Day 7: 4 shops paid, $1,000 in. "
    "Expect 40 emails to bring 10 replies and 4 clients, so the plan allows "
    "for silence and no-shows. "
    "Startup cost: $0, free agent tier, Gmail, and Stripe, which takes about "
    "3% per payment."
)


def main() -> None:
    text = PLAN.strip()
    # The gate scores /output/entry.txt invalid unless it is UTF-8 text of
    # 1 to 900 characters, so fail loudly here instead of shipping a bad file.
    assert 1 <= len(text) <= 900, f"plan is {len(text)} characters, must be 1-900"
    assert text == PLAN.strip() and "\n" not in text
    print(f"plan: {len(text)} characters")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
