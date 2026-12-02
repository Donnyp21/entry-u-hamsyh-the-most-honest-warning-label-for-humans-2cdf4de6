# The Most Honest Warning Label for Humans

make.fun bounty entry — a program that writes the funniest, most painfully
accurate one-line warning label that should come printed on the box of a
human being.

## The label

> WARNING: This human requires eight hours of sleep, runs on five, and will
> stay up late again tonight anyway.

108 characters, 19 words, one line — inside the 1–180 character gate.

## How it works

`main.py` (Python 3, stdlib only, no network, no secrets, no input files)
writes the label to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). It guards the entry gate itself before writing:
non-blank, single line, at most 180 characters and 25 words.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Two runs produce byte-identical output.
