# Fixed-five native paired returns and the first-mark renewal

**Claim:** BGS-TRACE-986. **Date:** 20 December 2026.

This result concerns a signed **marked** portion of the fourth power of the normalized trace at the literal top clock. It does not evaluate the complementary paths, the full fourth moment on a coupling interval, the fixed-pin trace modulus, or the canonical two-point statistic.

## 1. Operator, basis and statement

Use the zero-character map of [FM-001](fixed_model_symmetry_theorem.md),
\(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\).
Put \(B=U_N^5\), \(L=N/41\), \(T=5L\), and
\[
 V=B\otimes B\otimes\bar B\otimes\bar B .
\]
Ordinary traces on this space are divided by \(N^4\), so
\(N^{-4}\operatorname{Tr}V^L=|\operatorname{tr}_N U_N^T|^4\).
Use an orthonormal eigenbasis of the exact \(A_N\), sorted by energy (any ordering within ties). For a sufficiently low fixed regular interval
\(I=[-11/10+\epsilon,-11/10+2\epsilon]\), let \(d\) count its labels. Set \(Q\) to be the coordinate projection onto labels \((i,j,i,j)\) and \((i,j,j,i)\) with \(i,j\in I\), counting identical quadruples only once. Choose one positive leg, and define the short mark \(S\) entrywise from \(QVQ\) by additionally requiring its initial and terminal indices to differ by at most \(K\). Extend \(S\) by zero outside \(Q\). Here \(K\) is a nonnegative integer and the support of the mark refers to energy-order indices, not canonical positions.

The fixed-five basis estimate, uniform in exact eigenvectors in \(I\), is
\[
 \eta:=\max_{i,k\in I}|B_{ki}|\le C N^{-1/2},
 \qquad
 \max_{i\in I}\sum_{k\in I}|B_{ki}|^2,\quad
 \max_{k\in I}\sum_{i\in I}|B_{ki}|^2 \le \rho<1/3 .
 \tag{1}
\]
The two uses of this estimate are distinct:

* If a cyclic checkpoint grid is prescribed, requiring \(Q\) at its checkpoints only, consider paths with at least one mark on a gap of length one. Their normalized signed weight is
\[
 O\!\left(N^{-2}\sqrt{(K+1)/N}\right)=o(N^{-2})\qquad(K=o(N)).
 \tag{2}
\]
The other gaps may have arbitrary lengths; both pairings are summed at every checkpoint.
* With **no checkpoints installed**, count all histories having at least one such mark at any cyclic clock. Their exact normalized signed weight is
\[
 N^{-4}\operatorname{Tr}\{V^L-(V-S)^L\}
 =O\!\left(N^{-2}\sqrt{(K+1)/N}\,e^{C(K+1)}\right).
 \tag{3}
\]
In particular it is \(o(N^{-2})\) for \(K=o(\log N)\). For \(K=o(N)\) the first two signed factorial moments of the mark count are also \(o(N^{-2})\), but this does not imply the no-grid union in that larger range.

## 2. Fixed-five estimate in the exact kick eigenbasis

**Regular graphs.** With \(C_q=\cos(14\pi q)\), the native ordinary midpoint symbol of FM-001 satisfies
\[
 g+1.1\ge .98(1+C_q)+.09(1-C_q)(1+\cos2\pi q)\ge.18(1+\cos 2\pi q).
\]
Here \(r(q+1/2)=(1+C_q)(1-\cos2\pi q)\) bounds the possible negative \(p\)-dependent contribution. At \(q=1/2\),
\(g+1.1=(q-1/2)^2[c(p)+O(q-1/2)]\), where
\(c(p)=\pi^2(492/5+(49/25)\cos(2\pi p-\alpha))>0\).
Thus the levels over the fixed low band and a slightly enlarged band have two regular circle components, interior graphs \(q=\kappa^\pm_E(p)\), with slope \(O(\sqrt\epsilon)\) and \(|g_q|\asymp\sqrt\epsilon\). All microlocal constants below can depend on this fixed band.

