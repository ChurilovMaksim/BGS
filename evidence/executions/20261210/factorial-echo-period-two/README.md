# Period-two fluctuation rank and factorial echo replays

[Period-two rank](../../../../mathematics/fixed-map/physical_edge_period_two_rank.md)
uses exact quadratic-field arithmetic and a kernel-checked rational inverse.
[Factorial echo transfer](../../../../mathematics/fixed-map/factorial_pair_echo_transfer.md)
uses exact rational finite transport controls and a separate floating trigonometric
diagnostic. Neither finite replay proves the asymptotic statements.

```sh
python -O computations/verification/replay_edge_period_two_rank.py
python -O computations/verification/replay_factorial_echo_transfer.py
cd formalization
lake env lean Bgs/EdgeFunctionalCalculusArithmetic.lean
lake env lean Bgs/FactorialEchoTransferGuard.lean
```
