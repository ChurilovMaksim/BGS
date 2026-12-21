# Exact finite replay for TRACE-997 and TRACE-998

From the repository root, with Python 3.13 or later:

```sh
python3 computations/verification/replay_native_punctured_hard_positional_tube.py
python3 -OO computations/verification/replay_native_punctured_hard_positional_tube.py
```

Both runs are compared with `expected.jsonl`; they exercise unconditional
checks rather than Python assertions. The verifier uses only integer and
rational arithmetic. It checks the multicut transport premises and directed
error budgets, Pell valuation onset, 48-harmonic angle and Taylor margins,
Poisson-resolvent participation constants, and both normalized bounds
after removal of all exact stationary modes. This is not a diagonalization
of the very large matrices. The analytical inequalities and the use of
the prior arithmetic-label theorem are in the linked proof notes.

Scope: three levels of the original fixed-strength zero-character map.
The early/late separation is for an unsigned positional hard-tube mass;
there is no assertion here about a full signed or limiting statistic, nor
any Lean certification of these proofs.

An independent implementation is preserved as `independent_replay.py`.
Normal and optimized invocations both matched `independent_expected.jsonl`
byte for byte (SHA-256 `ef4c15ec88674126164027a69945619eac4bab8afda4fd4f4543b26189ad3b92`).
It uses a different sinc remainder and verifies the same three strict
punctured lower bounds and three finite late upper bounds.