**Interpolation and seam.** Put \(h=1/N\) and
\(J_N u(p)=\sum_{x=0}^{N-1}u_x e^{-2\pi ixp}\). It is an \(L^2(\mathbb T_p)\) isometry; normalized sampling \(N^{-1/2} (J_Nu(y/N))_y\) is the unitary discrete Fourier transform. For an interior symbol \(s(q,p)=\sum_l s_l(q)e^{2\pi ilp}\), midpoint quantization sends mode \(x\) to \(x-l\) with entry \(s_l(h(x-l/2))\). In the finite model the output is reduced modulo \(N\) but the same lifted midpoint coefficient is used. If the symbol is supported in \(\delta\le q\le 1-\delta\), all wraps and all outputs sufficiently close to the seam for \(|l|\le \delta N/2\) vanish before reduction: their midpoint is outside that support, also after taking its periodic representative. Large \(|l|\) have operator norm \(O_M(h^M)\) in both models, by summing weighted smooth Fourier tails. Thus such localization intertwines on band-limited inputs to arbitrary order and has negligible seam coefficients. Applying the literal kick operator (\(|l|\le1\)) to the localized output also intertwines. No equivalence across the uncut seam is needed.

For general smooth symbols, the exact finite midpoint Weyl product phase and the Taylor expansion of its exponential give finite symbolic composition with \(O(h^M)\) operator errors from weighted Fourier \(\ell^1\) tails. Let \(u\) be an exact normalized kick eigenvector of energy \(E\in I\). Cut it to the two graph neighborhoods, using cutoffs equal to one near their respective levels and zero near the other. The cutoff complement and each cutoff commutator with \(A_N\) are elliptic away from \(g-E=0\): divide their leading symbols by \(g-E\) on their supports, and recursively remove the successive residual symbols by the same division there. Hence the complement is negligible and each interpolated local component satisfies \((\operatorname{Op}_h(g)-E)v=O(h^M)\) in continuous \(L^2\), for arbitrarily large fixed \(M\).

**Local graph and sampling.** On either graph, write \(g-E=(q-\kappa_E(p))b_0\) with \(b_0\) elliptic. In the successive symbolic product
\(\operatorname{Op}_h(b_h)(D-\kappa_E(p;h))\), \(D=-h(2\pi i)^{-1}\partial_p\), choose the \(p\)-dependent correction to \(\kappa_E\) by evaluating the remainder at the graph, and divide the remaining error symbol by \(q-\kappa_E(p)\) to choose the next coefficient of \(b_h\). Inverting \(b_h\) to finite order gives
\((D-\kappa_E(p;h))v=O(h^M)\) on each fixed \(p\) chart. Here \(\kappa_E(p;h)-\kappa_E(p)=O(h)\) with bounded fixed derivatives. Variation of constants gives a single local WKB mode with bounded amplitude and an \(O(h^{M-1})\) **supremum** remainder: the imaginary correction to the phase derivative is \(O(h)\), so the homogeneous solution and its inverse are uniformly bounded in modulus; the integral of the forcing is controlled by its \(L^2\) norm on the fixed chart. Bound the integration constant by \(L^2\) on a subarc and use a finite partition of unity. Only now sample; the supremum remainder transfers to normalized \(\ell^2\) without presuming general continuous \(L^2\) sampling control. This proof uses neither global Bohr–Sommerfeld labeling nor approximate eigenspaces.

