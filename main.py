import os
import sys

LINE = "Error EAT_404: dinner not found, six guests already at the table, and the pizza place closed at eight."
OUT = "/output/entry.txt"


def fail(reason):
    print("error: " + reason, file=sys.stderr)
    raise SystemExit(1)


def main():
    text = LINE.strip()
    if not text:
        fail("entry is blank or only whitespace")
    if len(text) < 1 or len(text) > 180:
        fail("entry must be 1 to 180 characters, got %d" % len(text))
    words = text.split()
    if len(words) > 25:
        fail("entry must be at most 25 words, got %d" % len(words))
    if text.count(".") != 1 or not text.endswith("."):
        fail("entry must be exactly one sentence ending in a period")

    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(text)

    with open(OUT, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        fail("read-back mismatch: file does not match the entry")

    print("wrote %d characters to %s" % (len(written), OUT))


if __name__ == "__main__":
    main()
