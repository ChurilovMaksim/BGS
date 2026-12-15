# Fixed AP triple relinking: negative unmarked primitive subtotal

Internal independent checks verified (i) source and target primitive
deletion, the three cyclic tracking translations, both endpoints
of a putative common slide, and inverse-orientation disjointness;
(ii) odd-deck/prequantum phase alignment, the direct transport
triangle, the three seam ribbons, the localized difference of the
orbital corrections, and relative Gibbs transfer for the hard
window. The fixed aperture witness is \(R=10^{100}\) before
taking the dimension limit. The strict selected contribution
\(S_R<-4\) is not a gap for the full form factor.

Run `python computations/verification/replay_native_negative_ap_relinked_primitive_family.py`
and repeat with `python -OO\). Both local outputs matched byte
for byte (Python 3.12.16; mpmath 1.3.0 used only for the diagnostics).
Source SHA-256:
`0da1aafc82a8ec7d5817e09fa97f0faa056670413e698b8b510c3f81a3966523`.
Stdout SHA-256:
`e298463b6ef06674a5b5b9db80163596c0e44e967de6fea8f5b7838ea2a90e8a`.
The exact portion covers 6,561 triangle/ribbon and inverse-port
cases, 47,400 AP translation/inverse cases, 47,400 cyclic-overlap
cases, the \(363/40\) third tent moment, the \(363/1000\) symmetric
coefficient, and the strict rational margin \(144111/32000>4\).
The illustrative signed value at \(R=10^{100}\) is
\(-11.6988262034426283677\ldots\); the proof's strict inequality
does not use this numerical approximation.

The finite guard `formalization/Bgs/NativeApRelinkGuard.lean`
(SHA-256 `608d18937ad5092f3b5bb93045aa6c790ba445eaec2b99c62a6f5daf5c570d7e`)
compiled directly with Lean 4.33.1. It checks the integer
triangle/ribbon polynomial, offsets, inverse translations,
and the two cleared rational constants. No formalization of
shadowing, Gibbs transfer, holonomy identification, or a
spectral limit is claimed.

Proof-source SHA-256:
`aae9ab12f1b6b3ea63cabed4aff5d2d0e9487083b420e3428452ec3c1a65b289`.
The earlier four-switch hard-cell proof supplies a prior
local mechanism, not the three-port AP family evaluated here.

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
