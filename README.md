# Left on Read — One-Sentence Excuse

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/WuYuanJie-211/left-read-20261222/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/WuYuanJie-211/left-read-20261222/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

A one-sentence excuse for leaving someone on read, written by a small
Python 3 program using only the standard library.

## How to run

```sh
python3 main.py
```

This creates `/output` if needed and writes the sentence (plus one
trailing newline) to `/output/entry.txt` with mode `0644`, then exits
with status 0. The program validates that the sentence stays within
the 1–240 character gate before writing, and never writes into the
repository.
