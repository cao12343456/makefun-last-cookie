"""Write the last cookie excuse entry to /output/entry.txt."""

import os

ENTRY = "I ate the last cookie to protect it from becoming evidence in tomorrow's kitchen investigation."


def output_dir():
    # Grader writes to /output; local runs fall back to ./output.
    """Prefer the grader's /output, fall back to a local output/ folder."""
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
