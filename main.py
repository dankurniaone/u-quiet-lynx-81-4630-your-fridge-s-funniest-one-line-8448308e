"""Writes the fridge's one-line complaint about its owner.

Tom eats cheese in the fridge light at 2am, cheese he told his
wife he threw away. Somehow the fridge is the one being replaced.
"""

import os

LINE = (
    "You stand in my light at 2am eating cheese you told your wife "
    "you threw away, Tom, and somehow I am the one who needs replacing."
)


def main():
    assert 1 <= len(LINE) <= 280
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