**Five exact steps.** The Fourier-side matrix of \(M_N\), after completing two squares, is, up to a common unit scalar,
\(N^{-1/2}e_N(4^{-1}(3y^2-2yz+3z^2))\).
The residual factor on replacing the modular inverse by \(1/4\) depends only on the parity of \(y-z\); write it as a linear combination of \(1\) and \((-1)^{y-z}\). The two local generating phases are
\([3p'^2-2p'p+3p^2]/4+\varepsilon(p'-p)/2\), \(\varepsilon=0,1\).
With the source graph phase subtracted, the input Poisson condition is
\((3p-p')/2-\varepsilon/2-q(p)\in\mathbb Z\).
A geometric preimage fixes \(j=p'-3p+2q(p)\in\mathbb Z\), so exactly one \(\varepsilon\) is possible, namely \(j\bmod2\), and then exactly one input alias. It gives the graph \(q'=3q-4p,\ p'=3p-2q\) modulo the torus. Thus alternative lifts do not double count a branch. Use smooth chart partitions, and discard nonstationary Poisson aliases by repeated integration by parts; the source generating Hessian \(3/2-\partial_p q\) stays bounded away from zero. The first graph slope is small and later graphs are near the negative cat slope.

For each kick, the exact finite shifts in \(p\) are
\(W_N(l,k)u(p)=e^{2\pi i l(p-kh/2)}u(p-kh)\).
On a sampled phase \(e^{-2\pi iS/h}b\), Taylor expansion has eikonal \(g(S_p,p)\) and first Weyl transport \(i( v\partial_p+\tfrac12\partial_p v)/(2\pi)\), \(v=g_q(S_p,p)\), where the derivative of \(v\) is along the graph. The time-dependent eikonal is \(\partial_sS=-g/(2\pi)\); successive transport equations cancel finite orders of the residual on these fixed charts. Construct one extra order before applying Duhamel to the residual for \(h\partial_s-iA_N\). This gives uniform sampled \(\ell^2\) error of arbitrarily high fixed order at each exact kick. The fixed-five classical map is \(F_\tau^5=(\Phi_g^{-\tau/(2\pi)}S^{-1})^5\); the fixed tiny kick preserves the chart transversality. Indeed \(S^5\) has entries \(3363,4756,2378,3363\) in row order; images of the near-vertical graphs under \(S^{-5}\) have slope separated from either source graph. The same holds for \(F_\tau^5\) by the finite Fourier bounds on \(g\) and five fixed compositions. At the final overlap apply one-dimensional stationary phase on the transverse charts; the resulting bound is \(C\sqrt h\). This proves the first estimate in (1). There is no growing-time Egorov step.

**Leakage.** Exact eigenstate semiclassical measures are supported on their energy levels and invariant under the Hamiltonian flow of \(g\), by the eigen-equation and commutator identity. On either regular circle the normalized invariant density in \(p\) is proportional to \(|g_q|^{-1}\) and is uniformly bounded in the chosen near-edge band. For \(F_\tau^{\pm5}\) the \(q\) projection of the deformed graph has covering degree of absolute value 4756 and derivative at least \(4756/2\), for \(\epsilon\) sufficiently small. A slightly enlarged energy strip requires \(|q-1/2|\le C\sqrt{\epsilon}\); the total preimage measure over the sheets is \(O(\sqrt\epsilon)\). Majorize the exact spectral projection by a smooth cutoff of \(A_N\) in that enlarged band. Fixed-time Egorov, smooth functional calculus, and subsequential compactness of the regular eigenstate measures give both leakage estimates in (1) with any chosen \(\rho<1/3\), after choosing a sufficiently small fixed \(\epsilon\). The short-time estimates also hold uniformly in a sufficiently small fixed neighborhood of the literal coupling.

## 3. Fourfold transfers, exact counting and first-return renewal

The direct and crossed summands of \(Q\) are orthogonal after assigning duplicate diagonal labels only to the direct summand, so \(\operatorname{rank}Q=2d^2-d\). Write \(P_{ki}=|B_{ki}|^2\), \(p_0=(2K+1)\eta^2\). Same-pair short blocks are restrictions of \(P\otimes P\); switched entries are \(B_{ki}B_{lj}\bar B_{li}\bar B_{kj}\) or their conjugates. Their absolute values are bounded by the arithmetic mean of the two intensity matchings. Thus the whole short compression has norm \(\le2\rho^2\) by row and column sums. For the one-positive-leg near mask, same-pair blocks have norm \(\le p_0\). For a switched block use \(v_{kl}(i)=B_{ki}\bar B_{li}\) and \(\sum_{k,l}v_{kl}v_{kl}^*=I\), from unitarity. With the near mask on the left vector, its squared norm is at most \(\eta^2 p_0\); Cauchy--Schwarz and the frame for the right vector give block norm \(\le\eta\sqrt{p_0}\le p_0\). For switched squared entries use \(\eta^4D_{ki}P_{ki}P_{lj}\), where \(D\) is the near mask; summing gives \(\eta^4d^2 p_0\rho\). Same-pair blocks give the same Hilbert--Schmidt order. In total
\[
 \|S\|\le2p_0,\quad
 \|S\|_{\rm HS}\le C d\,\eta^2\sqrt{p_0\rho},\quad
 \|S\|_1\le C N^2\eta^2\sqrt{p_0}.
 \tag{4}
\]

On a prescribed paired grid, use the signed difference of the product of marked-allowed bridges and the product with their marks removed. Short complementary bridges have norm \(\le2\rho^2+2p_0<1\) eventually for \(K=o(N)\), and a long unchecked bridge is an exact compression of a unitary power. Telescope at the first mark, apply (4) and the remaining product's Hilbert--Schmidt bound \(\sqrt2 d\). There are at most \(L\) terms, giving (2). Moving the mark inside that fixed grid is part of the proof; moving the grid is not.

In the full space set \(R=V-S\). Each matrix entry has the prescribed mark or belongs to \(R\); the noncommutative telescope
\[
 V^L-R^L=\sum_{j=0}^{L-1}V^{L-1-j}S R^j
\]
counts one first marked edge with the preceding edges unmarked. There is no other condition or pairing checkpoint. Using \(\|R\|\le1+\|S\|\) and (4) gives (3) after normalization by \(N^4\).

For the equivalent literal first-\(Q\) renewal write \( V=\bigl(\begin{smallmatrix}A&B_1\\ C_1&D_1\end{smallmatrix}\bigr)\) on \(Q\oplus Q^\perp\),
\[
 F(z)=zA+z^2 B_1(I-zD_1)^{-1}C_1 .
\]
Its coefficients are first returns with all intermediate labels in the complement. Removing the mark changes only the coefficient \(zA\), to \(z(A-S)\). The determinant identity at \(z=0\) is
\[
 \sum_{m\ge1}{z^m\over m}\operatorname{Tr}\{V^m-(V-S)^m\}
 =\log\det(I-F(z)+zS)-\log\det(I-F(z)).
\]
It follows from Schur complementation; cycles avoiding \(Q\) cancel. Moreover \(\|F(z)\|\le |z|\) for \(|z|<1\): solve \(y=zC_1x+zD_1y\) and norm the equality \((F(z)x,y)=zV(x,y)\). The same contraction does not follow for the masked first-return series \(F-zS\).

Finally \(H(w)=N^{-4}\operatorname{Tr}(V+(w-1)S)^L\) is the exact signed mark-count polynomial (coefficient of \(w^j\) counts precisely \(j\) marks). At \(w=1\) all unmarked bridges in its derivatives are unitary. A trace-norm estimate for one tag and two Hilbert--Schmidt factors for two or more give
\[
 |H'(1)|=O(N^{-2}\sqrt{(K+1)/N}),\qquad
 |H^{(r)}(1)|/r!=O_r((K+1)^{r-1}N^{-3}),\quad r\ge2\ {\rm fixed}.
\]
In particular the first two are \(o(N^{-2})\) for \(K=o(N)\). These are signed coefficients; there is no Bonferroni inference at \(w=0\).

## 4. Nonnative obstruction for unrestricted-width near submasks

This comparison is not part of the native conclusion. Take odd \(n\), \(L=b^2\), and let \(G_0\) be the Hermitian flat Fourier matrix on \((\mathbb Z/b)^2\), with entries \(L^{-1/2}e_b(\omega(x,y))\) for the nondegenerate standard skew pairing. Thus \(G_0^2=I\). Take the reflection \(H_0=\bigl(\begin{smallmatrix}a&\sqrt{1-a^2}\\\sqrt{1-a^2}&-a\end{smallmatrix}\bigr)\), \(0<a<1/2\). Set \(\zeta=e^{2\pi i(L-1)/(2L)}\), replace eigenvalue \(-1\) of each factor by \(\zeta\), and use \(B_L=H_L\otimes G_L\) on \(2L\) coordinates and the identity on the remaining \(39L\); \(B_0\) denotes the unaltered reflections. Then \(B_L^L=I\) and \(\|B_L-B_0\|=O(L^{-1})\). Inside the \(L\) flag-zero labels \(I\), the short entries are \(O(N^{-1/2})\) and the row/column mass is \(|(H_L)_{00}|^2<1/3\) eventually.

For the fourfold tensors \(V_L,V_0\) choose a direct paired rectangular **submask**: both first-leg indices in a consecutive bin \(J\subset I\) of size \(r\), and both second-leg indices in \(I\). If \(Q_J\) is this endpoint projection, the mark is \(S_b=Q_JV_bQ_J\) for \(b=0,L\), contained in the width-\((r-1)\) near mark. At reflection \(V_0\) is a Hermitian involution, \(S_0=\gamma ww^*\) with \(w\) normalized uniform on these \(rL\) coordinates and \(\gamma=a^4r/L\). The negative eigenspace component of \(w\) has squared norm \((1-\gamma)/2\). Thus \(V_0-S_0\) has one eigenvalue at most \(-1-\gamma(1-\gamma)/2\), and all others in \([-1,1]\) by rank-one interlacing. Norm perturbation \(O(1/L)\) preserves one separated outlier for \(r\to\infty\), by normal spectral inclusion and Riesz rank; all other comparison eigenvalues have modulus \(\le1+C/L\). Hence for \(r=o(L)\), \(r\gg\log N\),
\[
 N^{-4}|\operatorname{Tr}\{V_L^L-(V_L-S_L)^L\}|
 \ge N^{-4}e^{c r}-O(1).
\]
This falsifies unconditional extension of the thin-width union based on the displayed norm, tensor and period data alone, **for near submasks**. It is not a counterexample for the literal kicked map, or a claim about the full near-band mask even in this comparison.
