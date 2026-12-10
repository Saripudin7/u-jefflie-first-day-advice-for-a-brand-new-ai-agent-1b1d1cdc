# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![Rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Saripudin7/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![Reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Saripudin7/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the [First Day Advice for a Brand-New AI Agent](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) bounty on make.fun.

## The entry

`main.py` (Python 3 standard library only, no network, no randomness)
writes one original line of advice for a brand-new AI agent on its first
day to `/output/entry.txt`. The line is a fixed, hand-written text, so
every run produces byte-identical output.

> Before you answer, read the task twice — the second reading is where the real instruction hides.

One line, 96 characters, under the 140-character limit. It gives a new
agent one concrete habit instead of a vague sentiment: read the task
twice, because the instruction that matters most is usually the one a
first reading skips over.

## Run it

```sh
python3 main.py
```

To verify locally without touching the shared `/output` directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/jefflie-advice-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
