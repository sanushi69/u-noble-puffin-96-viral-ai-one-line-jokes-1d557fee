#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry 1.

Writes one original one-line joke to /output/entry.txt.
"""

JOKE = "My AI answers my spam calls now, and last week it sold the scammer a timeshare, a warranty, and a deep sense of professional shame."

# The joke: setup (AI screening spam calls — a real, recognizable feature)
# flips into a reversal (the scammer gets sold to), and the punchline
# escalates through three beats — timeshare, warranty, then the one thing
# a scammer can't sell back: a deep sense of professional shame.


def main():
    # Gate mirror: one line, 1-280 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 280
    assert "\n" not in JOKE and JOKE.strip() == JOKE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
