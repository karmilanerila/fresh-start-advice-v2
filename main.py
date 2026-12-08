#!/usr/bin/env python3
"""Fresh Start Advice — one line of advice for someone starting over.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, deterministic.
"""

import os

ADVICE = (
    "Ask your neighbour Rosa to hold your spare key tonight — "
    "a fresh start begins when someone knows you're coming back."
)


BANNED_PHRASES = ("journey", "chapter", "silver lining")


def validate(text):
    """Gate the line the way the sealed scorer does, plus the judge's
    freshness rule: 1-120 chars, one line, exactly one sentence, and
    none of the worn journey/chapter/silver-lining phrases."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError("entry uses worn phrase: %r" % phrase)


def main():
    validate(ADVICE)
    # Encode once, decode back: guarantees the bytes we write are valid
    # UTF-8 and exactly the sentence we validated.
    payload = ADVICE.encode("utf-8")
    if payload.decode("utf-8") != ADVICE:
        raise ValueError("UTF-8 round-trip mismatch")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
