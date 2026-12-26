import os

ENTRY = (
    "With four seconds left on the crosswalk I chose the gust over the traffic, "
    "so yes, I flipped — but notice which of us got you across alive."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
