"""Name Santa's backup reindeer in a single line.

The joke works in two beats. First the name itself: "Plan Bambi" folds
the backup plan into a deer the reader already knows, so the second-string
role lands before any explanation. Then the contrast that gives him a
life: Rudolph is famous enough to have a song, while the understudy only
gets called out in the fog. No setup, no explanation of the pun -- the
reader finishes it, which is where the grin is.
"""

import os

LINE = "Santa's backup reindeer is Plan Bambi: Rudolph gets the song, he gets the fog."


def main() -> None:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR, when set,
    # names that same directory for local and harness runs.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
