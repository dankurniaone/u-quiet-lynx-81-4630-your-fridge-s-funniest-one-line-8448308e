"""Write the fridge's one-line complaint to the entry file."""

import os

COMPLAINT = (
    "Every Sunday you promise Maya you'll cook the spinach, so I keep "
    "it fresh till Thursday, when you sniff it and blame me for the smell."
)


def destinations():
    places = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        places.append(os.path.join(configured, "entry.txt"))
    places.append("/output/entry.txt")
    places.append(os.path.join("output", "entry.txt"))
    return places


def main():
    for place in destinations():
        parent = os.path.dirname(place)
        try:
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(place, "w", encoding="utf-8") as stream:
                stream.write(COMPLAINT + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
