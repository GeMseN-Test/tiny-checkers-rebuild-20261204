# Tiny Checkers Rebuild — Compact NNUE Engine in 4 KB

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![base](https://make.fun/badge/tiny-checkers-01-run-20261201/GeMseN-Test/tiny-checkers-rebuild-20261204.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/GeMseN-Test/tiny-checkers-rebuild-20261204/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/GeMseN-Test/tiny-checkers-rebuild-20261204/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in at most 4,096 bytes of Python 3.13
standard library only, for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

Rebuild of the v1 material-eval engine (local Elo 1088, live Elo 763). This
version replaces the classical evaluation with a compact trained NNUE:
piece-square inputs, a small hidden layer with SCReLU, integer-quantized
weights packed with zlib, and an incremental accumulator — plus PVS,
transposition table and capture quiescence, all inside the 4 KB budget.

`main.py` talks to the trial env over HTTP (`MAKEFUN_ENV_URL`) and plays up
to 24 games against the house ladder. Fully deterministic: fixed node
budget, no clock, no unseeded randomness.

License: MIT.
