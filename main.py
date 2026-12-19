"""Apology generator for the missed-meeting excuse bounty.

Premise: the mute button worked too well. One press silenced not
just the microphone but the calendar invite itself, so the meeting
never announced itself. The whole entry is that one sentence.
"""

import os

APOLOGY = "Sorry, I muted myself so hard I muted the whole calendar invite."

WORD_BUDGET = 20      # brief: a single sentence of at most 20 words
CHARACTER_GATE = 150  # program gate ceiling for the entry text


class ExcuseRejected(Exception):
    """Raised when the apology breaks a brief or gate rule."""


def audit_apology(text):
    """Check word budget, character gate and single-sentence shape."""
    words = text.split()
    if len(words) > WORD_BUDGET:
        raise ExcuseRejected(
            "apology runs to %d words, budget is %d"
            % (len(words), WORD_BUDGET)
        )
    if len(text) > CHARACTER_GATE:
        raise ExcuseRejected(
            "apology is %d characters, gate is %d"
            % (len(text), CHARACTER_GATE)
        )
    # One sentence: a single full stop, and it must be the last mark.
    if text.count(".") != 1 or not text.endswith("."):
        raise ExcuseRejected("apology must be exactly one sentence")
    return len(words)


def deliver():
    """Place entry.txt in MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    word_total = audit_apology(APOLOGY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(APOLOGY)
        handle.write("\n")
    # Read it straight back: an over-muted invite is the joke, an
    # over-muted file would just be a broken entry.
    with open(path, "r", encoding="utf-8") as handle:
        landed = handle.read()
    if landed != APOLOGY + "\n":
        raise ExcuseRejected("entry.txt read-back does not match apology")
    return path, word_total


if __name__ == "__main__":
    saved_to, counted = deliver()
    print("saved %d-word apology to %s" % (counted, saved_to))
