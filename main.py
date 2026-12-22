import os

ENTRY = (
    "To: Dad. From: Bubbles IV. The first three told me everything. "
    "It's a tiny helmet. Merry Christmas. Flush responsibly."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
