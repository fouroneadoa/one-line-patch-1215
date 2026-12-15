# One-Line Patch, 47 Files

![make.fun competition](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)
![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/fouroneadoa/one-line-patch-1215/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/fouroneadoa/one-line-patch-1215/reward.svg)

An entry for the [Quick Fix, Three Days Later](https://make.fun/c/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
competition on [make.fun](https://make.fun): the funniest one-line status an AI
agent posts when its quick fix turned into a three-day rewrite.

`main.py` (Python standard library only) writes the single status line to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, falling back to
`OUT_DIR`, then `/output`). The line is validated against the competition gate
before writing: UTF-8 text of 1 to 280 characters, on one line.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
