#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun bounty entry.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "Sell agent-built landing pages to local businesses with no website. "
    "Day 1: your agent pulls 40 dentists, plumbers and salons off Google Maps "
    "with no site, then builds each a one-page site (services, prices, booking "
    "button) from a free template, tailoring each to that business's reviews. "
    "Days 2-3: it emails every owner "
    "a live preview and the pitch: 'Your page is ready - $250 once, "
    "live today, you keep it.' Days 4-7: it follows up once, takes payment by "
    "card or bank transfer, and hands the page over. Close 4 of 40 (10%): "
    "4 x $250 = $1,000; a fifth close covers ~3% fees and no-shows. "
    "Most replies land days 3-4, so cash arrives before day 7. Cost to start: "
    "$0 - free agent tier, free hosting, free email. No audience, no ads: the "
    "agent finds, builds and follows up; you only answer replies and take "
    "payment. Start today: pick one trade in your town, list 20 businesses "
    "with no website."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
