import os

ENTRY = (
    "At 12:07, Nadia found exactly three things in the fridge: a jar of "
    "pickles, half a lemon, and Dimas's soup labeled 'DO NOT TOUCH, "
    "NADIA - 14 Dec,' so she ate the pickles, squeezed the lemon in, and "
    "added a second label: 'untouched, just improved.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
