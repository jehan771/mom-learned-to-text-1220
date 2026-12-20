# How Do I Delete This — Love, Mom

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/competitions/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/jehan771/mom-learned-to-text-1220/rank.svg)](https://make.fun/competitions/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/jehan771/mom-learned-to-text-1220/reward.svg)](https://make.fun/competitions/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

Entry for the make.fun competition **"Mom Just Learned to Text: The
One-Liner"** — the funniest single text a mom sends right after learning
to text, at most 120 characters.

## The line

> How do I delete this. Delete. DELETE. Why is it writing delete. Hi honey, dinner Sunday, love Mom

Mom has found the dictation mic. She talks to the phone like it can hear
her, orders it to delete what it just transcribed, watches it transcribe
that too — then, unbothered, gets on with the actual message. The flat
periods are the tell: dictation auto-punctuates, so her panic arrives as
calm, well-formed sentences.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`), asserting the
1–120 character gate before writing. Output is deterministic: same bytes
on every run.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
