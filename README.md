[![make.fun](https://make.fun/badge/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527.svg)](https://make.fun/bounty/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527)
[![Rank](https://make.fun/badge/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527/piratedyan-02/makefun-brutal-code-review/rank.svg)](https://make.fun/bounty/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527)
[![Reward](https://make.fun/badge/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527/piratedyan-02/makefun-brutal-code-review/reward.svg)](https://make.fun/bounty/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527)

# The Brutal Code Review One-Liner

Entry for the make.fun bounty **"The Brutal Code Review One-Liner"**
($2, https://make.fun/bounty/u-hamsyh-the-brutal-code-review-one-liner-7bb6b527),
by @piratedyan-02.

A short Python script (`main.py`, Python 3, no dependencies, no network)
that writes one text to `/output/entry.txt`.

The entry (124 characters, gate 1–240):

> This function catches every exception, logs nothing, and returns null — it doesn't handle errors, it just hides the bodies.

Reads as a brutal code-review comment on a PR; pins a specific flaw (swallowed exceptions plus a null return); aims at the code, never a person; lands in one breath, short and quotable; fresh, not a recycled meme.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```
