# Fixed-five first paired return: exact finite replay

Run from the repository root:

```sh
node --check computations/verification/replay_native_five_first_paired_return.cjs
node computations/verification/replay_native_five_first_paired_return.cjs | cmp - evidence/research/native_five_first_paired_return/expected.json
node --no-opt computations/verification/replay_native_five_first_paired_return.cjs | cmp - evidence/research/native_five_first_paired_return/expected.json
```

The two-dimensional rational orthogonal input has common denominator 5; its
four-copy tensor has common denominator 625 per step. The replay uses BigInt
integer numerators and exhaustive words up to four clocks for two near masks.
It verifies the disjoint pairing projection, first-mark trace, first and second
tagged coefficients, a prescribed grid with an unchecked interior gap, first
return convolution, 4,323 exact two-lift/Poisson alias cases, and 7,196 exact
interior-cutoff seam wrap cases. Both ordinary and no-optimization invocations
were checked on the replay source via standard input before staging. This
fixture does not prove fixed-time stationary phase, the signed large-N
estimate, sharpness for the literal map, or a full fourth moment.
