# Uniform mixed trace cancellation and coherent return deletion

**BGS-TRACE-787.** Let \(U_N=e^{iN\tau A_N}M_N\) be the original fixed-strength zero-character
odd-dimensional family, \(\tau=10^{-80}\), and \(F=C_\tau L\) its
classical map, in the coordinates of TRACE-765. There are constants
\(\eta,\gamma>0\) (at fixed \(\tau\)) such that uniformly in the torus
shift \(b\), all positive integers \(j\), and \(0<\rho\le1\),
\[
m_0\{x:\|F^j x-L^j x+b\|_{\mathbb T^2,\infty}\le\rho\}\ll_\tau\rho^\eta.
\tag{G}
\]
Uniformly in all external Weyl labels \(v\), all odd \(N\) and
\(1\le j\le J=\lfloor\log N/(8\log8)\rfloor\), consequently
\[
|\operatorname{tr}_N(D_v^* U_N^jM_N^{-j})|\ll_\tau N^{-\gamma},
\qquad \gamma=\min(\eta/4,1/8).
\tag{M}
\]
Below we apply (M) to the short initial and terminal pieces of the
high-return 41-power band. An independent exact cyclic deletion removes
the entire visit class there with additive \(o(1)\), but neither
deletion estimates the residual signed trace.

## Classical mismatch without a loss from deck wraps

Use adapted bare coordinates \(u,s\) with multipliers \(\lambda,\lambda^{-1}\)
and irrational bare stable direction \(e_s\). In the common lifts,
\(\Delta_j=F^j-L^j\) is periodic and
\(\Delta_{j+1}=L\Delta_j+(F-L)\circ F^j\). The stable coordinate is
bounded uniformly, the unstable one by \(C_\tau\lambda^j\). Thus with
\(b\) taken in a bounded fundamental square, the box for relevant deck
translations has \(O_\tau(\lambda^j)\) lattice points by packing
disjoint unit squares into a fixed enlargement. No arithmetic lattice
spacing in a projected one-dimensional coordinate is assumed.

Use the inverse-map variant of the graph transform in TRACE-776
(interchange unstable/stable directions). A local stable plaque is
\(a+w_a(t)e_u+t e_s\), with analytic \(w_a\) on a uniform complex disk.
Jets in \(t\) are continuous in \(a\) on a smaller disk by uniform
contraction of the finite graph transforms followed by Cauchy. The
stable parameter map sends \(t\) to \(t'\) with \(|t'|\le .2|t|\)
on a reduced common complex disk: the bare factor is \(<.172\)
and the kick is analytic and uniformly small. This follows from
the same cone/slope and small analytic derivative estimates for
\(F^{-1}\) as for \(F\) in TRACE-776; real plaque invariance extends
holomorphically. Thus the \(t\)-derivatives of all fixed positive
orders of \(\lambda^{-j}\ell_u F^j\) on the plaque are
\(O_k((.2/\lambda)^j)\). The bounded-Jacobian product charts of
TRACE-599 §2 apply to the inverse map as well: its projective fiber
contraction \(1/25\) dominates the base Lipschitz bound and its
\(3/2\) power. Reparameterize by the bare stable coordinate, whose
derivative along the stable plaque is bounded away from zero in
the cone. This gives bounded conditional Lebesgue densities.
No analyticity of the transverse parameter is used.

No analytic plaque is locally a straight bare stable line. If one
were, analytic continuation along that complete connected stable
leaf would make it the entire irrational line; its projection is
dense and continuity would make the stable bundle everywhere equal
to the bare direction. At the fixed origin the exact kick Hessian
satisfies \(g_{qq}(0)/\pi^2=-196+39.2-.048=-19606/125\) and
\(g_{qp}(0)=g_{pp}(0)=0\), hence
\(DF(0)=\begin{pmatrix}1&0\\-9803\pi\tau/125&1\end{pmatrix}L\),
which does not preserve that direction. This is a contradiction.

