"""Left on Read, One Sentence: Your Funniest Excuse.

Writes exactly one sentence to /output/entry.txt. Deterministic, no network.
"""

import os

SENTENCE = (
    "Sorry, I read it in a photo booth and panicked, so now there is a strip "
    "of four photos of me realising I owed you a reply, and I have been "
    "avoiding the evidence ever since."
)


def main() -> None:
    # Gate guard: one sentence, 1-240 characters, no links or handles.
    assert 1 <= len(SENTENCE) <= 240
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    assert "http" not in SENTENCE and "@" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
