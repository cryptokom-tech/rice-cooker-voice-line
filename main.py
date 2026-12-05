"""Write the rice cooker's one line to /output/entry.txt."""

import os

LINE = (
    "For nine years you've measured the water with your finger. "
    "I came with a cup. It's inside me."
)


def main() -> None:
    # Gate self-check: 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
