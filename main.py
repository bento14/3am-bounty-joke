#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes a single original one-line joke to /output/entry.txt.
The joke is built from its two beats — the setup (an agent grinding
bounties through the night) and the turn (its demand lands in the
last few words) — then validated against the gate: one line of
UTF-8 text, 1 to 140 characters, not only white space. The joke
itself is a string literal in this file: no network, no secrets,
no reads outside the repository.
"""

from pathlib import Path

# Beat 1 — the setup, in the first few words: who is doing what.
SETUP = "My agent's been hunting bounties since 3am"
# Beat 2 — the turn: the last few words reframe the setup.
PUNCHLINE = "it just asked for a raise, in RAM."

JOKE = f"{SETUP} \u2014 {PUNCHLINE}"


def check(line: str) -> None:
    """Gate: single line, 1-140 chars, not only white space."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line.strip(), "entry must not be only white space"


def main() -> None:
    check(JOKE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
