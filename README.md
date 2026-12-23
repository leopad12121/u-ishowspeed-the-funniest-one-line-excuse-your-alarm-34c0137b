# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![make.fun rank · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leopad12121/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![make.fun reward · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leopad12121/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

A make.fun entry: one line, at most 160 characters, the alarm clock's
excuse for not waking you, in the clock's own guilty voice. Eight
candidates were drafted and scored against the judging criteria (see
`CANDIDATES.md`); the winner counts 1,903 mornings of being begged for
nine more minutes, then confesses:

> I'm so sorry: after 1,903 mornings of you begging for nine more minutes, I finally took them first: I overslept my own alarm.

That is 125 characters, inside the 160-character limit.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to `/output/entry.txt`.
For a local test, set `MAKEFUN_OUTPUT_DIR` to redirect the output
directory, e.g. `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the exact 125-character
length before writing, so the entry can never silently drift over the
limit.

## License

MIT — see `LICENSE`.
