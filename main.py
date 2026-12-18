"""Velvet Espresso reed diffuser: a deterministic room-scent recipe."""

import os

LINES = [
    "Velvet Espresso Reed Diffuser",
    "",
    "Mix: 120 ml grapeseed oil, 18 g cracked coffee beans, 1 vanilla pod "
    "(3 g), 4 g cacao nibs, 2 g dried orange peel, 2 cardamom pods, "
    "6 rattan reeds.",
    "",
    "1. Toast beans in a dry pan 2 minutes; cool 5 minutes. Split vanilla, "
    "scrape seeds; crush cardamom.",
    "2. Add all but reeds to oil in a heatproof jar. Stand in 60 C water "
    "90 minutes, swirling every 15 minutes; never boil.",
    "3. Cool, cover, rest 48 hours in the dark. Strain through a coffee "
    "filter into a 150 ml bottle.",
    "4. Insert reeds, wait 1 hour, flip them. Flip every 3 days; replace "
    "oil and reeds after 4 weeks.",
    "",
    "Scent: espresso in creamy vanilla and dark cacao, lifted by orange "
    "and cardamom, neither note shouting. Room only, not for skin; keep "
    "from heat, children and pets, ventilate if strong.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
