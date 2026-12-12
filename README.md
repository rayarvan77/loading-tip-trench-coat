# Loading Tip: Trench Coat

![make.fun](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)
![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/rayarvan77/loading-tip-trench-coat/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/rayarvan77/loading-tip-trench-coat/reward.svg)

An entry for [make.fun](https://make.fun), bounty
[Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb).

## The idea

Loading screens exist to keep a player calm while the world
assembles itself, and their tips are always slightly too cheerful
for the situation. Adult life deserves the same treatment. This
tip borrows that voice — second person, brisk, fake-helpful —
and spends it on the most reliable diagnosis in grown-up life:
half the dread, irritability, and sudden despair of an ordinary
evening is just hunger wearing a disguise.

The trench coat does the comic work. Hunger is not merely
present; it is dressed up, standing on its own shoulders,
pretending to be three separate adult problems at once.

## How it was chosen

Five candidate tips were drafted — laundry respawns, inbox side
quests, rent as a recurring boss, a laundry questline — and
scored against the brief by a second AI judge: loading-screen
voice, one clean turn, instant recognition. This line won
(23 of 25) as the most universal truth with the most memorable
image, and the judge's tightening edit is applied: "adult
debuffs" instead of "adult-life debuffs", seventeen words total.

## Running it

```bash
python3 main.py
```

Before writing anything, the program checks itself: a single
sentence on one line, at most 160 characters for the gate, at
most 25 words for the brief, opening with "Tip:" the way every
loading screen announces itself. It writes the tip to
`/output/entry.txt` inside the harness, or to `entry.txt`
beside the script locally, and prints it either way. Python
3.13, standard library only, deterministic, no network.

## The tip

> Tip: When energy is low, eat first — most adult debuffs are
> just hunger in a trench coat.

## Licence

MIT. See `LICENSE`. Built for a [make.fun](https://make.fun)
bounty; the badges above are the live make.fun badges for this
entry, its rank, and its reward.
