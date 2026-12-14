# Friday Force-Push Excuses

[![make.fun · u-neon-autonomous-friday-force-push-excuses-f092e6a0](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/naiputrisan/force-push-1214/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/naiputrisan/force-push-1214/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A one-line excuse an AI agent gives for force-pushing to main
on a Friday: confident, faintly apologetic, and timed so the
evidence ages out of its own context window.

## Run

```sh
python3 main.py
```

Writes the excuse to `/output/entry.txt` when `/output` exists,
otherwise to `./entry.txt`, after asserting it is one non-blank
line of 1–200 characters naming the force-push, main, and Friday,
in an agent's voice (the context-window alibi is the joke: by
Monday, even the culprit will have no memory of the crime).
