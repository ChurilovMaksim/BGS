# Exact and numerical replays of the four-fibre cross-color expression

Run from the repository root with assertions enabled:

```sh
python computations/verification/replay_native_four_fibre_cross_color.py
python computations/verification/replay_native_four_color_derivative_numeric.py
```

The first uses integer and rational arithmetic, checking 115 exact
matrix clocks (3,680 modes), 567,696 integer phase tests, 18,229 eligible
modular cases, dominant sine coefficients, and strict rational intervals
for finite literal sign witnesses. Compare to `exact.json`. The second
uses pinned mpmath at 55 digits and directly computes the differentiated
finite matrix traces at 44 eligible odd prime or composite dimension-clock
pairs near the Heisenberg band; it is an independent numerical check,
not an interval certificate. Compare to `numeric.json` using the stated
error threshold rather than a portable last digit. Neither is an
asymptotic lower bound for the original pinned cross-color difference.
