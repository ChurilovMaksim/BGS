# Exact twisted-orbit count and paucity of raw coordinate rotations in low tubes

Registered scope: **BGS-TRACE-882**.

Use the exact cover localization and its notation, and let m≥3. Let P be cyclic shift on m coordinates. For the quadratic part of the twisted action the Hessian is H0=(-6I+P+P⁻¹)/4 and the linear gradient is ℓ_r=(-3r/4,0,…,0,r/4). These descriptions also hold at m=3, where P and P⁻¹ are distinct and each neighbor edge occurs exactly once. The correction G_r is independently 4-periodic in each coordinate by the exact affine gluing for both ends of each edge. Thus, for u∈Z^m,
`∇S_r(q+4u)=∇S_r(q)+4H0 u`.
As in the cover theorem, strict diagonal dominance gives ||H0⁻¹||∞≤1, and the nonlinear Hessian has norm at most a fixed κ<1. The unique solution q*(k) for each k∈Z^m, by global contraction, therefore obeys q*(k+4H0u)=q*(k)+4u. Conversely, if q*(k) and q*(k') project to the same q-vector modulo 4, those two aliases differ by an indexed lattice element 4H0u. The exact number of rooted, twisted q-orbits is thus
\[
  D_m = [\mathbb Z^m:(4H_0)\mathbb Z^m]
      = \prod_{j=0}^{m-1}(6-2\cos(2\pi j/m))
      = \lambda^m+\lambda^{-m}-2,\qquad \lambda=3+2\sqrt2.
\]
Indeed each product term is λ(1−ω_j/λ)(1−ω_j⁻¹/λ), and the roots of unity product gives the last identity. Each root defines one initial momentum modulo 1, and every twisted orbit gives a root, since the incoming momentum as a function of the next q for fixed current q is a circle map of degree −1, with derivative near −1/4 and hence bijective. Rooted orbits of smaller period are counted as their distinct initial points, not as primitive cyclic classes.

Let W_low be the set of physical position words (modulo 1) admitting at least one all-low lifted grid word for some twist r. If all derivatives in the lift are within 2δ of integers, its sup-norm q distance to the associated root is at most 2δ/(1−κ) by the uniform contraction estimate. Taking a circular interval in each lifted coordinate gives at most (4Nδ/(1−κ)+2)^m grid vectors for each root, independently of r. Projection modulo N in each coordinate can only decrease the number of possibilities, so
`#W_low≤4D_m(CNδ+2)^m`.
No additional 4^m is inserted for lifts: the preceding count already counts lifted words before projection.

For a positive rooted coordinate-rotation diagnostic, each word admits at most m cyclic shifts (this also bounds the diagnostic that counts tied shifts with multiplicity). Each term is the original physical Markov loop weight, a product of m values |U_{q_{j+1},q_j}|², bounded by (C_U/N)^m from the literal one-step entry bound. Thus the raw positive rotation mass restricted to W_low satisfies
`M_rot(W_low)≤4m [λ C_U(Cδ+2/N)]^m`.
At the localization scale δ=N^(-1/2+ζ), ζ<1/2, and Heisenberg clocks, this is exp(−c m log N) for any sufficiently small fixed c>0. It is also uniform with any multiplicative positive date masks bounded by one.

This bound is a support diagnostic against interpreting raw coordinate rotations as the surviving full trace weight. W_low is an existence-of-lift predicate on base words, not an exact signed decomposition by base word; a base word can have both low and high lifts. The results do not pair off the signed tube contributions, evaluate any orbital weight, or imply the complete form factor.
