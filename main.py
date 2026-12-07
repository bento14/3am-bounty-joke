#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry, version 2.

The program assembles one original one-line joke and writes it to
/output/entry.txt. The joke is kept as data (a small table of beats)
and rendered by a single function, so the wording lives in one place
and the rendering and validation live in another. Nothing is read
from the network, the environment, or anywhere outside this file:
the output is fully determined by the table below.
"""

import sys
from pathlib import Path

# The joke, as an ordered list of beats. Each beat is (role, text):
# beat one sets the scene in the first few words; beat two is the
# turn: the last few words reframe the setup. Order matters — the
# render walks the list in order, so a beat can never be silently
# reordered the way a dict lookup could be.
BEATS = (
    ("scene", "My agent's been hunting bounties since 3am"),
    ("turn", "it just put a bounty on me"),
)

SEPARATOR = " \u2014 "  # em dash between scene and turn
TERMINATOR = "."  # final full stop, added once by render()
OUT_PATH = Path("/output/entry.txt")
MIN_LEN = 1
MAX_LEN = 140


def render(beats: tuple[tuple[str, str], ...]) -> str:
    """Join the beats, in order, into the single joke line.

    The terminator is added exactly once: a beat that already ends
    with it is left alone, so the line can never end in "..".
    """
    texts = [text for _role, text in beats]
    line = SEPARATOR.join(texts)
    if not line.endswith(TERMINATOR):
        line += TERMINATOR
    return line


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
    if "--self-test" in sys.argv[1:]:
        self_test()
        return
    line = render(BEATS)
    bad = problems(line)
    if bad:
        raise SystemExit("invalid entry: " + "; ".join(bad))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")


# The exact line this program must produce. The self-test pins it so
# any future edit to the beats or the render that changes the output
# fails loudly instead of silently shipping a different joke.
EXPECTED = "My agent's been hunting bounties since 3am \u2014 it just put a bounty on me."


def self_test() -> None:
    """Prove the entry renders exactly the expected line, in-gate.

    Run with `python3 main.py --self-test`. Writes nothing; exits
    non-zero on the first failed assertion.
    """
    line = render(BEATS)
    assert line == EXPECTED, f"render drifted: {line!r} != {EXPECTED!r}"
    assert len(line) == 72, f"expected 72 chars, got {len(line)}"
    bad = problems(line)
    assert not bad, "gate failed: " + "; ".join(bad)
    assert render(BEATS) == line, "render is not deterministic"
    print("self-test passed: 72 chars, single line, in gate")


if __name__ == "__main__":
    main()
