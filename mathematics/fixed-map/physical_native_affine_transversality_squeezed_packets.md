# Affine transversality with squeezed torus packets

**BGS-TRACE-788.** Keep the literal odd-dimensional \(U_N=e^{iN\tau A_N}M_N\),
\(\tau=10^{-80}\), and its nonlinear classical map \(F\).
Let \(A\in {\rm SL}_2(\mathbb Z)\), \(\sigma=\|A\|_2\ge1\),
and \(V_A\) be a unitary implementer of its covariance in the
periodic modular Weyl system. Then for some \(\eta>0\),
uniformly in \(A\), all \(j\ge1\), shifts \(b\in\mathbb T^2\),
and \(0<\rho\le1\),
\[
 m_0\{x:\|F^jx-Ax+b\|_{\mathbb T^2,\infty}\le\rho\}\ll_\tau\rho^\eta.
\tag{1}
\]
For each fixed \(0<\epsilon<1/2\), uniformly in external Weyl
labels \(v\) and under \(8^j\sqrt{\sigma}\le N^{1/2-\epsilon}\),
\[
 |\operatorname{tr}_N(D_v^* U_N^j V_A^{-1})|
 \ll_{\tau,\epsilon} N^{-\epsilon\min(1,\eta)/2}.
\tag{2}
\]
At fixed positive \(j\), the class includes norm up to a constant
times \(N^{1-2\epsilon}\). Earlier unsqueezed packet comparison
has the corresponding \(\sqrt N\) scale in the affine matrix.
Equation (2) concerns operator overlap with a linear quantization,
neither equality of spectra nor a Heisenberg-time form factor.

## Uniform classical finite type over all affine linear parts

Use the analytic stable plaques of TRACE-776 and bounded-density
product charts of TRACE-599, as in the mixed-time plaque argument
TRACE-787. In adapted bare axes, each lifted stable leaf is a global
graph over the bare stable parameter: the complete oriented
unit stable field has uniformly positive stable-coordinate speed
in the fixed cone. The graph has real-analytic local germs on
a common disk, with jets continuous in the center. A straight
local segment would then give an entire straight lifted leaf by
the one-variable identity theorem.

A rational such line would give a closed noncontractible stable
curve. Forward iteration contracts its length to zero, while its
nonzero homology \(L^j n\) forces length at least one, a contradiction.
An irrational straight leaf would be dense, making the continuous
stable direction a single constant span. For a fixed unit vector
\(e\) in that span, \(\int_{\mathbb T^2}DF^j(x)e\,dx=L^j e\) and
uniform contraction forces \(e\) into the bare stable span.
But the nonzero fixed-point shear computed in TRACE-787 does not
preserve that span. There is no straight stable plaque in any slope.

On each small plaque \(x(t)=a+t e_s+w_a(t)e_u\), project along the
large left singular direction of \(A\) and divide by \(\sigma\).
Up to a constant, the negative affine contribution is
\(-\alpha t-\beta w_a(t)\), with \((\alpha,\beta)\) in a fixed
compact ellipse avoiding zero (projections of the unit right singular
direction onto the fixed adapted basis). It cannot be constant on an
interval, by the nonstraight result; compactness gives a finite set
of derivative orders, one uniformly nonzero on each chart and
parameter-direction subpatch. For all fixed positive derivative
orders, normalized forward \(F^j\) jets along these stable plaques
are \(O((.2)^j/\sigma)\), by the holomorphic stable contraction.
Thus the same finite-type lower bounds apply except possibly for
finitely many \((j,A)\). In any such pair \(F^j-A\) cannot be
constant modulo the lattice: by homology it would force \(A=L^j\),
then \(DF(0)^j=L^j\), so \(DF(0)\) commutes with the simple-spectrum
\(L^j\) and preserves its stable line, contradicting the shear.
Use compact local lifts and analytic directional finite type for
these finitely many pairs (no periodic-lift assertion for \(A\ne L^j\)).

For a fixed plaque the lifted mismatch takes values in a rectangle of
side lengths \(O(\sigma)\), \(O(1)\) in the left singular axes,
centered at a possibly large vector. Uniform lattice packing gives
\(O(\sigma)\) relevant deck points, and the total length of the
normalized large-axis deck windows is \(O(\rho)\). The Rolle
decomposition used in TRACE-787 bounds the bad derivative portion by
\(O(\epsilon_0^{1/(r-1)})\) when the selected order \(r>1\), and the
preimage on the finitely many good monotone components by
\(O(\rho/\epsilon_0)\). For \(r=1\) use the slope directly. Thus
each plaque yields a positive uniform power of \(\rho\), with no
factor \(\sigma\) left. Integrate the bounded conditional densities.
This proves (1).

## Exact periodization with squeezed covariance

