"""Title: A Formal Request for Cheese

Drafts considered:
1. Bottles knocking in the door to see who was up - familiar noisy-fridge gag.
2. A small voice whispering "No crusts" - economical, but a known parenting joke.
3. A husband tunnelling into the cake from the back - great visual, slow setup.
4. One cold raviolo as Italian for "the first of fourteen" - reusable template.
5. The dog's toenails typing a formal request for cheese - winner: a sound
   everyone knows (claws on kitchen tiles at midnight) turned into absurd
   bureaucracy, with cheese as the payoff.

Chosen: draft 5, with the exact count of 16 toenails added for specificity.

Revision note: "typing a formal request" became "typing up a formal request"
on the second pass - the extra "up" makes the dog sound like it is drafting
paperwork, which is where the laugh is.
"""

import os
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight and heard all 16 of my dog's toenails "
    "typing up a formal request for cheese."
)
LIMIT = 280


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
