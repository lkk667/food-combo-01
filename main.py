#!/usr/bin/env python3
"""Food-combo defense entry: write one defending line to /output/entry.txt."""

from pathlib import Path

DEFENSE = "Peanut butter on a burger isn't weird, it's engineering: salty crunch meets juicy beef, the bun is the handshake, and anyone who knocks it just hasn't let the melt happen yet."

LIMIT = 199


def run():
    sentence = DEFENSE.strip()
    if not sentence:
        raise SystemExit("defense is only white space; the gate requires text")
    count = len(sentence)
    if count < 1 or count > LIMIT:
        raise SystemExit(f"defense is {count} chars; the gate allows 1-{LIMIT}")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    run()
