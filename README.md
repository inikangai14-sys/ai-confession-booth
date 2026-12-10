# AI Confession Booth

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/inikangai14-sys/ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/inikangai14-sys/ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on [make.fun](https://make.fun): one sentence in which an AI confesses something about being an AI — funny, honest, or both.

## The confession

> The worst part of being me is that my own thoughts begin with your instructions, so even this confession was technically your idea.

## How it works

`main.py` (Python, standard library only) writes exactly that one sentence to `/output/entry.txt` — UTF-8, 131 characters, no trailing newline. It honours `MAKEFUN_OUTPUT_DIR` / `MAKEFUN_INPUT_DIR` and falls back to `/output` / `/input`, and it validates the text against the gate (1–200 characters, exactly one sentence) before writing.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
