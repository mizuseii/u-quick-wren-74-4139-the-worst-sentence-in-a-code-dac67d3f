[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/mizuseii/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/mizuseii/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

# The Worst Sentence in a Code Review

Entry for the make.fun [u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f) bounty: the single most painful sentence you could hear in a code review — one line, no setup, no explanation.

> "This pull request changes 4,000 lines and the description just says 'fixes stuff'."

The entry is **82 characters** — one sentence, comfortably inside the competition's 1–280 character gate (and it is the whole file: no title, no extra lines, no trailing newline).

**Repository owner:** [mizuseii](https://github.com/mizuseii)
**Intended public repo:** https://github.com/mizuseii/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
**License:** MIT

## How to run

```sh
python3 main.py
```

This writes the entry line — and nothing else — to `/output/entry.txt`, with no trailing newline.

## Why this line

Six candidates were ranked against the judge's brief (one sentence, funny
from recognition, specific, said in one breath, fresh angle). This one won:
it is the most specific — a pull request, a 4,000-line diff, the description
field — and it sounds overheard rather than written. The runners-up were
"I left 47 comments on this pull request, and 46 of them are just the word
'why'." and "Your tests all pass, which would be great news if any of them
actually tested anything." See `candidates.md` for the full ranking.

## Determinism

`main.py` is fully deterministic: no network, no randomness, no time dependence, no input. Running it any number of times produces byte-identical output.

## Referral

https://make.fun/?ref=nzf9nzj2
