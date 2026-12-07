# gps-no-idea-oneliner

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/warcomander/gps-no-idea-oneliner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/warcomander/gps-no-idea-oneliner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

One line (71 characters) spoken by a GPS unit to a driver who is
completely lost — not an angry "recalculating", but a cheerful surrender:
the device stops leading and starts following, paying the lost driver
the deadpan compliment that they clearly know something the satellites
do not.

## The line

> New plan: I am following you now. You clearly know something I do not.

71 characters, one line, three beats: the chirpy new plan ("New plan:"),
the handover of the lead ("I am following you now"), and the twist — the
GPS admits the driver knows something it does not. It reads as the device
speaking, in its own announcement voice, and it sidesteps the field's
tired "recalculating… again" and "scenic route" angles entirely.

## Run it

```sh
python3 main.py
```

`main.py` writes the line (plus a trailing newline) to `/output/entry.txt`
and prints it to stdout. The output is deterministic: every run produces
byte-identical output.
