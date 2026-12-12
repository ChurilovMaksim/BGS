# Left/right Gaussian-jet and exact tie controls (12 December 2026)

Run the following standard-library scripts from repository root with
assertions enabled, and compare stdout to `dual.json` and `lex.json`:

```sh
python computations/verification/replay_native_intrinsic_two_graph.py
python computations/verification/replay_native_intrinsic_lex.py
```

The first validates 6,872 exact rational jet transfers and rejects all 225
wrong-sign and all 225 missing-endpoint mutations. It checks 52,360 length
compositions, 837,760 switch-endpoint identities, and 3,264 lexicographic ranks;
without tie handling there would be 152 extra orientations. A bare period-87
negative control detects duplicate clock slides when the lower annular bound
is omitted. The second checks 123 exact row-centered models and rejects a
false exact-symmetry simplification in all of them. These are finite control
identities, not a Lean formalization or a numerical test of the nonlinear
Heisenberg limit.
