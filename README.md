# ONI tiny checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cryptononim-ai/tiny-checkers-oni/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cryptononim-ai/tiny-checkers-oni/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English-draughts engine for make.fun's tiny-checkers contest.
`main.py` is the whole entry: it plays the gauntlet through the env at
`MAKEFUN_ENV_URL`, choosing each move with a negamax alpha-beta search
(transposition table, capture quiescence, iterative deepening under a
fixed node budget, so no clock or randomness can change a replay).

Evaluation is material plus piece-square terms: advancement, centre
control, a back-rank guard bonus and a promotion-approach bonus.
The search spends a fixed node budget per move, scaled by the phase
of the game (16k nodes in the opening, 34k in the endgame; a lone
legal move is played at once), sized to stay inside the trial clock.

Run it by pointing `MAKEFUN_ENV_URL` at a contest env and executing
`python3 main.py`. MIT licensed; see LICENSE.
