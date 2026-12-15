# Additive pinned Cayley transfer of the full pair band

TRACE-753. The [maintained analysis](../../../mathematics/fixed-map/physical_native_pinned_cayley_pair_probe.md)
proves microscopic weighted shell transversality for the unchanged
fixed-strength map through all odd dimensions. The second-order
Cayley correction reconstructs the complete unmarked canonical band
with additive error of order (log N)^(−1+ε) for fixed s > 0 and
0 < ε < 1. There is no angular
averaging, exclusion of the physical diagonal, or assumption the
band statistic stays bounded.

The two-particle probe does not evaluate the signed statistic of its
singular values. In particular there is no CUE or Sine₂ conclusion,
and no result about the value of the remaining primitive complement.

The arithmetic and matrix replay checks the bare order and elementary
factors, the tangent pole placement, and both the smooth-count and
canonical-band normalizations. Finite tests use the exact modular
Weyl action and 115-decimal matrix arithmetic at the pinned coupling,
with a separately labelled nonphysical 0.009 stress for signs.
These checks do not prove asymptotic transversality or universality.

Lean 4.33.1 proves seven noncommutative correction, factorization,
and inverse recovery identities in a general unital ring.
Source SHA-256 `79e4c1ef773a38ba9e5ed41c05f18a7cbba90b6da120fe5de5481f3b9c7ab85c`.
The analytic norm and limit estimates are not formalized.

Normal and optimized (`-OO`) Python replay matched byte for byte
(SHA-256 `0ad72324f663bb12f69f32b13c2404207319d53d77ac947181847f7ef6c2b941`).
It covers 94,212 clock residues, 2,109 relative-order divisor checks,
190 direct kernel counts, two discrete-variation bounds and six
matrix cases. The maximum finite matrix identity residual was
2.33e−113. Independent modular replay on 250 dimensions additionally
enumerated 570 kernels directly. Neither check supplies a limit.

Local Tectonic manuscript build passed: 432 pages, PDF SHA-256
`392d61f36be1bd4ee20376dbeecd41e278d2951986cc3d423f64dbd156fe749c`.
Generated views, scientific registry (816 claims), metadata audits
and 803 mutation tests, frozen packets, repository structure,
maintained text, and strict manuscript references passed.

The weighted bare multiplicity argument improves both the signed band
transfer and the positive two-particle matrix count to additive
error of order 1/log N at fixed s. The bare-subtracted ordinary Hermitian
eigenvalue count needs no matrix correction for the Laplace statistic
and has additive error of order (log log N)/(log N); this statement
is not the signed canonical-band test. The additional replay checked
30 midpoint foldings at both grid parities, four matrix cases, and
the first-order mixed trace normalization. Normal and `-OO` outputs
matched, SHA-256 `7b3a4d984333874a63f1f5f1d3bb7f7342be49e2c69c4c4b55bdf3690644bc11`.
