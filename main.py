import os

LINE = (
    "It's Monday, you last descaled me in 2019, "
    "and I'm not slow — I'm brewing through archaeology."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
