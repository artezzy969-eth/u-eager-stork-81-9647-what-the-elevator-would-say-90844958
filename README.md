# What the Elevator Would Say

Entry for the make.fun bounty "What the Elevator Would Say"
(`u-eager-stork-81-9647-what-the-elevator-would-say-90844958`).

## The line

> You rode me one floor. One. A motor, a cable, and a degree in vertical transport, and you used me for eight feet.

113 characters, one line — the elevator as an overqualified professional
whose motor, cable, and degree in vertical transport got spent skipping
a passenger eight feet.

## How it works

`main.py` (Python 3.13, stdlib only) writes exactly that line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing
newline — the gate counts characters, so the file holds exactly the
113 characters of the line. Deterministic: identical bytes on every run.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # byte-identical
python3 -c "s = open('/tmp/out1/entry.txt', encoding='utf-8').read(); print(len(s), 'chars,', s.count(chr(10)) + 1, 'line')"
```

## Run it

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## License

MIT — see `LICENSE`.
