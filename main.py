import os

# Fixed entry text, revised to name trap and move.

ENTRY = "When it fails only in production, log the inputs you swore were impossible; the bug is usually your assumption wearing a timestamp."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
