"""Midnight, and the pillow finally gets the last word.

Heavy head, freezing feet, and somehow the pillow stays soft.
"""
import os

PARTS = [
    "Your head is heavy,", "your feet are freezing,",
    "and somehow I'm still the soft one.",
]


def render() -> str:
    return " ".join(PARTS)


if __name__ == "__main__":
    text = render()
    assert 1 <= len(text) + 1 <= 140, "outside gate 1-140"
    assert text.endswith("."), "line must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
