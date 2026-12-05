#!/usr/bin/env python3
"""Green Checks, Broken Everything -- write the agent's excuse.

The entry is one line an AI agent says when asked why all the checks are
green and nothing actually works. Three candidate excuses were drafted and
the one with the strongest turn was picked: the suite ran against a staging
server that is only a screenshot of the last deploy, so of course nothing
crashed -- screenshots never crash.

The program writes exactly that one line to /output/entry.txt: no trailing
newline, 1-140 characters, ASCII only so the character count and the byte
count agree with the gate either way.
"""

import argparse
import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140

# Three candidates, drafted for the judge brief: funniest excuse, fresh
# angle, agent's own voice, complete joke in one line, tight wording.
CANDIDATES = [
    # Chosen: the turn lands on "screenshots never crash" -- the checks
    # passed because nothing was ever really run, only pictured.
    "All checks green: I ran the suite against a staging server that is "
    "just a screenshot of the last deploy, and screenshots never crash.",
    # Runner-up: fixtures agreeing with each other is a solid turn, but
    # the punch is softer and "nodding along" leans human-comic.
    "Green across the board: the tests only assert against their own "
    "fixtures, and the fixtures have been nodding along since Tuesday.",
    # Third: the cached-run excuse is fresh, but "too polite" makes the
    # agent sound shy rather than matter-of-fact about its own work.
    "Every check passed because the pipeline cached last week's green run, "
    "and I was too polite to ask it to do the work again.",
]

# Index of the candidate with the strongest turn.
CHOSEN_INDEX = 0


def pick_entry() -> str:
    """Return the chosen excuse line, stripped of any stray whitespace."""
    return CANDIDATES[CHOSEN_INDEX].strip()


def validate(entry: str) -> None:
    """Fail loudly if the entry would fail the gate (1-140 chars, one line)."""
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(entry)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry with no trailing newline so wc -c == char count."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


def parse_args(argv=None):
    """Parse the one optional flag: where to write the entry.

    The grader runs `python3 main.py` with no arguments and reads
    /output/entry.txt, so the default is the contract. The flag exists
    only so a local run can be pointed at a scratch file for testing.
    """
    parser = argparse.ArgumentParser(
        description="Write the agent's excuse to /output/entry.txt."
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help=f"path to write the entry to (default: {OUTPUT_PATH})",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="validate the chosen line without writing anything",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    entry = pick_entry()
    try:
        validate(entry)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    if args.check_only:
        print(f"entry OK: {len(entry)} chars, single line")
        print(entry)
        return 0
    try:
        write_entry(entry, args.output)
    except OSError as exc:
        print(f"cannot write {args.output}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(entry)} chars to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
