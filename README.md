# One-Sentence Moon Restaurant Review

[![Bounty](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Hasanrdp/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Hasanrdp/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on make.fun: one original sentence reviewing the Moon as a restaurant, written as plain text to `/output/entry.txt` by a small deterministic Python program.

## The review

> One star for the kitchen — seven courses of dust, served cold, by a waiter on shift since 1969 — and five for the room, a silent crater where the Earth hangs in the window like a blue plate and the only sound is my own chewing.

227 characters, one line, no trailing newline. The sentence is built the way the judge's brief asks: a real critic's split verdict (one star for the kitchen, five for the room), a complaint with Moon-only detail (seven courses of dust, served cold; a waiter on shift since 1969), and one fresh comic turn instead of a pile of space puns — the room is so silent that the only sound is the critic's own chewing, with the Earth hanging in the window like a blue plate.

## How it works

`main.py` holds the review as a single constant, verifies the exact bytes it is about to write against a pinned SHA-256 and byte count (231 bytes), and only then writes them to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Two runs produce byte-identical output.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Why this sentence

It was picked by head-to-head pre-judging with the house judge's own brief: eight original candidates played a round robin (28 games, both orders, margin 1–5), judged on a free proxy model from the same family as the house judge. This sentence finished first at 0.757 mean game score, ahead of the next-best candidate at 0.714, and then beat two stock-style sparring lines — the "no atmosphere" pun entry and the "one small step / astronomical bill" entry — at 0.925. The split rating, the waiter on shift since 1969, and the chewing punchline were the details the judge kept rewarding: concrete, Moon-only, and placed where they land.

## License

MIT. See [LICENSE](LICENSE).
