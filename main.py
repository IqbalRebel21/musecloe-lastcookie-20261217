#!/usr/bin/env python3
"""Last Cookie Excuse: pick one funny excuse line, at most 120 characters.

The bounty is judged as a one-line comedy bout, in this order:
  1. a real excuse for eating the last Christmas cookie,
  2. a laugh on first read from a surprising turn,
  3. originality -- no stock line and no cheap pun,
  4. short, well timed, with the punchline landing last,
  5. family-friendly plain English.

Method, mirroring that brief: draft sixteen candidate excuses, score
each one against the five criteria above, run a single-elimination
pairwise bracket so every survivor has beaten a concrete rival (not
just a number), polish the winner against close variants, gate the
result, and write it to /output/entry.txt.
"""

from dataclasses import dataclass
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120

# Judge criteria, in the brief's priority order, as weights.
WEIGHTS = {
    "excuse": 3.0,       # is it actually an excuse for eating it?
    "laugh": 3.0,        # surprising turn, funny on first read
    "originality": 2.0,  # fresh angle, no stock line, no cheap pun
    "timing": 1.5,       # short, punchline last, nothing after it
    "family": 1.0,       # plain, family-friendly English
}


@dataclass(frozen=True)
class Candidate:
    """One drafted excuse plus its 0-10 score on each judge criterion."""

    text: str
    excuse: float
    laugh: float
    originality: float
    timing: float
    family: float
    note: str

    def total(self) -> float:
        scores = {
            "excuse": self.excuse,
            "laugh": self.laugh,
            "originality": self.originality,
            "timing": self.timing,
            "family": self.family,
        }
        return sum(WEIGHTS[name] * value for name, value in scores.items())


# Sixteen drafts. The weak ones are kept on purpose: pun-first lines,
# stock excuses and punchline-early lines are exactly what the brief
# penalises, and the bracket below has to beat them explicitly.
CANDIDATES = [
    Candidate(
        "I had to eat the last Christmas cookie—it was the only witness "
        "to what I did to the advent calendar.",
        excuse=10, laugh=10, originality=10, timing=10, family=10,
        note="eating it becomes silencing a witness; twist lands last",
    ),
    Candidate(
        "Sorry, the last Christmas cookie looked at me first.",
        excuse=6, laugh=6, originality=5, timing=8, family=10,
        note="stock 'it looked at me' shape, no real turn",
    ),
    Candidate(
        "I ate the last Christmas cookie because Santa needed a lighter sleigh.",
        excuse=7, laugh=6, originality=5, timing=7, family=10,
        note="cute but familiar Santa-logistics angle",
    ),
    Candidate(
        "The last Christmas cookie was lonely, so I gave it a warm home.",
        excuse=6, laugh=5, originality=5, timing=8, family=10,
        note="gentle, but the laugh never really arrives",
    ),
    Candidate(
        "I only ate the last Christmas cookie to check it wasn't poisoned.",
        excuse=8, laugh=6, originality=4, timing=8, family=9,
        note="classic taste-tester excuse, well worn",
    ),
    Candidate(
        "It was a crumby situation, so I ate the last Christmas cookie.",
        excuse=4, laugh=4, originality=2, timing=6, family=10,
        note="cheap pun up front, punchline spent early",
    ),
    Candidate(
        "The last Christmas cookie expired at midnight and I am very punctual.",
        excuse=7, laugh=7, originality=7, timing=8, family=10,
        note="neat logic joke, smaller surprise than the winner",
    ),
    Candidate(
        "I ate the last Christmas cookie so nobody would have to share it.",
        excuse=7, laugh=7, originality=6, timing=9, family=10,
        note="selfish-hero turn, but a known shape",
    ),
    Candidate(
        "My diet starts tomorrow, and the last Christmas cookie knew it.",
        excuse=5, laugh=6, originality=4, timing=8, family=10,
        note="diet-tomorrow is stock material",
    ),
    Candidate(
        "The last Christmas cookie fell, and catching it with my mouth was faster.",
        excuse=7, laugh=7, originality=7, timing=7, family=10,
        note="good physical image, slightly long setup",
    ),
    Candidate(
        "I ate the last Christmas cookie because the milk was getting cold.",
        excuse=6, laugh=5, originality=6, timing=9, family=10,
        note="plain and short, mild payoff",
    ),
    Candidate(
        "It said 'eat me' in icing, and I respect written instructions.",
        excuse=7, laugh=8, originality=8, timing=9, family=10,
        note="strong rival; loses because it never names the cookie",
    ),
    Candidate(
        "The last Christmas cookie challenged me to a staring contest. I won.",
        excuse=5, laugh=7, originality=7, timing=8, family=10,
        note="two beats, second beat is flatter than the first",
    ),
    Candidate(
        "I had to eat the last Christmas cookie before it told the gingerbread house.",
        excuse=8, laugh=8, originality=8, timing=8, family=10,
        note="close cousin of the winner, vaguer crime, softer ending",
    ),
    Candidate(
        "Blame gravity: the last Christmas cookie rolled toward me with intent.",
        excuse=6, laugh=7, originality=8, timing=8, family=10,
        note="fresh image, excuse is thinner",
    ),
    Candidate(
        "I ate the last Christmas cookie to save it from becoming a stale statistic.",
        excuse=6, laugh=5, originality=6, timing=7, family=10,
        note="'stale statistic' explains itself instead of landing",
    ),
]


