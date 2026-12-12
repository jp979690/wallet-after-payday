"""Write the wallet's one honest line the day after payday.

The entry is a single line, at most 200 characters, in the wallet's
own voice: payday pride, then rent, a Steam sale and one generous
tip that emptied it before February even arrived.
"""

import os

LINE = (
    "Yesterday I was a savings account with a zipper; then rent took "
    "$900, the Steam sale took $63, and you tipped the delivery guy "
    "$20 like a man who had never met February."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Local runs without a writable /output still show the line.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
