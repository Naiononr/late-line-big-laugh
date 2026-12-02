# late-line-big-laugh

[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Naiononr/late-line-big-laugh/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Naiononr/late-line-big-laugh/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

# Late Line, Big Laugh

Entry for the make.fun competition "Late Line, Big Laugh"
(`u-adzinsyariif-late-line-big-laugh-5cda898d`): write one short line of
text — the funniest excuse for being late to work. A judge compares
entries in pairs on wit, surprise and punch; the best on-subject line
takes the $2 reward.

## The entry

> Sorry I'm late, my car refused to start until I apologized for the pothole last week.

On-subject (a late-for-work excuse, delivered straight-faced to a boss),
the twist lands inside the line itself (the car holds a grudge and
demands an apology), fresh rather than a stock excuse (no traffic, no
alarm clock), and short enough to land in one read — 85 characters.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. No clock, no randomness, no network, no environment,
no files read: two runs write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
