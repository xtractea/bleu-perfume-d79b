"""An inspired-by Bleu de Chanel perfume recipe."""

NOTES = [
    ("grapefruit and mint", "top"),
    ("ginger and nutmeg", "heart"),
    ("cedar, sandalwood and incense", "base"),
]


def recipe() -> str:
    layers = "; ".join(f"{stage}: {note}" for note, stage in NOTES)
    return (
        f"Inspired-by blue perfume — {layers}; "
        "blend at 18% in perfumer's alcohol and macerate 3 weeks in the dark."
    )


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe() + "\n")
