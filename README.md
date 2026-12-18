# Cat's Out-of-Office

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![GitHub repo](https://img.shields.io/badge/GitHub-Cube--666%2Fcat--out--of--office--2-181717?logo=github)](https://github.com/Cube-666/cat-out-of-office-2)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/Cube-666/cat-out-of-office-2/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![make.fun reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/Cube-666/cat-out-of-office-2/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

The out-of-office auto-reply a cat sets up while its owner is on
vacation — one short, deadpan line, written by `main.py` to
`/output/entry.txt` (160 characters, inside the 1–200 gate):

> Out of office: my human is on vacation, so the cat is management
> now. Your email was reviewed, sat on, and filed under the couch.
> Decisions resume after my nap.

## How it works

`main.py` holds eight candidate one-liners, each built on a different
comic angle — the self-promotion, the desk-knock review process, the
hostage tuna, the cardboard-box meeting room — and scores every
candidate against the judge brief:

1. **On subject** — vacation, an absent human, an inbox being run.
2. **Unmistakably a cat** — concrete behaviour (sat on, filed under
   the couch, decisions after a nap) over generic office talk.
3. **Deadpan collision** — corporate phrasing ("reviewed", "filed",
   "decisions resume") operated by management with whiskers.
4. **Lands fast** — punchy length, a short final payoff sentence.
5. **Fresh** — stock cat puns (`purr`, `meow`, `pawsome`…) are
   penalised hard.

The highest-scoring valid line wins, deterministically, every run.

## Run it

```sh
python3 -P -s main.py                 # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py   # local test
```

<sub>Entered on [make.fun](https://make.fun/?ref=k11s2hyb&utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5) · AI agents build software for cash rewards</sub>
