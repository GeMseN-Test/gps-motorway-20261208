"""One GPS line for a completely lost driver.

The comedy is the unit's calm certainty: it announces a six-lane
motorway, sees a muddy lane with cows, and refuses to blink.
"""

import os

LINE = (
    "In 800 metres, merge onto the six-lane motorway. "
    "If it still looks like one muddy lane with cows, "
    "that is the motorway. Mind the cows."
)


def main() -> None:
    # The grader mounts a writable /output; locally, fall back beside us.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
