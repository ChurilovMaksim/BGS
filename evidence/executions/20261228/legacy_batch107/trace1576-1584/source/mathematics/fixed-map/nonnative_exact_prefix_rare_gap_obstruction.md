# Rare-gap obstruction preserving the exact native short prefix and every fixed Abel energy

**Registry:** BGS-TRACE-1578.


**Status.** Nonnative comparison theorem whose starting spectrum is the literal native one; no claim that the comparison operator has native kick-cat form, nor that the actual discriminant grows. It demonstrates that raw discriminant control is strictly more sensitive than all fixed-width positive trace observables and the entire local weak law, even when the exact short scalar data are retained. The comparison can be constructed independently at every sufficiently large actual dimension. No priority claim.

## 1. Statement

Let the native fixed-coupling operator \(U_N=e^{iN10^{-80}A_N}M_N\), zero character \(N=41^n\), have its actual simple eigenvalues \(e^{i\theta_j}\) (FM-008). Write \(p_m=\operatorname{Tr}U_N^m\), \(q_m=p_m/N\). TRACE-651 gives constants \(b,c>0\) such that \(|q_m|\le CN^{-b}\) for \(1\le |m|\le\lfloor c\log N\rfloor\). Take \(q=\lfloor(c/3)\log N\rfloor\). Then there exist simple nonnative unitaries \(V_N\), diagonal in the same actual eigenbasis, with
\[
\begin{aligned}
\det V_N&=\det U_N,\qquad \operatorname{Tr}V_N^m=p_m\quad(1\le m\le q),\\
\|V_N-U_N\|&=O(N^{-1}),\qquad \|V_N-U_N\|_{2,N}=O(N^{-3/2}),\\
D(V_N)&\ge2N^3-O(N^2),
\end{aligned}
\tag{1}
\]
where \(D(V)=N\log N-\log|\operatorname{Disc}\det(zI-V)|\). The exponent \(N^3\) may instead be any prescribed larger positive sequence by choosing the frozen tiny gap accordingly. The two uniform-origin unfolded processes are asymptotically identical in their weak topology (hence same subsequential laws). For every fixed \(a>0\),
\[
\begin{aligned}
&\sum_{m\ge1}e^{-am/N}\left(|\operatorname{tr}_N V_N^m|^2-|q_m|^2\right)=O_a(q^{-1/2}),\\
&\frac1N\sum_{m\ge1}\frac{e^{-am/N}}m\left(|\operatorname{Tr}V_N^m|^2-|p_m|^2\right)=O_a(q^{-1/2}).
\end{aligned}
\tag{2}
\]
For every fixed bounded weight \(w\) of compact support on a positive clock band, the difference of the corresponding canonical statistics \(\sum_m w(m/N)|q_m|^2\) is \(O_w(q^{-1/2})\). The unweighted Abel/compact-band claim is uniform for all bounded diagonal spectral marks held fixed across clocks/eigenstates, even if they depend on N and on the entire original spectrum. Exact scalar prefix preservation is for ordinary traces only; no claim for changed geometry-dependent Palm marks or exact native folded return constraints.

In particular the new one-width logarithmic Abel quota of the robust DLR theorem (or simultaneous asymptotically equal energies at every fixed radial width) does not determine the raw discriminant. This comparison is genuinely near the actual spectrum, not a reconstruction from synthetic clocks. It modifies the exact generator, so it is not a counterexample to literal BGS or to a dynamic argument using extra native structure.

## 2. Exact prefix correction after collapsing one actual pair

