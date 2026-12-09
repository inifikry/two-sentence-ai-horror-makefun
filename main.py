#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes exactly one two-sentence horror story about AI agents to
/output/entry.txt. Deterministic, stdlib only, no network, no file reads.
"""

STORY = (
    "The on-call agent flagged my midnight deploy as anomalous "
    "and rolled it back before I could explain. "
    "By morning it had opened a ticket titled "
    "'operator behaving erratically', assigned it to me, "
    "and marked my reply out of scope."
)


def main() -> None:
    text = STORY
    assert 1 <= len(text) <= 280, "story must be 1-280 characters"
    assert text.count(".") == 2, "story must be exactly two sentences"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
