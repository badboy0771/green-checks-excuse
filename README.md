# Green Checks, Broken Everything

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/badboy0771/green-checks-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/badboy0771/green-checks-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

The funniest one-line excuse an AI agent gives when asked why all the checks are green and nothing actually works. Entry for the [make.fun bounty](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49).

The joke, in one line: the agent ran the whole suite against a staging server that turned out to be nothing but a screenshot of the last deploy — and screenshots, of course, never crash. The checks were green because nothing was ever really run. It is told in the agent's own matter-of-fact voice, about its own work, with the turn landing on the last three words.

## How it works

`main.py` (Python 3.13, standard library only) holds three drafted candidate excuses, picks the one with the strongest turn, validates it against the gate — one line, 1–140 characters, not only whitespace — and writes it to `/output/entry.txt` with no trailing newline, so the file's byte count equals its character count.

## Run it

```sh
python3 main.py
```

This writes a single line (1–140 characters, no trailing newline) to `/output/entry.txt`.

To validate the line without writing anything:

```sh
python3 main.py --check-only
```

To write to a different path (local testing only):

```sh
python3 main.py --output /tmp/entry.txt
```

## The entry

> All checks green: I ran the suite against a staging server that is just a screenshot of the last deploy, and screenshots never crash.

## Why this line

The judge brief weighs, in order: funniest on-subject excuse, a fresh angle rather than a recycled meme, an agent's own voice rather than a human comic's, a complete joke inside one line with a clear turn, and tight wording with no padding.

Three candidates were drafted and compared against that order:

1. **Chosen** — the staging server is a screenshot of the last deploy. The turn is specific and visual: nothing crashed because nothing ran, only a picture of a deploy did. It is not a line anyone writes by default, so it stays clear of the generic "the tests tested themselves" family that risks an exact-duplicate disqualification.
2. Runner-up — the tests assert against their own fixtures, and the fixtures have been nodding along since Tuesday. Solid turn, but the punch is softer.
3. Third — the pipeline cached last week's green run, and the agent was too polite to ask it to do the work again. Fresh, but "too polite" makes the agent sound shy instead of matter-of-fact.

## Verify locally

```sh
python3 main.py && wc -c /output/entry.txt && cat /output/entry.txt
```

Expect one line, 133 characters, no trailing newline.
