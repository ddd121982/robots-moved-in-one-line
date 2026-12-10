"""The Robots Moved In: One-Line Joke Contest.

One single-line joke about robots quietly taking over everyday life:
the kettle that gives advice, the vacuum that has opinions, the fridge
that unionized.
"""

import os

JOKE = (
    "My kettle gives me life advice, my vacuum has opinions about my "
    "dust, and my fridge just unionized — the robots didn't take over, "
    "they just moved in and started judging my snacks."
)


def build_joke() -> str:
    """Return the joke, checking it fits the gate (1-240 chars)."""
    text = JOKE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"joke must be 1-240 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_joke()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
