import os

LINE = "Rename Uranus 'The Sideways Nap': it rolls around the Sun tipped over, like it fell asleep mid-orbit."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
