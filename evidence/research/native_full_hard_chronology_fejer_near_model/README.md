# Exact algebra review of hard chronological reduction

Run the maintained Python source from the repository root:

```sh
python3 computations/verification/replay_native_full_hard_chronology_fejer_near.py
python3 -OO computations/verification/replay_native_full_hard_chronology_fejer_near.py
```

Normal and optimized receipts are byte-identical. The standard-library
replay checks the exact Fejér Laurent split, cotangent and scalar
correction coefficients, the finite scalar resolvent identity (including
the removable value), passive recurrence and energy balance, and the
boundary phase orientation using complex rational examples. The proof's
operator bounds, rank and trace-ideal estimates and infinite-dimensional
parameter sequence are analytic, not established by this finite replay.
No matrix spectrum, simulation, randomness, or Lean proof is used here.
The effective signed response and canonical limit remain unproved.
