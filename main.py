"""One Word for Monday: write the replacement name for Monday.

Entry: "Prime" — one word, 5 characters.

Candidate scoring (judge criteria, in order):
  1. Prime    — name-like noun, 1 syllable, brisk ("first, best"),
                "See you Prime" / "on Prime" slides into any Monday sentence.
  2. Dawn     — name-like, fresh-start feel, but collides with the
                time-of-day meaning ("at dawn on Dawn" reads odd).
  3. Morrow   — name-like and old-rooted, but slightly gloomy/poetic,
                less brisk than a working week's first day.
  4. Startday — descriptive compound, reads as a description not a
                name; "Startday morning" is redundant.
  5. Onward   — an adverb/mood word, not a name; "on Onward" is awkward.

"Prime" wins: it is the only candidate that is a true name, instantly
sayable and memorable, brisk rather than gloomy, and clean in every
ordinary Monday sentence.
"""

import os

WORD = "Prime"


def _check_gate(word):
    # Gate: 1-20 UTF-8 chars, exactly one word, no spaces.
    assert 1 <= len(word) <= 20, "word outside 1-20 char gate"
    assert word == word.strip() and " " not in word, "must be one word"


def main():
    _check_gate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
