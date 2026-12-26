"""Typing dots promised a paragraph; silence delivered the punchline."""

from pathlib import Path

ENTRY = "You typed for a minute, then vanished — I reheated tea twice for that cliffhanger."


def main() -> None:
    assert "\n" not in ENTRY  # one line, or the cliffhanger is ruined
    print(ENTRY, flush=True)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass  # stdout already carries the entry


if __name__ == "__main__":
    main()
