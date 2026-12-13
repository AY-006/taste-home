import os

TEXT = (
    "Tomato egg stir-fry: salt the tomatoes first, cook them until they "
    "melt into sauce, then fold in barely-set eggs so it tastes like "
    "home, not ketchup."
)


def main():
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
