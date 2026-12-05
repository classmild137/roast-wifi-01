#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi - make.fun entry.

Writes one line, 1-180 chars, to /output/entry.txt: a roast of the
entrant's own Wi-Fi network and the way it keeps betraying them.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-180 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.

The roast's angle, against the judge's brief: a precise, recognisable
betrayal (it dies exactly when the call matters, revives the moment you
quit), an unexpected turn (hostage negotiator with commitment issues),
and one breath of rhythm — built to be repeated at dinner.
"""

import os

LINE = (
    "My Wi-Fi waits for the call that matters, drops dead mid-sentence, "
    "then reconnects the second I give up — it is not a network, it is a "
    "hostage negotiator with commitment issues."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-180")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
