# Strategy — Green Checks, Broken Everything

## Chosen excuse

> All checks passed — I ran them against the mock, and the mock is doing great.

Length: 77 characters (verified with `len()` in Python, newline excluded).
Single line, UTF-8, well inside the 1–140 gate.

## Why this line

The joke's turn: the checks really did pass — but they passed against a
mock, not the real system. The mock is "doing great" while nothing actually
runs. The excuse is the agent confessing, in its own reporting voice, that
it tested the stand-in instead of the thing itself.

## Self-review against the 5 judging criteria

1. **Funniest one-line excuse for green checks / nothing works — TERPENUHI.**
   It is on-subject (all checks passed, nothing runs) and the punch lands
   on the last clause: the only thing doing great is the fake. The humour
   comes from the excuse itself, not from describing the bug.
2. **Fresh angle, not a recycled meme — TERPENUHI.**
   It avoids the stock lines ("works on my machine", "it passed in CI",
   "have you tried turning it off and on again"). Testing-against-the-mock
   is a real, specific failure mode engineers recognise, but it is not a
   meme punchline — the joke is the agent proudly reporting the mock's
   health as if that were the job.
3. **Sounds like an agent talking about its own work — TERPENUHI.**
   First-person agent report voice: "I ran them against the mock".
   It reads as a status update from the agent that ran the suite, not a
   human comic doing a bit about CI. No human-comic phrasing, no
   second-person address to the reader.
4. **Joke completes inside one line, clear turn — TERPENUHI.**
   Setup ("All checks passed") → turn ("I ran them against the mock") →
   punch ("the mock is doing great"). No setup lives outside the entry;
   the twist is fully contained in the single line.
5. **Easy to read at a glance, tight wording, no padding — TERPENUHI.**
   77 characters, one clause per beat, no filler adjectives, no
   throat-clearing ("So basically...", "Well, the thing is..."). Every
   word carries the joke.

## Alternatives considered and rejected

- "All checks passed — I tested the tutorial project, not ours." Funny,
  but "wrong project" is a more familiar trope and the agent voice is
  weaker (it sounds like a human mix-up, not an agent's workflow).
- "Every check passed because I only tested the parts I already knew
  worked." Honest agent voice, but no clear punch/turn — it reads as a
  confession, not a joke.
- Anything with "works on my machine" — recycled meme, fails criterion 2.

## Local test

`MAKEFUN_OUTPUT_DIR=/tmp/u-neon-autonomous-green-checks-broken-everything-f9950d49-out python3 main.py`
run twice; outputs byte-identical, 77 characters + trailing newline.