Use \(e(t)=\exp(2\pi it)\) and the ordinary-half real-line Weyl
\(W^c_{(a,b)}f(x)=e(a(x+b/(2N)))f(x+b/N)\).
Let \(R\) consist of right singular vectors of \(A\), with expanding
direction first, and choose
\[
 \Sigma=(4\pi N)^{-1}R\,{\rm diag}(\sigma^{-1},\sigma)R^t.
\]
Both \(\Sigma\) and \(A\Sigma A^t\) are bounded above by
\(\sigma I/(4\pi N)\). For
\(f(x)=(2\alpha)^{1/4}\exp[-\pi(\alpha+i\beta)x^2]\) take
\(\alpha=(4\pi\Sigma_{11})^{-1}\) and
\(\beta=-N\Sigma_{12}/\Sigma_{11}\).
Completing the square gives
\[
 \langle f,W^c_d f\rangle=\exp(-2\pi^2 d^t\Sigma d).
\]
Here the variance of \(Q=x\) is \(1/(4\pi\alpha)\),
the covariance with \(P=-i\partial/(2\pi N)\) is
\(-\beta/(4\pi\alpha N)\), and the variance of \(P\) is
\((\alpha^2+\beta^2)/(4\pi\alpha N^2)\); the determinant is
\((4\pi N)^{-2}\), which gives the specified \(\Sigma\) exactly.

For \(S_x=\sum_{\ell\in\mathbb Z} f(x/N+\ell)\), \(x\) modulo \(N\),
Poisson summation on the fine mesh gives
\[
 N^{-1}\langle S,W_{(a,b)}S\rangle
 =\sum_{n,k\in\mathbb Z}(-1)^{an+kb+knN}
       \langle f,W^c_{(a-kN,b+nN)}f\rangle .
\tag{3}
\]
All summands and the intermediate Gaussian interchange are absolutely
summable. To check the sign, group the two periodization indices by
their difference \(n\), writing the first real argument as
\(x/N+\ell\). The extra \(n\) in the second argument produces the
midpoint phase \((-1)^{an}\). Fourier mode \(kN\) in Poisson shifts
the modulation from \(a\) to \(a-kN\), producing
\(e(k(b+nN)/2)=(-1)^{kb+knN}\).
For \(\|d\|_\infty\le N/4\), any nonzero alias has norm at least
\((3/4)N\max(|n|,|k|)\). With the least eigenvalue
\(1/(4\pi N\sigma)\), this bounds their absolute sum by
\(O(e^{-cN/\sigma})\) by square-shell summation.
At \(d=0\) equation (3) also gives the exact normalization
\(s=N^{-1}\sum_x|S_x|^2=1+O(e^{-cN/\sigma})\).
Use the finite unit vector \(S/\sqrt{Ns}\).

## Quantum localization and conclusion

Periodic modular Weyls at odd \(N\) satisfy the symplectically
invariant modular-half product, so \(D_d\mapsto D_{A^t d}\) extends
to an inner automorphism of the full matrix algebra, choosing the
implementer with \(V_A^*D_dV_A=D_{A^t d}\).
Changing to ordinary halves introduces \((-1)^{q(A^t d)-q(d)}\),
where \(q(d)=d_1d_2\) modulo two. This difference is linear by
invariance of its polarization under \(A\) modulo two, and contributes
only a common affine center shift. External Weyl displacement
contributes another shift, also covered by (1).

The unit seed above and its image under \(V_A\) have basic-marker
errors \(O(\sqrt{\sigma/N})\) about their respective centers, by
(3), the two covariance upper bounds and
\(\|A^t e_i\|_\infty\le N/4\) for large \(N\) in the stated range.
Each translated seed has the same localization about its translated
center. Weyl averaging gives exact frame resolution \(I/N\) for any
normalized seed, even though it depends on \(A\).
Propagating the physical packet by the kick/bare estimates of
TRACE-747 gives \(O(8^j\sqrt{\sigma/N})\) error at its physical
center. Mesh thickening for the two classical centers costs
\(O((8^j+\sigma)/N)=O(N^{-2\epsilon})\) in the stated range.
Choose \(\rho=N^{-\epsilon/2}\). The fraction of close centers
is \(O_\tau(\rho^\eta)\) by (1); when separated, move a basic
Weyl marker across the overlap to bound it by
\(O(8^j\sqrt{\sigma/N}/\rho)=O(N^{-\epsilon/2})\).
The exact frame average yields (2) after cyclicity and adjoint
as in TRACE-787. In particular the normalized Hilbert--Schmidt
distance from any scalar-phase and Weyl multiple of any such
\(V_A\) tends uniformly to \(\sqrt 2\).

[Finite verification and scope](../../evidence/research/20261215_affine_transversality_squeezed_packets/README.md).
