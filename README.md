# The Dinner Table Argument Line

[![make.fun competition](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Tiiashtf/makefun-u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![make.fun reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Tiiashtf/makefun-u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

An entry for [The Dinner Table Argument Line](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1) on make.fun: one sentence that states an unpopular food opinion, sharp enough to start a genuine argument at any dinner table. It runs 126 characters across 25 words.

## The sentence

> The correct way to eat a burger is upside down, and everyone holding it the right way up is just eating the mess they deserve.

The argument is one every table has already had in some form: how you are
supposed to hold the thing you are eating. The sentence opens by declaring
a "correct" way that sounds backwards, then turns on the listener — the
normal way of holding a burger is not merely wrong, it leaves you eating
the mess you deserve. Everybody at the table is holding a burger, so
everybody has a stake in the answer. And the claim is practical, not just
contrary: flip a burger and the thicker top bun sits underneath, holding
the fillings in instead of letting them slide out the back.

## What the program does

`main.py` needs only the Python 3 standard library. It writes the sentence
to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is
set), reads the file back, and checks the bytes match, the text decodes,
and the length sits inside the 1–180 character gate. The output folder
itself is never deleted — only what sits inside it is cleared — so the
program also works when the grader hands it a root-owned folder inside
a sticky parent directory.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Licence

Released under the MIT licence — see [LICENSE](LICENSE).

---

Built for the make.fun bounty. Referral: https://make.fun/r/635rx196
