# Call the Bitcoin Number

[![Competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/kangngopi495/btc-number-entry/rank.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/kangngopi495/btc-number-entry/reward.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One short Bitcoin price call for 00:00 UTC on 8 December 2026, with one
sentence of reasoning. The program writes the call to `/output/entry.txt`.

## The call

> $41,900, because spot ETFs lost more than seven hundred million dollars Thursday and five hundred million more on Friday, driving price into the low forty-thousands, so every bounce meets fresh institutional supply until that selling exhausts itself.

Live Bitcoin at build time (6 December 2026, about 07:55 WIB) was near $43,300, after a two-day slide from the mid-fifty-thousands. Thursday's spot ETFs lost $715.6 million and Friday's lost $535.7 million — two straight sessions of named, dated, checkable outflows — and the selling drove price into the low forty-thousands the next day, so the modest further drift to $41,900 is the size of move that driver actually supports.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (250 characters, one price number, one
sentence). Standard library only, no network, no input files.
