# Fixed-depth Weyl color return: evidence scope

Primary source: [proof and conventions](../../../mathematics/fixed-map/native_fixed_torsion_weyl_echo.md).

Independent research review checked the literal coupling, exact torsion
translation conventions, lifted centralizer argument, the two nonzero
Fourier coefficients with their Taylor error guard, the fixed-time
normalized trace estimate and the uniform shifted Gram step. The
verification program is an exact arithmetic regression, not a
simulation at Heisenberg times. It checks matrix orders at depths 1
through 10, the bare layer-count identity, the two Fourier support
witnesses, the five-step Taylor error budget and the rational
comparison constant. It does not formalize the analytic proof.

Both `python computations/verification/native_torsion_echo_constants.py`
and `python -OO computations/verification/native_torsion_echo_constants.py`
reported PASS, with exact discrepancy `-602217/420250`.
Verifier SHA-256: `b68909c6aca0c3c4ad2eb9072c0875cd83f6298533a46b98335f842933a8287c`.

No effective convergence rate or unmarked or cubic limit is verified.
