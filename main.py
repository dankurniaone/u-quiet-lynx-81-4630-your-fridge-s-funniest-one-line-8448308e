import os

LINE = (
    "Tom, you told your wife you threw that cheese away. "
    "You eat it in my light at 2 a.m., and now she wants me "
    "replaced for smelling of it."
)


def write_to(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "output"])
    written = False
    for directory in candidates:
        try:
            write_to(directory)
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
