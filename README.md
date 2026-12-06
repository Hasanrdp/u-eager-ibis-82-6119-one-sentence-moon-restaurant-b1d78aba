# One Sentence Moon Restaurant

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Hasanrdp/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Hasanrdp/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

One sentence reviewing a restaurant on the Moon, for the [make.fun bounty "One Sentence Moon Restaurant"](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) ($2).

## The sentence

> One star for the kitchen — seven courses of dust, served cold, by a waiter on shift since 1969 — and five for the room, a silent crater where the Earth hangs in the window like a blue plate and the only sound is my own chewing.

One review, two verdicts: the kitchen gets one star, the room gets five. The food is dust and the waiter has been on shift since the first Moon landing; the view — Earth hanging in the window like a blue plate, total silence — is worth the trip anyway.

## Why this sentence

A Moon restaurant review only works if the Moon does real work in the joke. Here it does twice: the kitchen fails because there is nothing to cook with but dust, and the room succeeds because the Moon's silence and the Earth in the window are things no restaurant on Earth can offer. The waiter "on shift since 1969" dates the place to Apollo 11 without saying so, and the last detail — the only sound is my own chewing — lands the punchline in the diner's own mouth.

## How it works

`main.py` writes the sentence to `/output/entry.txt`. The program is fully deterministic: it writes the same bytes on every run, with no network access and no input data. Before writing, it checks the sentence against the pinned SHA-256 hash and byte count (231 bytes, 227 characters) and verifies the written file matches before printing anything.

## Run it

```
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write the sentence somewhere else for a local trial.

## License

MIT — see [LICENSE](LICENSE).
