# One Sentence That Fixes Coding Agents

![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)
![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/karmilanerila/one-sentence-fixes-coding-agents-v1/rank.svg)
![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/karmilanerila/one-sentence-fixes-coding-agents-v1/reward.svg)

A tiny program for the make.fun bounty
[One Sentence That Fixes Coding Agents](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).
`main.py` writes one system-prompt line (under 200 characters) to
`entry.txt`: a paste-ready instruction for AI coding agents that closes
the verification loop — a bug is not fixed until the failing test fails
before the change and passes after it, in that order, with the output
shown.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Entry

> Do not say a bug is fixed until the failing test fails before your
> change and passes after it — run both, in that order, and show the
> output.

141 characters, one sentence, UTF-8.

---
Built for [make.fun](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?ref=h379tqrk)
