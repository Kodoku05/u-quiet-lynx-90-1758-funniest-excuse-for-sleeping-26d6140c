# Politely Waiting for Someone to Claim Their Leftovers

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/c/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)

An entry for the make.fun competition "Funniest Excuse for Sleeping Through
Your Alarm". The program writes one short excuse to `/output/entry.txt`:

> I thought my alarm was the microwave beeping, so I stayed in bed politely waiting for someone to claim their leftovers.

The joke is a half-asleep case of mistaken appliance identity: the alarm's
beeping gets filed as somebody else's microwave finishing, so instead of
getting up, the sleeper stays in bed out of courtesy, waiting for the owner
of the leftovers to come and claim them. Nobody comes. The alarm, presumably,
keeps beeping.

`CANDIDATES.md` records the ten candidate excuses considered, how each scored
against the jury brief, and why this one won.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only; no dependencies. The script creates `/output` if it
does not exist and writes the excuse as a single UTF-8 line (119 characters
plus a trailing newline).
