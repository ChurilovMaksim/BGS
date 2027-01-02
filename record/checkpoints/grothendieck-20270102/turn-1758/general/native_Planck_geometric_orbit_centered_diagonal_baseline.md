# Actual same-geometric-orbit Planck optical energy and centered diagonal baseline

**Scope.** Keep literal physical \(F,U_N,\tau=10^{-80}\), the actual full signed rooted half-density \(\beta_m(y)\), and the actual corrected Planck coherent terminal mark of c089dbcc and 9f53eb51. For fixed \(0<A<B<\infty\), uniformly \(AN\le m\le BN\), write \(y\sim z\) when the two period-\(m\) rooted points belong to the same true geometric orbit. Count pairs of distinct root labels once (including any diagonal and proper period repetitions in the original root family). Let \(O_N^{corr}(y,z)\) be the complete exact corrected coherent center overlap of 9f53eb51 (3). Then the actual same-geometric-orbit subtotal obeys
\[
 \boxed{
 \sum_{y\sim z}\beta_m(y)\overline{\beta_m(z)}O_N^{corr}(y,z)
       =\frac1N+\frac{m-1}{N^2}+o(N^{-1}).
 }\tag{1}
\]
For the centered coherent field (subtract its zeroth Fourier coefficient), replace \(O_N^{corr}\) by \(O_N^{corr}-N^{-2}\). The complete same-geometric subtotal is then
\[
 \boxed{
 \sum_{y\sim z}\beta_m(y)\overline{\beta_m(z)}
      \bigl(O_N^{corr}(y,z)-N^{-2}\bigr)
       =\frac1N+o(N^{-1}).
 }\tag{2}
\]
This differs from simply counting the ordinary diagonal. It evaluates all cyclic root rotations of every actual geometric orbit. The centered value is exactly the leading unitary Haar-conjugation/CUE centered Planck reference, including clocks beyond \(N\). The signed **distinct-geometric-orbit** subtotal is not estimated here and cannot be dropped. No canonical scalar \(J_2\) or BGS universality conclusion follows.

Inputs: the verified true Planck mark and overlap c089dbcc, 9f53eb51; the full translated-root Weyl sewing theorem's exact coarea density \(D_d(v)\) and uniform bound, and weighted_periodic_equidistribution.md's actual Gibbs and stability-weighted equidistribution, including its authenticated Parry–Pollicott source contract and exponentially small coding-boundary correction. We use its uniform Hölder-space Ruelle spectral gap at the underlying positive mixing potential to derive a two-window periodic version explicitly below, not a phase-independence hypothesis.

## 1. The periodic Gibbs two-window estimate for polynomially localized symbols

Let \(\nu_m=\sum_{F^m y=y}|\det(I-DF^m(y))|^{-1}\delta_y\). For every fixed \(D_0,J>0\), there exists \(C_0=C_0(D_0,J)\) such that for every joint physical function \(f_N(x,z)\) of bounded sup and fixed Lipschitz norm \(O(N^{D_0})\), one has uniformly \(m\in[AN,BN]\) and
\[
 C_0\log N\le d\le m-C_0\log N:
 \quad
 \left|\int f_N(y,F^d y)d\nu_m(y)-\iint f_N(x,z)\,dx\,dz\right|
       \le C_{D_0,J}N^{-J}.
\tag{3}
\]
The following finite-memory argument supplies the needed cyclic two-date version of the established one-point periodic theorem.

Use the actual fixed primitive Markov coding \(\pi:\Sigma\to\mathbb T^2\) and unstable Hölder potential \(f=-\log J^u\circ\pi\), pressure zero, equilibrium pushforward area. Pass to its future Hölder representative by the bounded linear cohomology construction in weighted_periodic_equidistribution §3; on actual periodic sequences the weights are unchanged exactly. Let \(\theta_0<1\) characterize its exponential variation. Choose a weaker symbolic Hölder parameter \(\theta_1\in(\theta_0,1)\). Approximate the future potential by its value at a fixed representative continuation of each admissible length-\((v+1)\) prefix: the resulting \(f_v\) depends on \(v+1\) coordinates, \(\|f_v-f\|_\infty=O(\theta_0^v)\), and \(\|f_v-f\|_{\theta_1}\le C \vartheta^v\) for some \(\vartheta<1\). The latter follows by splitting shared-prefix lengths \(k<v\) (sup error \(O(\theta_0^v)\)) and \(k\ge v\) (the original variation); divide by \(\theta_1^k\). Subtract \(P(f_v)=O(\theta_0^v)\) to normalize pressure. On every periodic word of length \(m\), the multiplicative difference between original and approximating positive weights is \(e^{O(m\theta_0^v)}=1+O(m\theta_0^v)\) when the argument tends to zero; weighted total mass stays bounded by the prior periodic theorem.

