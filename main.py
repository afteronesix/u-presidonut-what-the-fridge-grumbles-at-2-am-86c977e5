"""Write the fridge's 2 AM grumble to entry.txt.

Candidates weighed: expired yogurt, unchanged leftovers, gossiping
cheese. The cheese wins: cold voice, specific repeat visits, and a
social consequence saved for the end.
"""

import os

LINE = (
    "Close the door. The cheese has seen you three times tonight "
    "and it's starting to gossip."
)


def main():
    # Gate: 1-139 characters, one line.
    assert 1 <= len(LINE) <= 139 and "\n" not in LINE and LINE.strip()
    assert LINE.startswith("Close the door")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
