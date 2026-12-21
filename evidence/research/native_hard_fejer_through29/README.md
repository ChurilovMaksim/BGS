# Exact arithmetic controls for the true projected responses at levels 28 and 29

21 December 2026. The [maintained proof](../../../mathematics/fixed-map/native_hard_fejer_through29/level28_causal_closure.md) supplies the matrix estimates and defines the physical map and primitive observable. The programs below replay the scalar inequalities used in that proof. Fractions and integer-square-root bounds determine the inequalities; where diagnostics are printed in decimal, the displays do not decide the inequalities. They do not enumerate the physical spectrum or prove an asymptotic sign.

From the root run the following for each of the four pairs:

```sh
for control in n28_terminal n28_power n28_ward n29_complete; do
  python -OO "computations/verification/replay_native_hard_fejer_${control}.py" \
      > "/tmp/bgs-native-hard-${control}.txt"
  cmp "/tmp/bgs-native-hard-${control}.txt" \
      "evidence/research/native_hard_fejer_through29/${control}.txt"
done
```

All four normal and optimized runs also matched independently. The final per-level bounds are below `-0.07` and `-0.122` respectively after normalization by (N^2). Both results are finite and projected.
