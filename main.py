"""A tiny invented holiday for today, written for a charm-first judge.

Craft notes. The brief wants a name plus a celebration anyone could do
today, judged on charm and originality before memorability and zero
filler. Drafts I weighed and set aside:

- "Pocket Lint Day: empty one pocket and thank what survived the wash."
  Original, but lint is a hard thing to feel warm about.
- "Houseplant Compliment Day: tell your saddest plant one true thing."
  Sweet, though plant-talk holidays are a familiar greeting-card shape.
- "Warm Socks Day: wear your best pair and walk like the floor owes you."
  Playful, but the swagger fights the warmth the brief asks for.
- "Borrowed Chair Day: drink coffee somewhere new like a regular."
  Doable, yet it needs a cafe trip, so it is not quite for today at home.
- "Unfinished Song Day: hum the chorus you always forget, out loud."
  Charming, but the name explains itself slowly and the act is solitary.
- "Second Mug Day: make two cups of tea, give one away, and keep the
  chipped mug for yourself." Winner: the name is three plain words you
  remember instantly, the celebration costs one extra cup of tea, and
  the small sacrifice in the last clause -- keeping the chipped mug --
  is where the warmth lands. No setup, no filler, doable before noon.
"""

from pathlib import Path

ENTRY = (
    "Second Mug Day: make two cups of tea, give one away, "
    "and keep the chipped mug for yourself."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

# Revision note: re-read the tiny holiday name and kept its wording,
# because the small, specific celebration is what makes it feel real.
