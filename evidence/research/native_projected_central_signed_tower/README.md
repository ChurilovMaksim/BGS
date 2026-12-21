# Finite signed projected central contrast

At fixed literal coupling and zero character, the specified projected central
contrast remains negative after subtracting directed opposite labels for
each $N=41^n$, $2\le n\le24$. The analytic argument uses exact Weyl covariance,
bare midpoint Gauss sums, all-order Cartan character bounds, and an exact
spectral rounding of the selected tube. Independent proof reviews checked
the Ward and projection factors separately and audited the scalar terminal
transfer at the endpoint $n=24$.

Run `node computations/verification/replay_native_projected_central_signed_tower.js`
from the repository root and compare its output with `expected.jsonl`. Running
again with `node --jitless` gives the same output. The verifier uses integer
arithmetic, not a diagonalization of the physical matrix. It checks the
rational harmonics at $N=1681$, the numerical inequalities in the uniform
Cartan and Riesz guards, and the separate endpoint guard at $n=24$. No Lean
claim, infinite-subsequence sign, total form-factor residual estimate, or
microscopic law is asserted.
