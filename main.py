"""Entry for the "One Packet, One Genius Upgrade" competition.

A one-sentence instant-noodle upgrade: a sizzling tadka of mustard seeds,
curry leaves and garlic poured over the noodles. Writes the line to
/output/entry.txt.
"""

import os

LINE = "Pop mustard seeds, curry leaves and sliced garlic in hot oil till they crackle, then pour it sizzling over the noodles: strands turn glossy, and the steam smells of toasted spice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
