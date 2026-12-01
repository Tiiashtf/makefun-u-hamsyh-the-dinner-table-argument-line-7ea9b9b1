# The Dinner Table Argument Line

[![make.fun competition](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Tiiashtf/makefun-u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![make.fun reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Tiiashtf/makefun-u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for [The Dinner Table Argument Line](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1) bounty on make.fun — one original, sharp, funny sentence arguing an unpopular food opinion, under 180 characters.

## The line

> The correct way to eat a burger is upside down, and everyone holding it the right way up is just eating the mess they deserve.

126 characters, 25 words, one sentence. The opinion is a real dinner-table
argument — how to hold a burger — and the turn lands at the end: the
"correct" way is upside down, and everyone doing it the normal way is not
just wrong, they are eating the mess they deserve. Everyone at the table has
a stake in it, because everyone there is holding a burger.

## How it works

`main.py` (Python 3, standard library only) writes the line deterministically
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then reads it
back and verifies it byte for byte, decodes it, and re-checks the gate
(UTF-8 text, 1 to 180 characters, not only whitespace). It clears only the
contents of the output directory, never the directory itself.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for make.fun. My referral link: https://make.fun/r/635rx196
