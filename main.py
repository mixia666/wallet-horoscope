"""Write one wallet horoscope for next week to /output/entry.txt.

The horoscope is a single line for a crypto wallet: the forgotten
coin moons, the loved one dumps, and the dip gets bought twice anyway.
Funny first, painfully true second.
"""

import os
import sys

# 19 words, 20 words or fewer. 95 characters.
HOROSCOPE = (
    "Next week, the coin you forgot moons, the one you love dumps, "
    "and you buy the dip twice anyway."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_horoscope(text):
    assert text.strip(), "horoscope must not be blank"
    assert "\n" not in text and "\r" not in text, "horoscope must be one line"
    assert 1 <= len(text) <= 140, "horoscope must be 1 to 140 characters"
    assert 1 <= len(text.split()) <= 20, "horoscope must be 20 words or fewer"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_horoscope(HOROSCOPE)
    store(destination(sys.argv), HOROSCOPE)


if __name__ == "__main__":
    run()
