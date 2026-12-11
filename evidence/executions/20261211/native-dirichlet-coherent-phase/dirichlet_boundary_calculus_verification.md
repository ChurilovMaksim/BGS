# Verification map: physical Dirichlet boundary calculus

The three analytical proofs use the actual odd-grid ordinary midpoint
generator of `fixed_map_path_model.md`, its exact bare covariance, and
the established open arc/centered-character alias bound. They concern
the macroscopic geometric filter or its specified relative evolution,
not the spectrum of the unmodified Floquet unitary.

* `python3 replay_boundary_lacunary_response.py` →
  `boundary_lacunary_response_receipt.json`. Expand the complete real
  midpoint generator from scratch as Gaussian rationals, independently
  iterate each of its 32 two-dimensional frequency modes through 120
  inverse powers, and project onto the physical momentum frequency.
  3,840 exact inverse pulls, 1,680 survivors, zero oblique survivors,
  two coincidences with distinct residual frequencies, and 118 unique
  Pell-pole tests. The numerical calibration afterward uses mpmath;
  the integer projection itself uses no false floating cancellations.
* `python3 certify_boundary_harmonic_constants.py` →
  `certified_boundary_constants.json`. Pure rational interval operations
  (Machin's formula with alternating arctans, integer-root enclosure of
  $\sqrt2$, and a globally controlled sinc Taylor remainder) certify
  outward 45-decimal brackets for the scalar centers at
  $a=1,7,42,245,48510$. These are brackets for $K_a$; add the
  analytical fixed-coupling remainder before quoting an actual moment.
* `python3 replay_native_boundary_finite.py` →
  `native_boundary_finite_receipt.json` (mpmath, 160 digits, about 4 s).
  Actual coordinate matrices for fixed translated midpoint kicks at
  $\tau=10^{-80}$, odd prime/composite dimensions $3,7,9,11,13$ and five
  finite entrance histories, versus an independently implemented full
  first-order finite Weyl formula, with all wrap signs and ordering.
  Compare both the *complex diagonal before squaring* and the scalar
  using the genuine centered spatial Schur kernel. Twenty large-grid
  first-order tests up to $10^{18}+3$ confirm the continuous target;
  these latter are tangent calculations, not evaluations of a huge
  physical propagator. Small-grid alias values need not equal the
  continuum center. A finite truncation of the entrance product is not
  being represented as a length-$\ell$ spectral statistic.
* `python3 replay_numeric_endpoint_echo.py` →
  `numeric_endpoint_echo_receipt.json` (mpmath, 165 digits, about 5 s).
  On the **other**, numerical-endpoint convention, compute the printed,
  complete actual $U^{-150}E_{150}(a)$ word at literal coupling for
  three small odd dimension/harmonic pairs. Its complex normalized trace
  divided by $\tau$ agrees with a separate 48-step first-variation Weyl
  computation within $10^{-26}$. Large finite *tangents* independently
  check both real and imaginary parts of the continuum formula through
  $a=245$. In particular the complex orientation of the numerical seam
  phase is checked, not inferred from its squared magnitude.
* `lean DirichletBoundaryResponseGuard.lean` (Lean 4.33.1) →
  `dirichlet_boundary_response_lean.txt`. Arbitrary-integer mod-four
  rejection of oblique projections, residual location, inverse frequency
  step and a lacunary growth guard; finite Pell checks included.
  Standard Lean foundation dependencies are printed explicitly. This
  does not formalize Egorov, the operator limits or the lacunary
  measure obstruction.

Run the scripts from the same directory: the rational and physical
replays share the local generator/first-variation helper modules. No
network access, coefficient-fitting, special statistical hypothesis,
or repository outside this packet is needed to reproduce the controls.
