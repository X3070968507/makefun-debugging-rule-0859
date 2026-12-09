import os

ENTRY = (
    "If you can't reproduce it, you're guessing: shrink it to the smallest "
    "failing case, print what you merely assumed, then change one thing per test."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