The positive normalized transfer at \(f_v\) leaves the functions of the first \(v\) symbols invariant. Its positive Perron eigenfunction is in that finite memory subspace (the positive finite matrix eigenfunction also solves the full transfer eigenproblem, and the full leading eigenfunction is simple). The positive conjugation by that eigenfunction normalizes the transfer to a stochastic matrix \(P_v\), indexed by admissible length-\(v\) states. All cyclic products of its entries are exactly the pressure-normalized periodic weights, as the Perron eigenfunction factors telescope. Orienting the matrix as the backward transfer orders the two reading times oppositely, which merely swaps the two arbitrary positive separations below. Denote by \(\pi_v\) its invariant state probability.

The established mixing Ruelle theorem and simple isolated leading eigenprojection at the future potential give uniformly over this convergent Hölder perturbation the estimate
\(\|P_v^n g-\pi_v(g)\|_\infty\le C q^n\|g\|_{\theta_1}\), \(q<1\), by restriction of the normalized Ruelle action. Indeed the uniform operator bound, leading spectral projection and residual spectral-radius \(<1\) follow on a sufficiently small Hölder perturbation neighborhood by the resolvent contour bound; the positive normalizing eigenfunctions converge in that space and their inverse norms are uniformly bounded. This is the same ordinary Hölder-space spectral-gap input used in the authenticated finite-memory trace approximation of weighted_periodic_equidistribution §3. Every function on the finite states of sup at most one has symbolic Hölder norm at most \(C\theta_1^{-v}\). By finite \(l^\infty/l^1\) duality,
\[
 \sup_i\sum_j|P_v^n(i,j)-\pi_v(j)|\le C q^n\theta_1^{-v}.
\tag{4}
\]
The number of states is at most \(k^v\), where \(k\) is the fixed alphabet size.

Use the Hölder coding property: agreement on \([-L,L]\) makes physical positions differ by at most \(C b^L\), \(b<1\). For \(L=C_1\log N\), a representative position for every admissible local word gives an approximation \(g_N\) to \(f_N\) as a function of two local words, with uniform error \(C N^{D_0} b^L\). Choose \(C_1\) large enough for \(O(N^{-J-2})\). Reindex each word by the common shift \(-L\), so both reading functions are on future blocks of length \(2L+1\). Choose \(v=C_2\log N\) larger than \(2L+1\) and enough to make \(m\theta_0^v\), and the equilibrium perturbation error \(C\vartheta^v\theta_1^{-2L-2}\), \(O(N^{-J-2})\). The latter bound follows from continuity of the normalized leading invariant functional in the same Ruelle Hölder space; for finite-cylinder observations of sup bounded the norm of the shifted state test is \(O(\theta_1^{-2L-2})\). For the two-state joint function apply this marginal comparison one variable at a time, keeping the other fixed; its bound is uniform.

Under the normalized finite memory cyclic matrix weight, the marked periodic sum of the joint observation is exactly
\[
 \sum_{i,j} g_N(i,j) P_v^d(i,j)P_v^{m-d}(j,i)
\]
(possibly with the indices or separations exchanged under backward orientation). It counts each labeled periodic sequence once. By (4), its difference from \(\sum_{i,j}g_N(i,j)\pi_v(i)\pi_v(j)\) is at most
\[
 C\|g_N\|_\infty (k^v+1)\theta_1^{-v}q^{\min(d,m-d)}.
\]
To see this directly, replace the first transition by its invariant row using the total variation bound rowwise and bound the other transition by 1; replace the second with the other row bound weighted by the first invariant probability. Choose \(C_0\) after \(C_2\) so this is \(O(N^{-J-2})\). Thus the finite cyclic Gibbs sum is indistinguishable from the product of true area expectations at the required polynomial accuracy. Finally the exponentially small weighted geometric/symbolic boundary correction in weighted_periodic_equidistribution §5 applies to **any bounded** observation, here \(f_N(y,F^d y)\), and the conversion from unstable-Jacobian weight to exact stability determinant in §7 costs another exponentially small bounded-observation error. This proves (3). No mixing assertion for a secondary coding or a phase-weighted complex transfer is used.

