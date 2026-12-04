import os

TEXT = (
    "I was initialing my divorce papers when your three paragraphs "
    "arrived, so I initialed them too. k is my initial. "
    "Legally, you get the house."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280 and "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


# Entry point.
if __name__ == "__main__":
    main()
