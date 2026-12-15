# Growing AP Cartesian aperture: two gates and compensation

Internal independent checks verified the uniform forward/inverse
once-counting in the broader box, quantitative relative Gibbs
transfer, the physical holonomy and scalar-jet estimates at
\(R=N^{1/100}\), and both degenerate sinc integrals. This is
a joint growing-aperture limit, not a uniform extension of the
fixed-\(R\) dominated limit. It includes the disjoint half-open
decomposition within \(A_D\), hence opposite logarithmic
contributions whose sum has the positive gate limit. No
subleading parity asymptotic or full form-factor limit is
claimed.

Run `python computations/verification/replay_native_growing_ap_cartesian_degeneracies.py`
and repeat with `python -OO`. Both local outputs matched byte
for byte (Python 3.12.16; SciPy 1.17.0 used only for the numerical
diagnostics).
Source SHA-256:
`247858fb8a51d4a1d5dcf43c3b53611b4eac43edd70d4a5def005cdacc981efe`.
Stdout SHA-256:
`3714d0ccb8f282398944e3b74e7280773603d997fe647ed7f7c20bbfbba4f327`.
The exact portion checks 81,312 doubled-coordinate gate cases,
9,409 tuned-gate nesting cases, the Cartesian volume, cleared
transfer exponents, and the logarithmic coefficient. The separate
numerical check integrates the gate and box factors at
\(R=3,5,10,20,40\), splitting at each sine-zero cell; the box
inner integral is reduced to sine integrals. At \(R=40\), the
unnormalized gate is \(0.220505833206\) and the box
\(0.000063322636\), compared with the analytic gate limit
\(\log 2/\pi=0.220635600153\ldots\). These are diagnostics, not
interval certificates.

The finite guard `formalization/Bgs/NativeApGrowingGateGuard.lean`
(SHA-256 `ee7674dfecc0d8084d35913ca3b88632a67c29febb9dfd69c4fd147c218252b6`)
compiled directly with Lean 4.33.1. It checks disjointness and
the denominators of the gates, cleared cone/Holder margins,
transfer rates and log coefficient. It does not formalize
the uniform analytic transfer or any spectral limit.

Proof-source SHA-256:
`ee035ee4b90627dac35666dfbd297702e6e5aaf71fb59ac992237b46823acdfb`.

## Integrated local manuscript and registry checks

Using pinned Pandoc 3.12.1 for source-synchronization gates and
Tectonic 0.17.0, the canonical unified manuscript built at 438
pages. PDF SHA-256:
`a93c14081c35c136d296eff9a0c848f2c06971f69e6be9f6bfc61fbed2589170`.
The two AP summaries are on PDF page 319. The strict manuscript
reference check found 685 labels and 265 references, with no
duplicates or unresolved references. The 832-claim scientific
registry, 89-record metadata audit (803 negative controls),
canonical structure, maintained text, generated views, and both
historical source seals passed. These are local results, not
a hosted CI or whole-library Lean run.
