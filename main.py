"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (UTF-8 text, 1-600 characters) to /output/entry.txt.
Python 3, standard library only, no network. Deterministic: the same
pitch string is written on every run.
"""

import os

PITCH = (
    "Meet the Kilo Crusher: one whole kilo of pizza that eats like a cheat meal "
    "and counts like a gym meal. The dough is 250 g flour folded with 250 g "
    "fat-free Greek yogurt, brushed with 80 g tomato passata. On top: 150 g "
    "low-fat mozzarella, 30 g parmesan, 200 g chicken breast, and 40 g peppers "
    "and onion, nearly 160 g protein in the full kilo. Baked at 220 C for 12 "
    "minutes, the crust blisters and chars at the edges, the sauce bubbles, and the cheese "
    "pulls in golden strands. Shop-bought ingredients, one tray, first try. "
    "This is real pizza that just happens to carry nearly 160 g protein."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