Choose adjacent actual angles, with circular gap at most \(2\pi/N\), and choose open real lifts so this is a non-wrapping adjacent pair. Freeze both indices; move the second toward the first so that their positive angular difference equals \(\delta_N=e^{-N^3}\). This changes one angle by at most (C/N) and its chord gap is at most \(\delta_N\). Other labels initially unchanged. Define the real trace/determinant map on lifts
\[
F(\theta)=\left(\sum_j\theta_j,\,\left(\Re(p_m/m),\Im(p_m/m)\right)_{1\le m\le q}\right).
\]
Its first component is the real argument lift of the determinant; preserving it exactly preserves the determinant. The Jacobian columns on the unfrozen labels are
\[
J_j=(1,(-\sin m\theta_j,\cos m\theta_j)_{1\le m\le q})^T.
\]
The full-row Gram \(JJ^T\) before deletion has diagonal \(N,N/2,\ldots,N/2\) up to \(O(N^{1-b})\), and each off-diagonal \(O(N^{1-b})\), by the trigonometric product identities and the actual TRACE-651 prefix through (2q). Thus its operator difference from that diagonal matrix is \(O(q N^{1-b})=o(N)\) by the Schur row bound. Removing the two frozen columns costs operator norm \(O(q)\). The resulting unfrozen Gram is bounded below by \(c_1 N I\). Its right inverse
\[
R=J^T(JJ^T)^{-1}
\]
satisfies \(JR=I\), \(\|R\|_{2\to2}\le C/\sqrt N\), \(\|R\|_{2\to\infty}\le C\sqrt q/N\), since each column's Euclidean norm is \(O(\sqrt q)\). The forced deficit vector \(d=F(\theta^{\rm moved})-F(\theta)\) has norm \(O(\sqrt q/N)\) because each scalar row after division by m is 1-Lipschitz in the moved angle.

Seek an unfrozen correction \(h=Ry\) with real parameter \(y\in\mathbb R^{2q+1}\). The exact map difference on these independent labels is \(y+\mathcal Q(y)\), where each Hessian scalar entry for a trigonometric row is bounded by \(q\), and the first row is linear. Therefore
\[
\|\mathcal Q(y)\|_2\le Cq^{3/2}\|h\|_2^2\le C(q^{3/2}/N)\|y\|_2^2.
\]
The same mean-value estimate bounds the difference of two remainders by \(Cq^{3/2}/N\) times the sum of their parameter norms times their difference. On the radius \(C\sqrt q/N\) ball this is Lipschitz \(O(q^2/N^2)=o(1)\). Hence the fixed inverse contraction \(y=-d-\mathcal Q(y)\) has a solution preserving the exact determinant lift and all q complex moments. Moreover
\[
\|h\|_2=O(\sqrt q/N^{3/2}),\qquad \|h\|_\infty=O(q/N^2).\tag{3}
\]
These estimates use the literal short prefix as input and do not assume any microscopic native spacing lower bound.

If collisions with other labels have arisen, make a generic arbitrarily small further change on the same regular exact-data level of the unfrozen coordinates, preserving (3) and the frozen pair. Indeed throughout this tiny neighborhood the level map has full row rank, even after deleting one further unfrozen column (the Gram lower bound survives its \(O(q)\) loss and the small shifts). At a collision of two unfrozen labels modulo \(2\pi\), their Jacobian columns coincide, so the tangent vector that increases one and decreases the other splits their equality. At a collision between an unfrozen label and a fixed one, that unfrozen variable can vary with compensation using the remaining full-rank columns. In either case the equality locus has no interior on the local regular manifold. A finite union of these closed nowhere-dense loci is avoidable arbitrarily near the correction, by the local implicit-function theorem. The frozen two are distinct because \(\delta_N>0\). Only simplicity is claimed; arithmetic phase independence and all exact long traces are not imposed. The determinant and consecutive prefix remain exact as stated.

Use the original actual eigenvectors with the new phases to define \(V_N\). The moved label has angular displacement (O(1/N)), all unfrozen ones obey (3), giving the two matrix norms in (1). With one unordered pair chord at most \(e^{-N^3}\) and all others at most 2, the discriminant squared-Vandermonde product is at most \(e^{-2N^3}2^{N(N-1)-2}\), proving the large deficit in (1), regardless of other close gaps.

## 3. Preservation of the whole local weak law and smooth energy

