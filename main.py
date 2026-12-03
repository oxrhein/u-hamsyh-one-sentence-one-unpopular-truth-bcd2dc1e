"""One Sentence, One Unpopular Truth entry.

Writes a single brutally honest sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The truth stings because it is specific and quietly agreed with:
your "busy" friends are not busy at all — your messages just are
not interesting enough to answer first. The twist lands on the
last word. One sentence only, 95 characters — inside the 200-character gate.
"""

import os

ENTRY = (
    "Your 'busy' friends aren't busy — your messages just aren't "
    "interesting enough to answer first."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