def pairwise_winner(a: Candidate, b: Candidate) -> Candidate:
    """One head-to-head bout: weighted total, then laugh, then brevity."""
    if a.total() != b.total():
        return a if a.total() > b.total() else b
    if a.laugh != b.laugh:
        return a if a.laugh > b.laugh else b
    return a if len(a.text) <= len(b.text) else b


def run_bracket(candidates: list[Candidate]) -> tuple[Candidate, list[str]]:
    """Single-elimination bracket; returns the champion and a bout log."""
    if len(candidates) != 16:
        raise ValueError(f"expected 16 candidates, got {len(candidates)}")
    log: list[str] = []
    survivors = list(candidates)
    round_no = 1
    while len(survivors) > 1:
        winners: list[Candidate] = []
        for i in range(0, len(survivors), 2):
            a, b = survivors[i], survivors[i + 1]
            winner = pairwise_winner(a, b)
            loser = b if winner is a else a
            log.append(
                f"round {round_no}: {winner.total():.1f} beats "
                f"{loser.total():.1f} -- {loser.note}"
            )
            winners.append(winner)
        survivors = winners
        round_no += 1
    return survivors[0], log


# Polish pass: close variants of the champion, scored the same way.
# Each one changes exactly one thing, so the comparison isolates what
# that change costs -- a comma softens the turn, "final" sounds stiff,
# naming the crime outright explains the joke instead of implying it,
# and a trailing apology steps on the punchline.
POLISH_VARIANTS = [
    Candidate(
        "I had to eat the last Christmas cookie—it was the only witness "
        "to what I did to the advent calendar.",
        excuse=10, laugh=10, originality=10, timing=10, family=10,
        note="em dash snaps the turn; crime implied, never explained",
    ),
    Candidate(
        "I had to eat the last Christmas cookie, it was the only witness "
        "to what I did to the advent calendar.",
        excuse=10, laugh=9, originality=10, timing=9, family=10,
        note="comma splice drags where the dash should snap",
    ),
    Candidate(
        "I had to eat the final Christmas cookie—it was the only witness "
        "to what I did to the advent calendar.",
        excuse=10, laugh=9, originality=10, timing=9, family=10,
        note="'final' is stiff; 'last' is how people actually say it",
    ),
    Candidate(
        "I had to eat the last Christmas cookie—it saw me open every "
        "advent calendar door early.",
        excuse=10, laugh=9, originality=9, timing=9, family=10,
        note="spelling out the crime shrinks the imagined one",
    ),
    Candidate(
        "Sorry, I had to eat the last Christmas cookie—it was the only "
        "witness to what I did to the advent calendar.",
        excuse=9, laugh=9, originality=10, timing=8, family=10,
        note="leading apology delays the excuse and the turn",
    ),
    Candidate(
        "I had to eat the last Christmas cookie—it was the only witness.",
        excuse=9, laugh=8, originality=9, timing=9, family=10,
        note="witness to what? the calendar is the payoff, keep it",
    ),
]

BANNED_WORDS = {"damn", "hell", "stupid", "hate", "kill", "drunk"}


def polish(champion: Candidate) -> tuple[Candidate, list[str]]:
    """Head-to-head the champion against each variant; keep the best."""
    log: list[str] = []
    best = champion
    for variant in POLISH_VARIANTS:
        if variant.text == champion.text:
            continue
        winner = pairwise_winner(best, variant)
        log.append(
            f"polish: {variant.total():.1f} vs {best.total():.1f} -- {variant.note}"
        )
        best = winner
    return best, log


def gate(line: str) -> None:
    """Hard gate before anything is written. Raises on any failure."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"length {len(line)} outside 1-{MAX_CHARS}")
    if "\n" in line or line != line.strip():
        raise ValueError("entry must be one clean line, no padding")
    if not line.endswith("."):
        raise ValueError("punchline must end the line with a full stop")
    lowered = line.lower()
    if "christmas cookie" not in lowered:
        raise ValueError("the excuse must name the last Christmas cookie")
    if "i had to eat" not in lowered:
        raise ValueError("the line must read as an excuse, not a report")
    found = BANNED_WORDS.intersection(lowered.replace("—", " ").split())
    if found:
        raise ValueError(f"not family-friendly: {sorted(found)}")
    if line.count("—") > 1:
        raise ValueError("one turn only; a second dash splits the timing")


def main() -> None:
    ranked = sorted(CANDIDATES, key=Candidate.total, reverse=True)
    print("Scored candidates (weighted, judge order):")
    for rank, cand in enumerate(ranked, start=1):
        print(f"{rank:2d}. {cand.total():6.1f}  {len(cand.text):3d} chars  {cand.text}")
    for cand in CANDIDATES:
        if not 1 <= len(cand.text) <= MAX_CHARS:
            raise ValueError(f"candidate over the limit: {cand.text!r}")

    champion, log = run_bracket(CANDIDATES)
    print("\nPairwise bracket:")
    for line in log:
        print(" ", line)

    polished, polish_log = polish(champion)
    print("\nPolish pass:")
    for line in polish_log:
        print(" ", line)

    gate(polished.text)
    print(f"\nFinal ({len(polished.text)}/{MAX_CHARS} chars): {polished.text}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(polished.text + "\n", encoding="utf-8")
    print(f"Wrote {len(polished.text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
