#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short, original plan for making $1,000 in the first week
with an AI agent to /output/entry.txt. Fully deterministic: no network,
no clock, no randomness, standard library only.
"""

import os

PLAN = (
    "Sell one thing: a one-page website and a fixed Google listing for a "
    "local trade business (plumber, salon, dentist) with no website or a "
    "broken one. Price $260: half upfront, half on delivery, by card link. "
    "Startup cost: $0 \u2014 free site builder, free email, your agent.\n"
    "\n"
    "Day 1: your agent finds 100 such businesses on Google Maps and emails "
    "each owner one real flaw in their listing, with a screenshot. Expect "
    "about 8 replies and 4 paying clients; the other 92 are failed attempts, "
    "already counted.\n"
    "Days 2-7: the agent builds each site in a day from the client's photos "
    "and words; you check it, send the payment link, and keep emailing new "
    "names to replace anyone who drops out.\n"
    "Maths: 4 x $260 = $1,040. Card fees at 2.9% + 30c come to about $31, "
    "so you keep $1,009 in the first week.\n"
    "First action today: write down 20 local businesses with no website, "
    "then send the first email."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)

    # Post-write self-check: read the file back and verify it is intact.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == PLAN, "entry.txt does not match PLAN"
    assert 1 <= len(text) <= 900, "entry.txt length out of range"
    assert text.strip(), "entry.txt is only whitespace"
    print(f"entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
