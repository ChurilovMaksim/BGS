# Polynomial marked realization of scalar anti-periodic UNI and its exact Fourier-lift boundary

**Scope.** The signed agent's independently audited actual quantum scalar temporal nonintegrability gives the full exact mixed rectangle phase on the *root* anti-periodic difference fiber. Here we show those mixed rectangle shifts can be represented by polynomial integer marks, not only exponentially large balanced lifts, with arbitrary inverse-power approximation of the bilateral phase. However root and twist are Fourier-dual roles. The result does not yet lift the scalar temporal rectangle to a one-/four-body operator commutator Ward or to a broad Half norm.

## 1. Polynomial anti-root representatives

Keep S, H=log λ and h≈N as in signed source native_quantum_scalar_antiperiodic_fiber_exact_temporal_nonintegrability.md. Stable/unstable projections are P_s,P_u. Let J=ceil(C_M log N)≪h. For any fixed bounded stable real a choose
\[
 n_a=\operatorname{round}(S^{-J}(S^h+I)a),\qquad
 a_h=(S^h+I)^{-1}S^J n_a\pmod {\mathbb Z^2}.
\]
Rounding standard integer coordinates gives |n_a|≤Cλ^J and the integer mark \(p_a=S^J n_a\) satisfies |p_a|≤Cλ^{2J}. The actual lift errors from the stable/unstable eigenvalue scales of \((S^h+I)^{-1}S^J\) are
\[
 |P_s(a_h-a)|\le C\lambda^{-J},\qquad
 |P_u(a_h-a)|\le C\lambda^{J-h}.
\]
For bounded unstable b choose j=h−J:
\[
 n_b=\operatorname{round}(S^{-(h-J)}(S^h+I)b),\quad
 b_h=(S^h+I)^{-1}S^{h-J}n_b.
\]
Here |n_b|≤Cλ^J as well, and
\[
 |P_s(b_h-b)|\le C\lambda^{J-h},\qquad
 |P_u(b_h-b)|\le C\lambda^{-J}.
\]
Its nominal integer mark is large, but exactly equivalent on the torus to \(p_b=-S^{-J}n_b\), since
\[
 (S^h+I)^{-1}S^{h-J}n_b=S^{-J}n_b-(S^h+I)^{-1}S^{-J}n_b.
\]
The first term is integer. Thus both shifts belong to the true homogeneous anti-root group and have representatives |p_a|,|p_b|≤Cλ^{2J}=N^{O(C_M)}. This remains true uniformly for scaling a,b by any bounded real parameters. Replacing S by its inverse L in the physical winding convention changes the representative by an exact sign/modular integer identity, not the group or size.

## 2. Temporal mixed rectangle approximation

Use the signed proof's exact scalar potential ψ_N and uniform α-Hölder norm O(τ), α fixed e.g.1/2. For each compatible affine center/anti pair (z,z',w), its h-time phase rectangle along a_h,b_h is exactly periodic with seam, as in signed source §4. On |t|≤J/4 the propagated errors from (a_h,b_h) to (a,b) are ≤C λ^{-3J/4}, so total difference of the O(J) central terms is O(τJ λ^{-3αJ/4}). For positive t>J/4 up to h/2, stable a_h satisfies
\[
 |S^t a_h|\le C(\lambda^{-t}+\lambda^{t+J-h}),
\]
hence the whole mixed rectangle term is bounded by the α-power of this single small shift, uniformly in the other shift. Sum the contracting geometric series and the exponentially small |t|≤h/2 unstable error. Negative tail uses b_h identically. Compare also the infinite bilateral rectangle tails. Thus uniformly across all affine compatible scalar fibers,
\[
 |U_{N,h}^{per}(z,z',w;a_h,b_h)-U_N(z,z',w;a,b)|
 \le C\tau\big(J\lambda^{-3\alpha J/4}+\lambda^{-\alpha J/4}+h\lambda^{-\alpha(h/2-J)}\big).
\tag{1}
\]
For arbitrary prescribed M, choose C_M sufficiently large and get O(τ N^-M). Even after multiplying phase by N, the approximation can be arbitrarily power-small. Bare character cancellation is exact as in signed source. This improves the *mark size* in that proof: one may use actual polynomial winding labels while preserving the scalar UNI lower bound at any fixed polynomial center separation (choose M beyond that separation exponent).