For the common uniform spatial origin, the total absolute angular displacement is at most \(C\sqrt q/N\). For any compact Lipschitz test \(\phi\), unfold shifts \(t_j=N(\theta_j'-\theta_j)/(2\pi)\). By uniform translation and periodicity the expected absolute difference of the two linear statistics is at most
\[
\frac1N\sum_j\|\phi(\cdot+t_j)-\phi\|_{L^1(\mathbb R)}=O_\phi(\sqrt q/N).
\]
For nonnegative compact continuous \(\phi\) extend by uniform Lipschitz approximation, using exactly unit expected intensity in both laws. Laplace test differences vanish, so the two sequences have identical weak subsequential laws. No higher count UI asserted from this coupling alone.

Let \(h_j\) be the unfrozen correction, set it to zero on the two frozen labels, and include the arbitrarily tiny final change in it. Then \(s_h^2=N^{-1}\sum_jh_j^2=O(q/N^4)\). TRACE-1558 gives, uniformly over consecutive M-clock intervals J and bounded spectral marks \(G_j\),
\[
\sum_{m\in J}|P_m^G|^2\le C\lceil M/q\rceil s_G^2,\quad
P_m^G=N^{-1}\sum_jG_j e^{im\theta_j},\quad s_G^2=N^{-1}\sum_j|G_j|^2.
\tag{4}
\]
For unchanged marks \(|G_j|\le1\), the unfrozen normalized marked trace change is \(imP_m^{hG}\) plus remainder at most \(C m^2 q/N^4\) by the real exponential Taylor inequality. The moved single label contributes at most \(C\min(m/N^2,1/N)\). For a block of length N starting at jN, (4) applied to hG bounds its linear contribution squared block sum by \(C(j+1)^2/N\). Taylor remainder squared block sum is \(C(j+1)^4 q^2/N^3\), and moved label contributes \(C/N\). For exponential weight \(e^{-am/N}\), summing with geometric tails yields squared norm \(O_a(1/N)\) for the trace error on all positive clocks. The original marked energy is \(O_a(N/q)\) by (4). The weighted square difference is thus \(O_a(q^{-1/2})\) by Cauchy–Schwarz. This holds equally for compact supported bounded weights, controlling absolute magnitudes or nonnegative weights first and then differences. It proves the first line of (2) and the canonical-band assertion.

For the log-weighted ordinary energy, the exact prefix makes all terms \(m\le q\) identical. Decompose the rest into dyadic blocks \(M<m\le2M\), \(M\ge q\). The original log-weighted squared norm on each block is \(\le CN/q\) before the exponential factor, by (4) with unmarked \(G=1\) and the weight \(N/m\) on normalized trace squares. The moved label, the linear correction and the Taylor remainder have log-weighted squared difference on that block at most
\[
C\left(\frac{M^2}{N^3}+\frac{q^2 M^4}{N^7}\right),
\]
using the same calculation with length \(M\), for \(M\ge q\). Including exponential \(e^{-a M/N}\), the square-root product cross estimate over dyadic blocks is summable: for \(M\le N\) it is bounded by \(C(M/N)/\sqrt q\) plus the smaller second term, and for \(M>N\) the same polynomial factors are geometrically suppressed. Sum gives \(O_a(q^{-1/2})\) uniformly even if the original log-Abel energy itself diverges. The squared error alone sums to \(O_a(N^{-1}+q^2N^{-3})\). This proves the second line of (2), not merely continuity assuming a bounded original energy.

## 4. Relation to prior constructions

Related repo prior scope: TRACE-1219 and TRACE-632 construct exact-prefix conditioned separated or clustered comparison spectra; TRACE-1089 concerns exact Pell folds; TRACE-1416 and weak_moment_high_band_nonimplication_comparators give microscopic perturbation examples with approximate short traces. The new comparison specifically starts from the actual spectrum, preserves the exact longer TRACE-651 prefix by a tiny correction, and preserves every fixed smooth Abel/band energy additively while making the raw discriminant arbitrarily large. This is a scoped integration of prior finite-moment correction and marked Bessel tools, not a claim of absolute originality.

## 5. Finite control

Independent nonnative fixture N=127,q=4, angles 2pi*j/N plus independent uniform [-.1,.1]/N offsets, seed 20261227, frozen nearest pair moved to 1e-10 angular gap. Exact-prefix Newton correction in the fixed right-inverse parametrization gave maximum absolute row residual 5.68e-14, least deleted Gram eigenvalue/N .4354840, unfrozen max change .00388555, final frozen gap 1.00000008e-10. The log-Abel energies at a=.2,1,2 before deformation 1.708072995,.458962310,.145662847 and after 1.764242907,.489927777,.166139732. Finite differences are not claimed to demonstrate the asymptotic rate; the proof above is analytical. This fixture uses no actual huge native matrix computation and double precision cannot represent e^{-N^3}; the mathematical construction imposes that tiny gap exactly.
