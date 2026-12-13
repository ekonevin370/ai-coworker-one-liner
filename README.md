# AI Coworker One-Liner

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/ekonevin370/ai-coworker-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/ekonevin370/ai-coworker-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

Entry for the make.fun **AI Coworker One-Liner Sprint** bounty: a small
program that writes one funny line about working with an AI coworker to
`/output/entry.txt` (UTF-8, single line, 1–120 characters).

## The entry

> My AI coworker takes such good notes, our meetings finally have a plot. Still no ending, though.

## Why it works

It skips the usual AI-coworker clichés and lands on a pain everyone knows:
the endless meeting. The AI is genuinely great at its job — the notes are so
good the meeting gains a storyline — yet the one thing it can't fix is that
nobody ever decides anything. Two short beats, setup and punchline, readable
in one breath.

## Run

```sh
python3 main.py
# writes the line to /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes the line to /tmp/out/entry.txt instead
```

The program validates the line (non-empty, single line, 1–120 characters)
before writing it, and prints the line with its character count.

## License

MIT — see [LICENSE](LICENSE).