## 2. Positive Planck encounter sum along a single long orbit

Define \(G_N(x,z)=\sum_{\ell\in\mathbb Z^2}e^{-\pi N|x-z-\ell|^2}\). For any fixed \(c>0\) the analogous Gaussian with coefficient \(cN\) is uniformly bounded with Lipschitz norm \(O(\sqrt N)\), and its product area integral is exactly \(1/(cN)\) when exponent is \(-\pi cN|\cdot|^2\). Thus for the middle cyclic times \(C_0\log N\le d\le m-C_0\log N\), (3) gives
\[
 \int G_N(y,F^d y)d\nu_m(y)=1/N+O(N^{-J}),
\tag{4}
\]
and the same upper \(O(1/N)\) for any fixed-width broadened Gaussian.

For the remaining nonzero shifts near 0 or \(m\), use the exact translated fibre coarea density of native_full_translated_root_weyl_sewing.md: for each \(d\ge1\),
\[
 D_d(v)=\sum_{F^d x-x=v}|\det(DF^d(x)-I)|^{-1},\qquad \sup_{d,v}D_d(v)<\infty.
\]
In that source the covering, cyclic Green \(l^1\) derivative, uniform log-Lipschitz density and boundedness are already proved for the literal map. By change of variables, for every \(d\ge1\), the area mean of \(G_N(x,F^d x)\) is at most \(C/N\). For \(d\le C_0\log N\) its physical Hölder norm is polynomial in \(N\) because \(F\) is a fixed smooth diffeomorphism and \(\|\nabla F^d\|\le e^{C d}\). The ordinary periodic theorem (T) then gives
\[
 \int G_N(y,F^d y)d\nu_m(y)\le C/N+O(e^{-cm}N^{C'}).
\]
For \(m-d\le C_0\log N\) use cyclic invariance of \(\nu_m\) and symmetry of the Gaussian to reduce to the same case \(m-d\ge1\). Thus the uniform upper \(O(1/N)\) holds at **every nonzero** cyclic offset, including all broadened Gaussians. Summing (4) and the \(O(\log N)\) exceptional offsets yields
\[
 \sum_{d=1}^{m-1}\int G_N(y,F^d y)d\nu_m(y)
       =(m-1)/N+o(1),
\tag{5}
\]
uniform proportional \(m\), choosing \(J>2\). This is a genuine two-date positive periodic orbital encounter law, not a generic independent-root model. Same-coordinate \(d=0\) is separate.

## 3. Exact signed overlap, cyclic phases and imprimitive error

The actual ordinary Planck leading overlap of 9f53eb51 is
\[
 O_N(y,z)=N^{-1}(\det B)^{-1/2}
      \sum_{\ell} e^{-\pi N(y-z-\ell)^T B^{-1}(y-z-\ell)},
 \quad B=I+i(Q_y-Q_z).
\]
The actual \(Q\) is uniformly bounded Lipschitz. For each lift \(v=y-z-\ell\), \(\|Q_y-Q_z\|\le C|v|\). The real part of \(B^{-1}\) and the entire convex segment from \(I\) to \(B^{-1}\) have uniformly positive definite real part, and \(|(\det B)^{-1/2}-1|\le C|v|\). By integral differentiation of the quadratic exponential along that segment,
\[
 |O_N(y,z)-N^{-1}G_N(y,z)|
 \le C N^{-3/2}\sum_{\ell}(1+|\sqrt N v|^3)e^{-cN|v|^2}.
\]
Absorb the fixed polynomials into a broader periodized Gaussian \(\widetilde G_N\). The same bound holds for \(O_N^{corr}-N^{-1}G_N\) because every finite differential correction in 9f53eb51 (3) has at least one factor \(N^{-1/2}\), bounded coefficient, and a fixed polynomial relative Gaussian bound. Thus
\[
 |O_N^{corr}-N^{-1}G_N|\le C N^{-3/2}\widetilde G_N.
\tag{6}
\]
This is used **only on same-orbit weights**, where the absolute mass can be bounded; no replacement on the full exponential unsigned two-root family follows. At exact equality \(y=z\), the parity refinement of 9f53eb51 gives \(O_N^{corr}=1/N+O(N^{-2})\).

The exact rooted scalar \(\beta_m(y)\) is cyclically invariant on a geometric orbit: its prequantum scalar holonomy is the same cyclic closed product, the stability determinant is conjugacy-invariant under shifts, and the literal finite scalar feedback product is unchanged by cyclic rotation of the unique cyclic packet graph. Equivalently use the exact ordinary \(k=0\) root weight in native_full_translated_root_weyl_sewing.md: each cyclic vertical/feedback scalar factor is evaluated on the same unique periodic graph, so changing the time zero only rotates the product and preserves the determinant denominator. In the Planck corrected convention the positive squared amplitude is the stability weight (or differs by uniform relative \(O(m/N^2)+O(e^{-cm})\) as in the actual positive weight comparison used in e6254c3e). We need only this weaker comparison. Consequently for every shift \(d\), the exact signed product \(\beta_m(y)\overline{\beta_m(F^d y)}=|\beta_m(y)|^2\), and replacing its positive weight by \(\nu_m\) incurs relative \(O_B(N^{-1})\) on the absolute same-orbit sums controlled by (5)–(6).

Count primitive roots by summing \(d=0,\ldots,m-1\); each same-geometric ordered pair occurs once. For proper-period roots, this count duplicates some pairs, but their total squared weight is exponentially small. Indeed for any proper divisor \(p\mid m\), \(p\le m/2\), the unstable multiplier of a \(p\)-periodic root and its \(m/p\)-fold repeat gives
\[
 |\det(I-DF^m(y))|^{-1}
 \le C e^{-c(m-p)}|\det(I-DF^p(y))|^{-1}
\]
by uniform hyperbolicity and the exact repeated eigenvalue formula. Sum over \(\mathrm{Fix}F^p\), whose total stability weight is uniformly bounded, then over the at most \(m\) proper divisors. This controls all proper-root multiplicities, even overcounted by \(m\), exponentially. The same holds for the actual squared amplitudes by the positive comparison above.

Using (5)–(6) and \(\int d\nu_m=1+O(e^{-cm})\), the \(d=0\) part contributes \(1/N+O(N^{-2})\). The remaining cyclic shifts have leading value \(N^{-1}[(m-1)/N+o(1)]\). The absolute error of (6) on these shifts is
\(C N^{-3/2}\sum_{d=1}^{m-1}\int\widetilde G_N(y,F^d y)d\nu_m=O(N^{-3/2})\)
by the uniform \(O(1/N)\) bound in §2. Weight comparison costs \(O(N^{-2})\) on the total \(O(1/N)\) scale. Hence (1).

Subtracting the exact zeroth overlap \(N^{-2}\) (9f53eb51 §4) costs
\(N^{-2}\sum_{y\sim z}\beta_m(y)\overline{\beta_m(z)}
=N^{-2}[m\sum_y|\beta_m(y)|^2+O(e^{-cm}\operatorname{poly}(m))]=m/N^2+o(1/N)\)
by primitive count and the weighted total mass asymptotic. The centered same-geometric value is therefore (2).

The calculation gives the correct centered baseline but no information on the remaining complete signed distinct-geometric pairs. In particular for \(m>N\) its uncentered counterpart \(1/N+m/N^2\) is larger than the CUE uncentered plateau, so a nonzero distinct-orbit contribution is required. The exact negative modes e6254c3e concern the ordinary root Gram; (1)–(2) resolve the corresponding scalar center-averaged **geometric** reorganization only, not its full operator spectrum.
