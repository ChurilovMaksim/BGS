# Fixed-five first paired return: exact finite replay

Run from the repository root:

```sh
node --check computations/verification/replay_native_critical_sparse_full_switch.cjs
node computations/verification/replay_native_critical_sparse_full_switch.cjs | cmp - evidence/research/native_critical_sparse_full_switch/expected.json
node --no-opt computations/verification/replay_native_critical_sparse_full_switch.cjs | cmp - evidence/research/native_critical_sparse_full_switch/expected.json
```

The rational fourfold fixture uses integer arithmetic after a common
denominator lift. It verifies rooted return counts and marked differences
with a nonzero single-near switch, orthogonality of noncommuting polynomial
inner powers, and exact rectangular lag-mask coverage and degree bounds.
The emitted receipt is identical under the ordinary and no-optimization
invocations. This fixture does not establish the analytic trace-norm
estimate, a broad-clock estimate, or a full fourth moment.
