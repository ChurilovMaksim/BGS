# Exact near-alias quantum holonomy sandwiches and their fully corrected affine trace transport

This note records precise constrained identities for the actual deformed Weyl family and existing all-character affine graph transfer (TRACE1539, fdcc). They distinguish admissible products from an invalid replacement by a single large-routed Weyl character. No coherent aperture-to-sandwich identification or signed critical estimate claimed.

Let U be the actual unitary, H(z) its exact routed deformed Weyl family with H(Lz)=UH(z)U*, every integer z, as proved in native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth. For any matrix B and integer d,
\[
 \operatorname{Tr}(U^d H(z)^* B H(L^d z))
 =\operatorname{Tr}(B U^d). \tag{1}
\]
Indeed use the routing, then cyclically cancel the two U^d factors and H(z). This is an exact sandwich identity with no scalar or approximate product law. In particular for B=H(w) it is a candidate representation of the relative phase near the classical alias k=w+(L^d−I)z, but the statement does not identify this sandwich with H(k) or Op of any fixed-root aperture. The unsandwiched product H(z)*H(L^dz)H(w) instead gives Tr(U^d H(z)H(L^-d w)H(z)*), a genuine different mark in general.

Moreover any finite linear combination of these sandwiches, indexed (z,w) with coefficients a_{z,w}, has actual trace
\[
 \operatorname{Tr}(U^d\sum a_{z,w}H(z)^*H(w)H(L^dz))=
 \sum_w(\sum_z a_{z,w})\operatorname{Tr}(H(w)U^d).
\]
Thus exact alias folding would hold for an operator family physically realized by these sandwiches. It cannot be imposed on an independently chosen classical fixed-root mask just because k aliases on the bare finite periodic group.

The full TRACE1539 true higher-corrected affine Weyl vector satisfies unnormalized ℓ² error C/N uniformly on the fixed proportional clock corridor (fdcc identifies ordinary complex normalization). For any unitary B=Σ b_k W_k, normalized Weyl orthogonality gives Σ|b_k|²=1. Hence its marked trace comparison against the same linear combination of corrected translated-root graph traces costs C/N by Cauchy. Applying to the exact unitary sandwich in (1) transports (1) to the fully corrected affine graph linear combination with absolute error C/N, no high-frequency symbol approximation of H needed. But graph roots here vary with k (translated closure); no transfer from this coordinate vector to an unrelated fixed-root nonlinear aperture is established. Extension of the TRACE1539 corridor to logarithmic clocks also needs its own incomplete-period/vertical-tail bounds; not inferred here.

## Exact periodic-center lift covariance scalar

The actual scalar-free shifted physical cocycle has deck law U(x+w)=G(Lw) U(x) G(w)*, G(a)G(b)=e(−ω(a,b)/(2N))G(a+b) in ordinary convention. For linear periodic center x of m with z=(L^m−I)x integral set V(x)=G(−z)U^{(m)}(x). Integer change of lift w gives z'=z+(L^m−I)w and exact
\[
V(x+w)=e\left(\frac{\omega(z,L^m w+w)−\omega(w,L^m w)}{2N}\right)G(w)V(x)G(w)^*.
\]
Proof: use U^{(m)}(x+w)=G(L^m w)U^{(m)}(x)G(w)*, then combine G(−z')G(L^m w) and express G(w−z) as multiple of G(w)G(−z). The resulting scalar is (ω(z',L^m w)−ω(w,z))/(2N), equal to displayed. This agrees with the existing all-periodic-center scattering source's warning about lift scalars and makes them explicit.

For a balanced near-alias w=L^{-floor(m/2)} n with small n, the scattering midpoint remains compact (or grows with |n|), but ω(w,L^m w)=ω(n,L^m n), whose phase /N need not be small at m≈2log_λ N. Therefore one may not use lift shift to obtain unphased trace equality of H(-z') insertions. The exact sandwich (1) uses a different product order/gauge and carries no such scalar. A coherent aperture quantization intended to use sandwich folding has to reproduce these genuine phases and full translated-root geometry rather than choose convenient alias signs.

## Exact frame criterion at the selected pin

For completeness define C_z=H(z)^*H(L^d z). For any finite library, (1) gives |tr_N U^d|²≤||mean_z C_z||_{HS,n}². The right side is the actual signed Gram average of H(z)^*U^dH(z)U^{-d}. To bound unnormalized critical short trace o(√N) it would suffice to prove this average o(N^-1). At bare τ=0 the ordinary Weyl covariance makes C_z a scalar Weyl at difference (L^d−I)z, with exact finite orthogonality if those labels are distinct mod N. At literal τ the available H product approximation is only on small fixed or sufficiently tiny growing boxes, far short of the >N needed independent labels. The missing estimate concerns this exact OTO Gram, not merely the existence of exact H routing. No such estimate claimed.
