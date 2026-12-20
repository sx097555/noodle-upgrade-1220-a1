"""One Packet, One Genius Upgrade — make.fun entry.

Writes one sentence (at most 180 characters) naming the single best
real-world upgrade that turns instant noodles into a restaurant-grade
bowl, to /output/entry.txt.

The upgrade is the classic egg-yolk-and-mayo emulsion: whisked into the
hot noodle water it turns thin, salty soup into a silky, golden,
garlicky broth that coats the noodles the way a long-simmered tonkotsu
does — one cheap pantry trick, no extra cooking.
"""

import os

ENTRY = (
    "Whisk an egg yolk, a spoon of mayo and grated garlic into the "
    "steaming noodle water, and the thin soup turns silky, golden and "
    "garlicky, clinging to every strand like tonkotsu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
