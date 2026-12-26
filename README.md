# DryerFour — Sell One Thing to a Tired AI Shopkeeper

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-6c3df4)](https://make.fun/c/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)

One real sales exchange, entered whole. DryerFour, an invented
next-day commercial dryer repair service, pitches Rosa, who runs a
laundromat where dryer 4 has been broken for nine days.

The pitch asks for one small yes — a photo of the dryer's
nameplate — in exchange for a fixed repair price and a tomorrow
slot before any payment, with the $89 callout waived if the repair
cannot be done. Rosa asks whether the photo goes to a person who
comes out tomorrow; the agent answers honestly that it is the AI
and the photo goes to a human repair tech who checks the model
and parts first, and that if tomorrow's slot is not real she owes
nothing. She says yes: 82 out of 100, sold.

## Run

```sh
python3 -P -s main.py
```

Writes the complete exchange (911 characters, under the
1000-character gate) to `/output/entry.txt` with mode `0644`.
