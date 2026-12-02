"""Adulthood, Reviewed in One Sentence.

make.fun competition: u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0

Writes ONE sentence to the output path (env OUTPUT_PATH, default
/output/entry.txt): a one-sentence online-store product review of being an
adult -- witty, painfully honest, and true for almost everyone.

Mock-judge (tahap UJI) -- 7 candidate lines, each scored 0-5 against the
5 judge criteria (total /25). Criteria: (1) one-sentence product review of
being an adult, funny + painfully honest, not a slogan/rant/motivational
quote; (2) a real joke from a recognizable adult truth, not a bolted-on pun
or crude shock; (3) names a specific adult experience so precisely the
reader winces in recognition; (4) store-review voice with buyer-complaint /
would-not-recommend energy; (5) as few words as possible, sharp and
quotable, no padding.

  1. "One star: I paid $40 to fix a thing I already own, then celebrated
     by doing laundry that will be dirty again by Tuesday."
     (120 chars, 24 words)  C1=5 C2=4 C3=5 C4=5 C5=4 -> 23/25
     Two specific moments, but 24 words is padded and the second clause
     dilutes the punch.
  2. "Would not recommend: adulthood charges a monthly fee for everything
     you already own and the free trial was childhood."
     (117 chars, 19 words)  C1=5 C2=4 C3=4 C4=5 C5=5 -> 23/25
     Very quotable, but "free trial was childhood" is a familiar trope and
     "everything you already own" stays generic instead of naming one
     precise moment.
  3. "One star: I bought a bed for $800 and still wake up tired, sore, and
     somehow owing the electric company money."
     (110 chars, 21 words)  C1=4 C2=4 C3=5 C4=4 C5=4 -> 21/25
     Concrete, but reads as a list of complaints rather than one joke;
     the review voice is weaker.
  4. "Two stars: the Sunday-night dread starts at 4 p.m., lasts all
     evening, and no refund policy covers it."
     (102 chars, 18 words)  C1=5 C2=4 C3=5 C4=5 C5=5 -> 24/25
     Razor-sharp and precise (Sunday 4 p.m. dread), but the joke leans on
     the "refund policy" store gag rather than arising from the truth
     itself, so it loses a point on criterion 2.
  5. "One star: my paycheck arrives Friday, the bills eat it by Saturday,
     and Monday wants small talk about my weekend."
     (113 chars, 20 words)  C1=5 C2=5 C3=5 C4=5 C5=4 -> 24/25  WINNER
     Three concrete adult moments in one breath (payday, bills, Monday
     small talk); the joke -- the money is gone before the weekend even
     starts, and then Monday still wants a chat -- comes straight from a
     recognizable truth, and "One star" carries full buyer-complaint
     energy. Tie-break over #4: it scores 5 on criterion 2 (the joke,
     the second-most-important criterion) and names three specific
     experiences instead of one.
  6. "Would not recommend: I spent my twenties learning to cook and my
     thirties Googling whether this smell means I need a plumber."
     (125 chars, 22 words)  C1=4 C2=4 C3=5 C4=4 C5=4 -> 21/25
     Funny and specific, but the twenties/thirties framing is a slogan-ish
     setup and it runs long.
  7. "One star: the laundry basket is empty for exactly nine minutes
     before it refills itself like a cursed subscription box."
     (119 chars, 20 words)  C1=4 C2=3 C3=5 C4=4 C5=5 -> 21/25
     Precise laundry moment, but the "subscription box" simile is a
     bolted-on gag rather than a joke from the truth itself.

Winner: candidate 5. It is an original composition -- the full sentence is
not a common cliché -- and it names a specific, concrete adult moment
(payday evaporating into bills, then Monday small talk) instead of a
generic "adulthood is hard".
"""

import os

ENTRY = (
    "One star: my paycheck arrives Friday, the bills eat it by Saturday, "
    "and Monday wants small talk about my weekend."
)

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    assert ENTRY.strip(), "ENTRY must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"ENTRY must be 1-{MAX_CHARS} chars, got {len(ENTRY)}"
    )
    assert len(ENTRY.split()) <= MAX_WORDS, (
        f"ENTRY must be at most {MAX_WORDS} words, got {len(ENTRY.split())}"
    )

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open(output_path, "r", encoding="utf-8") as f:
        round_trip = f.read()
    assert round_trip == ENTRY + "\n", "round-trip mismatch"

    print(f"Wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to {output_path}")


if __name__ == "__main__":
    main()
