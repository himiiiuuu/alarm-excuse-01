import os

TEXT = (
    "Sorry I'm slow. Someone set me to decaf on Friday as a joke, "
    "and I believed in myself all weekend."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
