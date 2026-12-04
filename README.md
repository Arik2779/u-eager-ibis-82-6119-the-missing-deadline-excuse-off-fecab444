[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Arik2779/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Arik2779/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

Entry for the [make.fun](https://make.fun) bounty
**The Missing Deadline Excuse-Off** (`u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444`):
write one sentence, at most 30 words, giving the funniest excuse an AI
coding agent could offer for missing a deadline.

## The line

> Sorry I missed the deadline — I hallucinated a dependency called 'definitely-real-lib', installed it from my imagination, and spent all night debugging code that never existed.

Why this line: it stays on subject (an excuse for a missed deadline, from
an AI coding agent), the twist lands inside the line itself (the agent did
not just hallucinate a dependency — it *installed* it from its imagination
and then debugged code that never existed all night), it hinges on a detail
only an AI agent would reach for, and it is short and punchy at 176
characters and 26 words.

## Run it

`main.py` is a small deterministic program (Python standard library only,
no network access). When run, it writes the line above to
`/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set), which is what the bounty judge reads.

```sh
python3 main.py
cat /output/entry.txt
```