By compactness of the product charts and continuity of plaque jets,
the derivative orders \(1,\ldots,r\) of each \(w_a\) cannot
simultaneously be small, with one common \(r\) and threshold on a
finite product cover. On a given plaque interval a selected derivative
of order \(k\le r\) stays bounded away from zero. The same holds for
\(\lambda^{-j}\ell_u\Delta_j\) on these intervals for all sufficiently
large \(j\), as its derivatives converge to those of \(-w_a\).
If \(k\ge2\), the points where its first derivative has modulus at
most \(\epsilon\) have length \(O(\epsilon^{1/(k-1)})\), by the
one-variable sublevel bound on the derivative. The rest has a bounded
number of monotone components by Rolle (each of the equations
\(f'=\pm\epsilon\) has at most \(k-1\) solutions). For \(k=1\) the
derivative is uniformly nonzero directly. The union of normalized
unstable deck windows has total length \(O_\tau(\rho)\), since each
has length \(O(\lambda^{-j}\rho)\). On the good components the
preimage has length \(O_\tau(\rho/\epsilon)\). Choosing
\(\epsilon=\rho^{(r-1)/r}\) for \(r>1\), or using the direct bound
for \(r=1\), gives \(O_\tau(\rho^{1/r})\). Integrate in the bounded
product chart densities.

For the finitely many remaining positive \(j\), \(\Delta_j\) is a
nonconstant real-analytic periodic vector function. Otherwise its
origin derivative would vanish and \(DF(0)^j=L^j\); then \(DF(0)\)
would commute with \(L^j\) and preserve its simple stable eigenspace,
contradicting the same shear. Pick a nonconstant Cartesian component
and use finitely many directional analytic finite-type charts on
the compact torus, with bounded wraps for each of these fixed \(j\).
Take the minimum exponent and maximum constant in this finite part.
This proves (G).

## Exact finite frame and the physical packet estimate

For the frame of TRACE-747 the translated packets at the \(N\)-mesh
points have projector average \(I/N\) by the irreducible Weyl
conjugation average. In its marker convention \(D_v\) translates the
center by \(-Jv/N\) exactly. Thus
\(\operatorname{tr}_N(D_vM_N^jU_N^{-j})\) is the uniform mesh average
of overlaps of \(U_N^j\psi_x\) with \(D_vM_N^j\psi_x\), centered at
\(F^j x\) and \(L^j x-Jv/N\). Taking the adjoint and using cyclicity
gives the observable in (M). In particular the shift is outside
the physical iterate, not inserted at an intermediate time.

Use the exact Weyl propagation and kick Gronwall in TRACE-747:
the one-step localization error grows by at most
\(7e^{10^6\tau}<8\), and has an \(O(N^{-1/2})\) semiclassical source.
The kick bound uses the finite coefficient mass at most 2, the
support bound \(|c|_1\le10\), and the sine cubic remainder for the
two basic markers. Therefore each of the two propagated packet
localization errors is \(O(8^j/\sqrt N)\), and the Lipschitz bound
for the classical map is also \(<8\). The fraction of mesh points
whose centers are within \(\rho\) is at most the area of the
\(\rho+O(8^j/N)\) mismatch set (cover mesh points by their disjoint
cells). At every other point one of the two basic Weyl center
eigenvalues is separated by \(\gg\rho\); moving its unitary across
the inner product bounds the overlap by \(O(8^j/(\sqrt N\rho))\).
Use (G), \(\rho=N^{-1/4}\), and \(8^j\le N^{1/8}\) to prove (M).

## High-return cyclic deletion on the same physical family

On \(N=41^n\) set \(W(X)=U_N X M_N^{-1}\) on Hilbert--Schmidt with
scalar product \(\operatorname{tr}_N(X^*Y)\). For \(q=41^\ell<N\)
let \(P\) project onto the Weyl algebra spanned by the labels
\((N/q)(\mathbb Z/N\mathbb Z)^2\); it has rank \(r=q^2\).
It is the conditional expectation obtained by averaging conjugation
by the annihilator labels \(q(\mathbb Z/N\mathbb Z)^2\). Put \(Q=I-P\).
At a clock with \(d_m\ge N/q\) as in TRACE-786, the bare operator
\(M_N^{-m}\) commutes with the annihilator, hence lies in \(P\).
The vacuum \(I\) lies there as well. Bare conjugation preserves the
algebra and the expectation is bimodular. Therefore the restricted
norm of \(PW^jP\) is \(O(q^2N^{-\gamma})\) by expanding the projection
of \(U_N^j M_N^{-j}\) in its \(q^2\) Weyl coefficients and using (M).
Writing \(B_j=PW(QW)^{j-1}P\), the renewal identity for
\(H_j=PW^jP\) is \(\mathcal H=(I-\sum_j z^j B_j)^{-1}\).
On the truncated absolute norm algebra up to order \(J\), Neumann
inversion gives \(\sum_{j\le J}\|B_j\|\ll Jq^2N^{-\gamma}\) whenever
the latter tends to zero. Telescope the first \(J\) and the adjoint
last \(J\) steps in
\(\operatorname{tr}_N U_N^m=\langle M_N^{-m},W^m I\rangle\):
their replacements by \((QW)^J I\) and \((QW^*)^J M_N^{-m}\)
cost \(O(Jq^2N^{-\gamma})\) per normalized amplitude. Summing squared
errors in the form factor via the per-clock Lipschitz bound on
\(|z|^2\) and the \(O(q)\) high clocks costs \(O(Jq^3N^{-\gamma})=o(1)\)
for \(q\le N^{\gamma/4}\). The long overlap is not bounded by (M).

A different cyclic argument, independent of (M), removes all visits
in the supertrace. Write \(W=\begin{pmatrix}A&B\\C&D\end{pmatrix}\)
on \(P\oplus Q\), so \(D=QWQ|_Q\), and
\(\Phi(z)=z(A+zB(I-zD)^{-1}C)\). If a \(D\) eigenvector has unit-circle
eigenvalue, unitarity implies \(By=0\) and its line reduces \(W\);
all such modes are semisimple by contractivity. Their direct sum
contributes to both traces and does not enter the transfer. On
the remaining block the resolvent extends to the boundary. From
\(W(x,zY_zx)=(S(z)x,Y_zx)\), \(Y_z=(I-zD)^{-1}C\), \(S=\Phi/z\),
polarization gives \(I-S(w)^*S(z)=(1-\bar w z)Y_w^*Y_z\). Thus
\(\Phi\) is inner with \(\Phi(0)=0\). Its powers are pairwise orthogonal
in Hilbert--Schmidt Hardy norm, each with squared norm \(r\).
Schur's determinant formula and logarithms at the origin give
\[
 \operatorname{Tr}_{HS}(W^m)-\operatorname{Tr}_Q(D^m)=m h_m,\qquad
 h_m=[z^m]\operatorname{Tr}_P\sum_{k\ge1}\Phi(z)^k/k,\qquad
 \|(h_m)\|_{\ell^2}\le (\pi/\sqrt6)r .
\]
The last step is the Hilbert--Schmidt trace inequality and
\(\sum k^{-2}=\pi^2/6\). The \(m/k\) coefficient counts cyclic words
with \(k\) visits, or follows directly from the determinant;
thus all words which ever visit \(P\) are removed in this supertrace
form. It is not the same observable as the individual endpoint deletion.

As \(\operatorname{Tr}_{HS}(W^m)=\operatorname{Tr}U_N^m\,
\overline{\operatorname{Tr}M_N^m}\), and
\(|\operatorname{Tr}M_N^m|=d_m\), division by
\(N\overline{\operatorname{Tr}M_N^m}\) shows normalized amplitude
\(\ell^2\) error \(O(q^3/N)\) on high-return times in the band.
There are \(O(q)\) such clocks, so any fixed bounded clock weight
has squared-band error \(O(q^{7/2}/N+q^6/N^2)=o(1)\) if
\(q=o(N^{2/7})\). The sum left over is the weighted square of the
signed compression trace divided by this same bare normalization.
The proof gives neither a sublinear-in-\(q\) bound for its band energy
nor any estimate for the complementary \(d_m<N/q\) clocks.

[Finite verification and scope](../../evidence/research/20261215_uniform_mixed_trace_and_return_deletion/README.md).
