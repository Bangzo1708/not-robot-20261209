"""Funniest "I'm Not a Robot" Proof Wins: one human proof, one sentence.

One sentence, at most 25 words, written to /output/entry.txt.
The proof pairs a concrete childhood memory with a present-day bodily
reaction, then closes with the verdict that no robot holds a grudge
that long.
"""

from pathlib import Path

ENTRY = (
    "I still flinch at a stapler because one bit my thumb "
    "in third grade, and no robot holds a grudge that long."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, f"word count out of range: {len(words)}"
    assert 1 <= len(ENTRY) <= 250, f"char count out of range: {len(ENTRY)}"
    assert ENTRY.endswith(".")
    Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
