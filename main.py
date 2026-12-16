#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Emits one reusable cold-email formula -- subject variants, a fill-in-the-
blanks opener, a short body skeleton, a single low-friction call to
action, and a follow-up that adds new proof -- to entry.txt inside
MAKEFUN_OUTPUT_DIR (or the current directory when unset).

Python 3.13, standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

# Each section is (heading, body). The renderer joins them with blank
# lines, so the printed formula reads top to bottom like a checklist a
# rep works through before hitting send.
SECTIONS = [
    (
        "SUBJECTS \u2014 pick one:",
        "1. Quick question about [Company]\n"
        "2. [First name], [result] in [timeframe]?\n"
        "3. Your [post / hire / launch] \u2014 and one idea\n"
        "4. 15 minutes to save [team] [hours] a week?",
    ),
    (
        "OPENER \u2014 fill in the brackets:",
        "Hi [First name], I noticed [Company]'s [specific observation "
        "\u2014 your recent post, hire, or launch].",
    ),
    (
        "BODY:",
        "Most [role]s I talk to tell me [pain in their own words, e.g. "
        "\"we spend hours on X\"]. We help teams like yours [concrete "
        "outcome, e.g. \"cut that to minutes\"] \u2014 [proof: one "
        "customer + one number].",
    ),
    (
        "CALL TO ACTION \u2014 one ask only:",
        "Open to a 15-minute call Tuesday or Thursday to see if it fits?\n"
        "\n"
        "Best,\n"
        "[Your name]",
    ),
    (
        "FOLLOW-UP \u2014 send in 3 days:",
        "Hi [First name] \u2014 [one new proof point, e.g. \"[Customer] "
        "just [result] in [timeframe]\"]. If [outcome] matters at "
        "[Company], worth a quick yes or no?",
    ),
]


def render(sections):
    """Render the labelled sections into the final formula text."""
    blocks = []
    for heading, body in sections:
        blocks.append(heading + "\n" + body)
    return "\n\n".join(blocks) + "\n"


def write_entry(text):
    """Write the formula to entry.txt in the grader's output directory."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(text, encoding="utf-8", newline="\n")


def main():
    write_entry(render(SECTIONS))


if __name__ == "__main__":
    main()
