#!/usr/bin/env python3
"""New Plan: I Am Following You Now — entry program.

Writes one line (70 characters) to /output/entry.txt: the thing a GPS
unit says out loud to a driver who is completely lost, at the moment it
quietly hands the job over. Three beats in the device's own chirpy
announcement voice: a cheerful new plan, the surrender of the lead, and
the deadpan compliment that the lost driver clearly knows something the
satellites do not. The joke is the reversal of authority — the machine
that is supposed to know the way admits the human does — delivered in
the same chirpy tone it uses for "turn left in 200 metres".
"""

from pathlib import Path

LINE = "New plan: I am following you now. You clearly know something I do not."

# Same bytes on every run: the output is fully deterministic.
# The line is one line by construction: guard it, so a future edit that
# accidentally wraps it fails loudly instead of shipping two lines.


def main():
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.parent.is_dir():
        raise SystemExit("cannot write /output/entry.txt: /output is not a directory")
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
