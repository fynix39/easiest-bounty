"""Write the entry word for 'The Easiest Bounty in the World'.

The entry is one word: hiraeth -- a Welsh word for a deep, aching
longing for a home that is lost, or that never was. It was chosen
because it lands in a single breath on every judge criterion at once:
it is exactly one real word; it makes the reader feel something
immediately (longing, homesickness, grief for a place); it carries
real emotional charge rather than reading as filler; it is fresh and
unexpected next to the obvious beautiful-word picks (petrichor,
serendipity, ephemeral) that flood this kind of contest; and it
stands alone -- the sound of the word itself is melancholy, needing
no explanation to hit. It is also rare enough that a byte-identical
duplicate from another entrant is unlikely.

The output is fixed text, written deterministically: the same seven
bytes on every run, with no trailing newline (smallest possible
entry, which is the first tie-break after playoff games).
"""

import os

WORD = "hiraeth"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Self-check: the file must hold exactly one word, nothing else.
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, f"entry mismatch: {written!r}"


if __name__ == "__main__":
    main()
