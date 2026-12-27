import os

# Candidates weighed: Maya spinach promise, 2 a.m. cheese confession,
# brother's birthday cake evidence, unlabelled soup cross-examination,
# Dad's untouched yogurts, hot soup steam. The spinach line won on a
# named person, a weekly ritual, and blame landing back on the fridge.
LINE = (
    "Every Sunday you promise Maya you'll cook the spinach, so I keep "
    "it fresh till Thursday, when you sniff it and blame me for the smell."
)


def write_entry():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
