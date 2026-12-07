#!/usr/bin/env python3
"""New Plan: I Am Following You Now — entry program.

Writes one line (71 characters) to /output/entry.txt: the thing a GPS
unit says out loud to a driver who is completely lost, at the moment it
quietly hands the job over. Three beats in the device's own chirpy
announcement voice: a cheerful new plan, the surrender of the lead, and
the deadpan compliment that the lost driver clearly knows something the
satellites do not.
"""

from pathlib import Path

LINE = "New plan: I am following you now. You clearly know something I do not."

# Same bytes on every run: the output is fully deterministic.


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
