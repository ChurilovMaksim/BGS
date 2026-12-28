# Removing simplicity/cyclicity: the same conditional test on the entire dimension sequence

**Companion to BGS-TRACE-1884.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


For an arbitrary finite unitary U, including repeated eigenvalues, let e be any unit vector. Take W=span{U^k e:k≥0}. In finite dimension W is invariant under U and U* (U|W is an isometry onto W), and e is cyclic on W. Write D=U|W^perp, U_c=U|W, r=dim W≥1. Then
\[
 U_s=D\oplus (I_W+(e^{2\pi is}-1)ee^*)U_c,\qquad
 A_e=D\oplus A_c,\quad A_c=P_{W\ominus\mathbb Ce}\,U_c|_{W\ominus\mathbb Ce}.
\]
The strictly-interior eigenvalues ζ used to build the finite Blaschke B are those of A_c, not the unit-circle eigenvalues of D. The fixed factors det(I-zD) cancel in p_a/q. B has degree r and B(0)=0, so its H² isometry, phase covariance and reflection cutoff are unchanged. In (C3) retain **all** of Tr A_e^m = Tr D^m + Tr A_c^m.

Always unfold by the FULL dimension N. Then F_N(x+N)=F_N(x)+r and F'_N=N^{-1}[1+Σ_{ζ∈spec A_c}P_{ζ̄}(−2πx/N)], with algebraic multiplicity. Matching moving roots still has total displacement N d for a phase arc of length d: det U_s=e^{2πis}det U and every moving branch is monotone. The other N−r labels do not move. The full common-origin process retains intensity exactly one, independent of r. Thus the annealed-weak-to-all-pins theorem and (C1)–(C3) hold with no cyclicity, simplicity, or arithmetic hypothesis.

For the bounded criterion (6), multiply the exterior void factor conditional on T by the indicator that the FIXED periodic eigenvalues of D, translated by that same T, avoid the prescribed union. For the one-field criterion define
\[
 Z_N(T)=\sum_{x\in\xi_{D,T}}\phi(x)+\int\phi(x)\,dH_T(x).
\]
Here ξ_{D,T} denotes the translated configuration of the fixed summand in the full N-periodic coordinates, with multiplicity; the first sum vanishes if W is the whole space. The discrepancy formula (D2) holds without alteration, since the identical fixed contribution cancels. Formula (D3), its bounded residual, and the equivalences continue to hold. The optional fixed-phase Vandermonde density for simple input was not used and is not asserted unchanged under degeneracies.

In particular the conditional test is now valid for the original one-body fixed-coupling family along **all odd N**, including 7|N, with any chosen native aperture. Where project theorems already show e₀ is cyclic the fixed component is absent; otherwise one must account for it as above, not drop it or assume it asymptotically invisible. This removes a structural restriction on the transfer statement, NOT the open native weak/equidistribution or tail/positive-ceiling requirements.
