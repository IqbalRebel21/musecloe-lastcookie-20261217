"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one funny excuse line (at most 120 characters) for eating the
last Christmas cookie to /output/entry.txt, as the bounty requires.
"""

import os

# The winning line, picked from sixteen candidates scored against the
# judge brief in order: a real excuse for eating the last Christmas
# cookie first, then first-read laugh from a surprising turn,
# originality (no stock line, no cheap pun), short and well timed with
# the punchline last, and family-friendly plain English with no brands.
#
# Why this one: the excuse is explicit ("I had to eat"), the turn
# reframes the cookie as a witness who must be silenced, and the
# advent-calendar detail is a second, specific Christmas image that
# lands as the final words. It beat a gingerbread staring contest,
# Grandma assigning cookie fractions, and Dad's "crumb tax" in pairwise
# comparison because its stakes and surprise arrive fastest.
LINE = (
    "I had to eat the last Christmas cookie"
    "—it was the only witness to what I did to the advent calendar."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
