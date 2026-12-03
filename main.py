"""The One Percent Excuse — entry program.

Writes the single dying line of a laptop at 1% battery to
/output/entry.txt. Stdlib only; paths resolved from this file.
"""

import os

LINE = "I saved my final one percent for an emergency, and you spent it on a fireplace screensaver — enjoy the warmth."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
