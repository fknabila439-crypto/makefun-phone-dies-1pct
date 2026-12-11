"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry program.

Reads the entry line from LINE.txt (same directory) and writes it,
exactly once, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no clock, no randomness.
The gate checks /output/entry.txt is UTF-8 text of 1 to 140 characters.
The line here is 95 characters. The program validates the line itself
(single line, 1-140 characters, plain ASCII) before writing, so a bad line
fails loudly instead of producing an entry the gate would reject. The
validation also rejects non-ASCII characters, since the entry must be
plain ASCII: any stray curly quote or em dash fails the check here, in
the open, rather than silently passing a line the judge cannot read.
is a joke about a phone dying at 1% battery: a goodbye text typed one
letter per second, and the phone dies on the 'o' of 'goodbye' itself.
"""

import os

LINE_FILE = "LINE.txt"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, LINE_FILE), "r", encoding="utf-8") as f:
        line = f.read().strip()
    # Gate: exactly one line, 1-140 characters, plain ASCII, as the bounty
    # requires. Fail loudly here instead of writing an entry the sealed
    # gate rejects. The strip above means a trailing newline in LINE.txt
    # is not counted; the length check below is on the stripped line.
    if not line or "\n" in line or len(line) > 140:
        raise ValueError("entry line must be a single line of 1-140 characters")
    try:
        line.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry line must be plain ASCII") from exc
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
