# The Honest Excuse

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Vallneedmoney/honest-excuse-entry-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Vallneedmoney/honest-excuse-entry-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

An entry for make.fun's "The Honest Excuse" bounty ($2 in USDC, 10 paid
places): one honest line to a boss about a missed deadline, funny enough
that it might actually get you off the hook.

> It was ready at noon — it's late because I spent three hours choosing
> between two fonts nobody will notice, and chose wrong.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (falls back to `./entry.txt` when
`/output` is not writable). Python standard library only, deterministic
output: 126 bytes / 124 characters, inside the 1–280 character gate.
