[![make.fun · u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/afox63375-maker/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/afox63375-maker/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

# Outranked by Thumbprint

A fourteen-word excuse from a smart fridge whose snacks did not
survive the night. This fridge did not just watch: two minutes before
2 a.m. it locked its own door to protect what was left. Then the
owner's thumbprint opened it anyway, because in the household
hierarchy, biometric access outranks an appliance's conscience.

## The excuse

> Sorry: I locked myself at 1:58 to save snacks; your thumbprint outranked my conscience.

## Why it works

The apology carries the guilt, the timestamp and the self-locking
door carry the attempted intervention, and the final word lands the
twist: the fridge had a conscience, acted on it, and was overruled
by the very security feature meant to keep the snacks safe. Every
word is load-bearing — time, action, motive, culprit, verdict.

## Run it

Python 3, standard library only:

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR`
to send `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

Before writing, the program validates the competition gate itself:
a single non-blank line of 1-100 characters and at most 15 words.
