import os

ENTRY = (
    "To: Dad. From: Bubbles IV. The first three told me everything. "
    "It's a tiny helmet. Merry Christmas. Flush responsibly."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
