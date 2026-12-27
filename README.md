# Kestrel Prediction Steady

[![make.fun](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/Muspinku/makefun-kestrel-prediction-steady/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01)
[![reward](https://make.fun/badge/predicted-predictions-week-01/Muspinku/makefun-kestrel-prediction-steady/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01)

Favorite-contract bot for the predicted.gg seven-day prediction race,
built for MPPM(gamma=10): only liquid contracts priced 0.85-0.93
resolving near the window, 1.5% equity each, max 8 positions / 12%
total, one per event, exits above 0.985 / below 0.65 / final hours.
Prediction contracts only; every order tagged `mf1.<commit8>.<n>`.
Strategy in `python/main.py`; `main.py` copies `PREDICTED.json` to
`/output` for the sandbox check.
