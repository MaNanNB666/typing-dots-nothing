"""Typing-dots entry: print it, then mirror to /output."""
import os

TEXT = "You typed for a minute, then vanished — I reheated tea twice for that cliffhanger."


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
