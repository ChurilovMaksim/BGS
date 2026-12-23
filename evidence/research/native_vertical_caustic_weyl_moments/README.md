# Localized native vertical-caustic moments and global high-order Weyl purity

23 December 2026. **Scope:** At every actual double-zero vertical line, an O(sqrt N) horizontal Fourier band carries a fixed-real-order r>=1 moment of squared Weyl coefficients of order N^(1/2-r). Direct finite Duhamel and modulated Fejer proof plus independent eikonal duality; actual off-rail determinant transversality, joint discretely averaged sublevels and uniform rail Airy sums give the matching global exponent for every fixed real r>=2. In particular gamma is of order N^(-3/2), sum p_v^3 is of order N^(-5/2), normalized HS norm of B is of order N^(-5/4), and normalized trace norm is at least c_tau N^(-3/2), excluding N^(-2) times any fixed log power. The leading global purity on N=41^n is N^(3/2) gamma = C_* - 2 d_* cos(4 tau 41^n + pi/4) + o(1), with d_*>0, and therefore has no limit. This exact coherent two-rail oscillation is a single-kick result and does not sign the four-cycle spectral insertion.

**Independent review:** Independent audit of midpoint entries, shifted Fejer mean/tails and alias-free integer modulation, exact characteristic line and Hölder exponents, uniform rank-one Hessian upper and off-rail/rail high-moment sums. Exact discrete Fejer coefficient and mesh-centering replay, 640 cases.

**Reproduction:**
- `python computations/verification/native_vertical_caustic_fejer_exact.py` and `python -OO computations/verification/native_vertical_caustic_fejer_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_vertical_caustic_weyl_moments.md`](../../../mathematics/fixed-map/native_vertical_caustic_weyl_moments.md). No new Lean certification or external peer review is asserted.

The stronger global upper bound for all fixed real r>=2 was independently audited after local integration: quantitative determinant transversality on the actual tiny fixed rail-complement, integral unimodular stationary charts, joint slope sublevel thickening and uniformly bounded interval variation, and full moving-fold Airy sums (the r=2 logarithmic factor is summable). No assertion about nuclear upper bounds or spectral cancellation follows.

The exact leading profile and the nonconvergence of normalized purity on the 41-power sequence were separately independently audited: strict off-rail dominance, uniform bounded-window parity and tail limits, absolutely convergent transverse Fourier convolution, Gaussian-regularized Fresnel integral with nonzero amplitude, and finite omega-limit argument. No distribution or equidistribution assumption on the phase is made.