## 3. Exact Fourier role of these marks: do not identify two dual shifts

The true proper-period fold TRACE1972 Eq.(1) averages compatible **twists** \(\xi\in\Theta^-_{2,h}\), which are the annihilator of the half-period root subgroup \(G_h^+\subset G_{2h}\). Its trace is the exact scalar Fourier transform
\[
 T(\xi)=\operatorname{Tr}U_{N,2h,\xi}
   =\sum_{x\in G_{2h}}\beta_{N,2h}(x)\chi_\xi(x)
\]
with the exact winding-character convention maintained there. Character orthogonality gives
\[
 \mathbb E_{\xi\in\Theta^-}|T(\xi)|^2
  =\sum_{v\in G_h^+}\sum_x\beta(x+v)\overline{\beta(x)}.
\tag{2}
\]
Equivalently put \(K_{\rm root}=G_{2h}/G_h^+\), \(F(c)=\sum_{x\mapsto c}\beta(x)\); T on Θ⁻ is ordinary unnormalized Fourier transform of F. The anti group \(G_h^-\) maps to K_root with kernel the four 2-torsion points and image of index four, precisely the four affine anti-drive translates in the signed proof. Its role as root quotient translations differs from the compatible twist subgroup, even though both have the same anti-periodic arithmetic up to coordinate relabeling.

A common root translation by a_h sends F(c) to F(c+a_h), hence the twist trace is multiplied by the character \(\chi_\xi(-a_h)\) (sign set by Fourier convention). It leaves the entire right side of (2) and the uniform twist trace norm unchanged. In contrast a translation of the twist variable \(\xi\mapsto\xi+b\) multiplies the root β coefficients by the character \(\chi_b(x)\). The corresponding multiplication and shift on the scalar twist Hilbert space satisfy the exact Weyl commutation identity
\[
 L_b M_a=\chi_b(a) M_a L_b
\]
up to convention sign, with a bare scalar commutator independent of the quantum potential. Thus merely realizing both shifts by integer labels of the same anti-periodic lattice is not an operator lift of the nonlinear temporal rectangle.

Indeed for each fixed center pair the scalar weight ratio \(f_{z,z'}(w+a)/f_{z,z'}(w)\), with \(f=\exp(iN\sum\phi_N)\) its pure phase, is a diagonal *function depending on the quantum potential and the centers*. Its commutator with root translation by b multiplies by \(\exp(iN U_{N,h}^{per})\), exactly the UNI rectangle. This is an exact operator statement on the scalar anti-root function space, but not on the finite physical adjoint two-copy tape. The scalar root function space has exponential dimension in h; the physical tape has dimension N⁴. No isometric identification of the full spaces follows.

TRACE1972 Eq.(6) and TRACE1974 identify (2), after summing and exact cut error, with the signed trace of \(S(P_{diff}(Q\otimes Q)P_{diff})^h\) on the true physical tape. These are equalities of complete signed sums, not identities of the marked root multiplication operators or singular values on the two spaces. In particular translating the root coefficient array by a_h cannot by itself be interpreted as applying the same physical H_b pulse to a candidate surviving frame: actual anti-root pulse construction works by translating the compatible *twist* variable with true transported-base holonomies. A scalar mixed rectangle of the Fourier-dual root phase requires a further marked operator/Fourier lift, perhaps via an operator-valued open quantum tree expansion or a weighted Schur/conditional contraction inequality. The available summed trace identity does not supply that lift.

**Conclusion.** The mark-size/actual closure obstruction is removed on the scalar side by (1), even at polynomial time windows and arbitrary power accuracy. The native quantum UNI and the physical holonomy near-frame now use compatible polynomial integer labels, but action on the two dual spaces is distinct and remains to be connected. No native near-frame contradiction, broad signed Half estimate, J₂ or Sine₂ closure follows from this compatibility alone.
