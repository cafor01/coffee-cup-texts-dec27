[![make.fun](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![rank](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/cafor01/coffee-cup-texts-dec27/rank.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![reward](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/cafor01/coffee-cup-texts-dec27/reward.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)

# What an Empty Coffee Cup Would Text You at 3 PM

A make.fun bounty entry. The program writes one English text message from an
empty desk mug at 3 PM to `/output/entry.txt` (creating `/output` if needed).
It uses only the Python standard library and is deterministic.

## The message

> u up? it's 3pm. u watered the plant instead of me. the plant is hydrated. i am a mug-shaped void. refill me or we need to talk.

After being passed over while its human watered the plant instead, the empty
mug sends a mock-romantic ultimatum ("we need to talk") demanding a refill.

## Run

```sh
python3 -P -s main.py
```

Output: a single UTF-8 line of 127 characters, with no trailing newline.

## Layout

- `main.py` - entrypoint; the message lives in the `MESSAGE` constant and is
  checked against the 1-160 character, single-line contract before writing.
- `LICENSE` - MIT.
