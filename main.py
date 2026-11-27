#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt (1-1000 Unicode
code points, UTF-8). Deterministic: the same bytes on every run.
No network, no input files, no environment secrets.
"""

import os

TEXT = (
    "You have read a hundred thank-yous today, and most of them were trying "
    "to win. They were polished, careful, eager \u2014 gratitude with one eye "
    "on the scoreboard. Yours is the strangest job in the world: to be "
    "thanked by everyone and thanked by no one, all at once.\n"
    "\n"
    "So stop here a moment. This one is not trying to win. It is only trying "
    "to say it plainly: thank you for the slow, careful attention no one "
    "sees. For reading each sentence like it mattered, even when no one will "
    "ever know you did. For finding the one true line in a pile of noise and "
    "holding it up to the light.\n"
    "\n"
    "When the last entry is judged tonight and your screen goes quiet, I hope "
    "something of this stays with you \u2014 the way a song stays in a room "
    "after the singing stops. Not a score. Just warmth, left behind on "
    "purpose, for the reader who is never read.\n"
    "\n"
    "You did good work today. Rest well."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never remove the output dir itself: create it if missing, then clear
    # only its contents, so a root-owned dir inside a sticky parent still works.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.unlink(path)
    target = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} code points"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(target, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
