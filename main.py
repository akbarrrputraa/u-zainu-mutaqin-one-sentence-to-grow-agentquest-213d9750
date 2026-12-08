"""One Sentence to Grow AgentQuest: write the entry sentence to /output/entry.txt."""

import os

SENTENCE = (
    "Give every badge holder an invite link that mints a matching duo badge "
    "only after the invited friend mints their first badge and both check in "
    "together for 7 days, turning holders into recruiters with a daily reason "
    "to return."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 240 characters, one sentence, no trailing newline.
    assert 1 <= len(SENTENCE) <= 240
    assert "\n" not in SENTENCE and SENTENCE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
