import os

ENTRY = (
    "Microwave 2 eggs + cottage cheese 90s; stir in cheddar, salsa & hot sauce, "
    "crumble buttered toast on top: fluffy, molten, tangy, spicy, crunchy, ~32g protein, "
    "4 minutes, one bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
