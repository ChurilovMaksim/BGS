# Exact modular witnesses for the literal Floquet power orbit

The [power-orbit theorem](../../../../mathematics/fixed-map/frozen_projective_kronecker.md)
concerns each fixed certified dimension and then a time limit.
The exact witness table covers all 43 odd dimensions from 3 through 101
that are not divisible by seven. It does not assert a Heisenberg-time limit.

From repository root, an independent exact verifier runs as follows:

```sh
python3 computations/verification/kick_kronecker_20261210/audit_kick_kronecker.py \
  evidence/executions/20261210/kick-kronecker/frozen_kronecker_certificates.json \
  --transpositions evidence/executions/20261210/kick-kronecker/frozen_symmetric_certificates.json \
  --through 101
```

This constructs the full modular Weyl matrix and uses trace/Newton
characteristic coefficients and independent finite-field
factorization. It verified all 105 witness roles, independently of
the original Jacobi-continuant search, without rounded eigenvalues.
The arithmetic kernel `KickKroneckerCubic.lean` checks the cubic
example; `KickGaloisAffine.lean` checks the generic finite affine
algebra claimed in its file. Neither module formalizes the
number-field cycle lifting, the transcendence step, or a time law.

`preasymptotic-fourth.json` records a second exact finite replay,
`replay_preasymptotic_fourth.py`, for the modular periods, positive
fourth-moment excess, and the literal finite-time Duhamel budgets.
It separately tests 88 kernel counts by direct enumeration. This
is a finite obstruction to identifying time averages with early
windows, not a dimension-asymptotic statement.
