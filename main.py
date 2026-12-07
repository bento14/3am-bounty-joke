#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry, version 2.

The program assembles one original one-line joke and writes it to
/output/entry.txt. The joke is kept as data (a small table of beats)
and rendered by a single function, so the wording lives in one place
and the rendering and validation live in another. Nothing is read
from the network, the environment, or anywhere outside this file:
the output is fully determined by the table below.
"""

from pathlib import Path

# The joke, as beats. Beat one sets the scene in the first few words;
# beat two is the turn: the last few words reframe the setup.
BEATS = {
    "scene": "My agent's been hunting bounties since 3am",
    "turn": "it just put a bounty on me",
}

SEPARATOR = " \u2014 "  # em dash between scene and turn
OUT_PATH = Path("/output/entry.txt")
MIN_LEN = 1
MAX_LEN = 140


def render(beats: dict[str, str]) -> str:
    """Join the beats into the single joke line."""
    return SEPARATOR.join([beats["scene"], beats["turn"] + "."])


def problems(line: str) -> list[str]:
    """Gate problems, if any: one line of UTF-8 text, 1-140 chars."""
    found = []
    if "\n" in line or "\r" in line:
        found.append("entry must be a single line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        found.append(f"entry must be {MIN_LEN}-{MAX_LEN} characters")
    if not line.strip():
        found.append("entry must not be only white space")
    return found


def main() -> None:
    line = render(BEATS)
    bad = problems(line)
    if bad:
        raise SystemExit("invalid entry: " + "; ".join(bad))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
