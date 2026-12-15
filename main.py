"""Write a one-line excuse for missing a 9 AM call to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, my toddler hid my phone in my left shoe — "
    "your 9 AM call rang from inside my footwear."
)


def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        # Local testing fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
