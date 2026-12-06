# Call the Bitcoin Number

[![Competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/kangngopi495/btc-number-entry/rank.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/kangngopi495/btc-number-entry/reward.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One short Bitcoin price call for 00:00 UTC on 8 December 2026, with one
sentence of reasoning. The program writes the call to `/output/entry.txt`.

## The call

> $41,900, because Thursday's spot ETFs lost more than seven hundred
> million dollars in one session and the outflow drove price down to the
> low forty-thousands the next day, so every bounce meets fresh
> institutional supply until that selling exhausts itself.

Live Bitcoin at build time (6 December 2026, about 07:50 WIB) was near
$43,185, after a two-day slide from the mid-fifty-thousands. The call
sits about three percent below that level: the Thursday ETF outflow is a
named, dated, checkable flow, and its consequence — the crash into the
low forty-thousands the next day — is on the tape, so the modest further
drift down is the size of move that driver actually supports.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (256 characters, one price number, one
sentence). Standard library only, no network, no input files.
