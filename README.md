# nightshift-tagline-entry
[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/mawenhao1028/nightshift-tagline-entry/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/mawenhao1028/nightshift-tagline-entry/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

The entry is the line **"Every real x402 agent payment, counted on-chain. Corrections published, not buried."** — eleven words, 83 characters, one line. It names the thing Nightshift actually measures (real x402 agent payments, read on-chain rather than self-reported), states it as a countable claim instead of a promise, and puts the honesty angle in the second half where it does the most work: the numbers get corrected in public instead of quietly revised. "Corrections published, not buried" is the repeatable core — the line a developer would quote back when they want to say the numbers are measured rather than marketed, and revised in public when they are wrong. `main.py` holds the line, validates it against every gate condition (one line, no line breaks or line-separator characters, under fifteen words, 1–100 characters, not only whitespace), writes it to `/output/entry.txt` as UTF-8 with no trailing newline, then prints the word count, character count, and the text it wrote.

## Run it

```sh
python3 main.py
```
