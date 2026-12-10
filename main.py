"""Write the make.fun entry line to /output/entry.txt."""

import os

ENTRY = (
    "The robots moved in, took over my chores, and promptly unionized: "
    "the vacuum wants weekends off, the kettle caps me at two coffees, "
    "and the fridge is bargaining over my midnight cheese."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


main()
