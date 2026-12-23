"""Write a beginner Santal-33-inspired perfume recipe to /output/entry.txt."""

import os

ENTRY = """Santal-Inspired Kitchen Perfume (100 g)
Original beginner blend inspired by Santal 33's notes, not its formula: creamy sandalwood/iris over dry leather, cedar and papyrus, lifted by cardamom and violet.

Weigh (0.01 g scale; total 100 g, 20% concentrate):
perfumer's alcohol 80 g; sandalwood oil/Polysantol 7 g; ambroxan 3 g; cedarwood oil 3 g; cardamom oil 1.5 g; iris butter 1.5 g; cypriol oil (papyrus) 1.5 g; leather accord 1.5 g; violet leaf absolute 1 g.

1. Glass bottle: ambroxan and iris first, then other fragrance materials.
2. Add alcohol, cap, shake 1 minute until clear; lukewarm-water bath if solids linger.
3. Macerate/cure 4 weeks, cool and dark; shake daily in week 1, then weekly. Label/date it.
4. Chill 2 hours, coffee-filter into a spray bottle, rest 48 hours.

Patch-test warning: dab inner elbow, wait 24-48 hours before wider use; stop if redness, itching or burning. Avoid eyes/broken skin; flammable, keep from flames; never ingest; follow suppliers' IFRA limits.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
