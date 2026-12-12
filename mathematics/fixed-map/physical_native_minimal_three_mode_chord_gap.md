# Three Fourier directions already give a uniform fixed-kick chord gap
12 December 2026. A generality addendum to /agent_notes/bgs_20261212_raw_uniform_chord_gap.md. The cited G1–G8 proof supplies the quantum estimate after checking its two symbol requirements; this addendum supplies an explicit minimal-looking family where the nonlinear requirement is uniformly quantitative. It does not assert necessity of three directions in every Fourier model.

Let α,β,γ be nonzero complex constants and e(t)=exp(2πit). For the real symbol
$
 g(q,p)=2\operatorname{Re}(\alpha e(q)+\beta e(p)+\gamma e(q+p)),
$
write (v_1=(1,0),v_2=(0,1),v_3=(1,1)), and let (b=(b_q,b_p)) be a centered displacement on the torus. Set (d_i=e(v_i\cdot b)-1), (G_b=g(\cdot+b)-g). If (B=\max(\|b_q\|,\|b_p\|)>0), at least two of (\|b_q\|,\|b_p\|,\|b_q+b_p\|) are at least (B/2): the larger coordinate is one, and the circle triangle inequality gives the other. Hence at least two (|d_i|\ge 2B).

The Hessian (D²G_b(z)) is a sum (sum_i h_i(z)v_iv_i^T), where (h_i=-(2π)^2(c_i d_i e(v_i\cdot z)+\overline{c_i d_i}e(-v_i\cdot z))) and (c_i=α,β,γ). In dimension two,
$
 \det(D²G_b)=\sum_{i<j}\det(v_i,v_j)^2 h_i h_j.
$
Every (|\det(v_i,v_j)|=1). The three positive pair-sum frequencies ((1,1),(2,1),(1,2)) each occur only in their indicated positive pair (check the other pair's difference frequencies and negatives). Thus one Fourier coefficient of the determinant has magnitude at least ((2π)^4\min_{i<j}|c_i c_j|\,4B^2). The sup norm of that determinant is no smaller. This supplies G11, uniformly including limiting directions after division by (|b|^2). Nearest-edge nonzero coefficients also hold along e₁,e₂ and their sum. Via G1–G8, at every sufficiently small fixed nonzero coupling the original Weyl unistochastic matrix for this kick, followed by any metaplectic permutation, has an N-uniform singular gap on the nonconstant nonzero chord space for all sufficiently large odd N. The corresponding iid full Weyl readout has raw fourth moment 2 plus exponentially small error for m comparable with N (with the stated N² prefactor). Constants depend on g and the fixed coupling, not dimension. They are not claimed uniform as coupling tends to zero, and this is not about the unmarked spectrum.

The determinant requirement is open in C³ among real finite Fourier perturbations of this symbol: the Hessian displacement difference for an error symbol u is bounded by (C\|u\|_{C^3}|b|), uniformly including along shortest coordinate arcs. Hence the determinant changes by (O(|b|^2(\|g\|_{C^3}\|u\|_{C^3}+\|u\|_{C^3}^2))). The three nonzero Fourier coefficients remain nonzero under a sufficiently small perturbation. For a fixed finite-support family the remaining G3 analytic/derivative constants, and a sufficiently small coupling interval, can also be chosen locally uniformly. A common nonzero gap as τ→0 is impossible (bare permutation). This is an explicit model family, rather than a heuristic genericity claim.
