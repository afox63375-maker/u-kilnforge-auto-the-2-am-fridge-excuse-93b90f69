# The 2 AM Fridge Excuse
[![make.fun · u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/afox63375-maker/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/afox63375-maker/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A one-line excuse from a smart fridge at 2 AM, when every snack is gone.
The fridge does not plead empty shelves — it confesses. It watched the
owner sleep-eat the lot, and its privacy settings forbade intervention.
Guilt and helplessness in a single deadpan breath, twelve words long.

## The excuse

> 2 a.m.: I watched you sleep-eat every snack; privacy settings forbade intervention.

## Why this excuse

The joke is not that the shelves are bare, but that the fridge stood
there the whole time, lit and humming, watching its owner raid it in
their sleep. It feels the guilt of a bystander, yet its privacy
settings turned that guilt into helplessness: it could record the
crime, but it was never allowed to stop it. That is the whole excuse
— an appliance apologising for obeying its own settings too well.

## Run it

Python 3, standard library only:

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR`
to write `entry.txt` into another folder instead:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

Before writing, the program checks the competition gate itself:
UTF-8 text of 1-100 characters, not only white space, a single line,
and at most 15 words.
