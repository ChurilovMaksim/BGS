# Exponential compensation at fixed port occupation in physical time

**BGS-TRACE-850.** Let \(U=U_N\) be the original zero-character quantization
at fixed \(\tau=10^{-80}\) on \(N=41^n\). Use the three-strip aperture \(Q\)
of [TRACE-849](physical_native_port_clock_diagonal_and_reversal.md),
and write \(P=I-Q\), \(d=\mathrm{rank}(P)\), \(K=QUQ|_Q\), and
\[
 \Phi(z)=zPUP+z^2PUQ(I-zK)^{-1}QUP=\sum_{j\ge1}z^j A_j.
\]
Use the canonical squared tent \(w(t)=16(1-4|t-3/2|)_+^2\) and band
normalization \(N^{-2}\sum_m w(m/N)\).

**Theorem.** In the physical-clock Schur expansion of the literal \(U\),
the coherent same-port-occupation energy \(H_N\) is \(O(1)\). Its positive
equal-directed-edge subfamily has \(G_N\ge\exp(cN)\) for some \(c>0\). Thus
the signed unequal-directed-edge terms inside the same occupation sector
sum to \(-G_N+O(1)\). The positive lower bound still holds after removing
rotations and their reversed copies. This concerns the expansion **after**
summing hidden histories coherently. Neither the limit of \(H_N\) nor the
order-one distinct-occupation interference is evaluated. In addition, the
auxiliary phase ensemble has exponential tails for bounded microscopic
arc counts and a fixed-order near-Minami bound on shorter arcs.

## 1. Physical clocks and exact edge classes

TRACE-849 §§1–3 gives the uncut bounds \(\max|A_j|\le C N^{-1/2}\rho^j\),
\(|\mathrm{Tr} K^m|\le C\rho^m\) and \(\|K^m\|\le C\sqrt N\rho^m\)
for \(\rho<1\). On the unit circle \(\Phi\) is unitary,
\(M_\theta=|\Phi(e^{i\theta})|^2\) is bistochastic with entries \(O(1/d)\),
and \(\|M_\theta-J_d\|<1/2\) uniformly for large \(N\).
For the gap, the cut version in §2 transfers back to \(U\):
use the FM-007 telescope through \(C_0\log N\) coefficients and the open
tails of §2 on both returns, then compress the tensor product to the diagonal
coordinate subspace to transfer intensities. TRACE-849 (7)–(8) applies to
this literal return, with the annulus and delay trace \(N+O(1)\) of the
same proof. No Schur-word identity between the cut and uncut maps is needed.

For a rooted port word \(C=(x_0,\dots,x_{k-1})\) put \(x_k=x_0\),
\(f_C(z)=\prod_i\Phi(z)_{x_i,x_{i+1}}\), and \(a_C(m)=[z^m]f_C(z)\).
Schur determinant expansion and logarithmic coefficients give
\[
 T_m=\mathrm{Tr}U^m-\mathrm{Tr}K^m
     =\sum_{k=1}^m\frac{m}{k}\sum_C a_C(m).
\]
Let \(r(C)\) be the port-visit vector, \(\nu(C)\) the directed-edge counts,
and \(c_\nu\) the rooted word multiplicity of edge type \(\nu\). Define
\[
 H_m=\sum_r\left|\frac{m}{|r|}\sum_{r(C)=r}a_C(m)\right|^2,\qquad
 G_m=\sum_{k=1}^m(m/k)^2\sum_C c_{\nu(C)}|a_C(m)|^2 .
\]
In each \(r\)-sum only words with \(k=|r|\) enter. Equal edges determine
occupation and give identical analytic products \(f_C\); hence \(G_m\) is
exactly the equal-edge subset of the expanded \(H_m\). The signed
unequal-edge same-occupation sum is \(H_m-G_m\). The subscript \(N\) on
\(H_N,G_N\) in the theorem denotes their normalized band averages.

Fix \(k=\lfloor3d/2\rfloor\) and use the law on \((m,C)\) proportional
to \(|a_C(m)|^2\). Its normalizer \(Z_k=\int\mathrm{Tr}M_\theta^k\,d\theta/(2\pi)
=1+O(d2^{-k})\). By Parseval the word marginal is exactly the mixture
of the closed-loop laws of \(M_\theta\), with density
\(\mathrm{Tr}M_\theta^k/Z_k\) against angular Haar. This is an identity
about a positive marginal, not a phase average of the full trace.
The rooted BEST count of [TRACE-088](../trace-bridge/equal_edge_occupation.md) is
\[
 c_\nu=k t_\nu\,\frac{\prod_{r_v>0}(r_v-1)!}{\prod_{ab}\nu_{ab}!}.
\]
In the labelled directed multigraph the last-exit order count starting at
\(a\) is \(r_a t_a\prod_{r_v>0}(r_v-1)!\); the tree cofactor
\(t_a=t_\nu\ge1\) is root-independent by Eulerian balance. Divide by the
number of labellings of each coordinate word, then sum over \(a\).
This also counts periodic words, without a free rotation assumption.
By the factorial bounds of TRACE-088,
\[
 c_\nu\ge k\,2^X,\qquad X=k-2d+2V_0+V_1-C_{\rm edge}\le k,
\]
where \(V_j\) counts vertices visited \(j\) times and \(C_{\rm edge}\)
counts unordered repeated-edge pairs. The TRACE-088 closed-loop estimates
give \(\mathbf E_\theta X=d h(3/2)+o(d)\), uniformly in \(\theta\), with
\(h(t)=t-2+(t+2)e^{-t}\), \(h(3/2)>0\). They use the uniform entry and
mixing bounds, not common entries: the single-vertex occupancy probabilities
tend to their Poisson values and the edge-repeat expectation stays bounded.

TRACE-849 (7)–(8) gives the physical-date mean \(kN/d+O(1)\) and variance
\(O(k)\). The event \(E=\{|m/N-3/2|\le1/8\}\) thus loses \(O(N^{-1})\)
probability. Because \(X\le k\), deleting its complement costs at most
\(k\Pr(E^c)=O(1)\) from the lower bound on \(\mathbf E[X\mathbf1_E]\);
no lower bound for \(X\) on the discarded part is required.
Conditional Jensen, \(m/k\asymp1\) and \(w\) bounded below on \(E\) then
give \(G_N\ge e^{cN}\) for some \(c>0\), absorbing the polynomial
normalization. In the equal-edge subset, rotations and reversed copies
cost \(O(1)\) together: each has at most the ordinary cyclic rotation
multiplicity per word, all equal-edge contributions are positive, and
the positive rotation aggregate is bounded by TRACE-849.

## 2. Partial-port spectral averaging

For auxiliary independent Haar port phases \(D\), put \(U_D=(D\oplus I)U\).
The hidden block stays \(K\) and its return is \(D\Phi\). Each \(f_C\)
acquires the occupation monomial \(D^{r(C)}\), so finite Fourier Parseval gives
\[
 H_m=\mathbf E_D|\mathrm{Tr} U_D^m-\mathrm{Tr}K^m|^2 .
\]
This exactly isolates a sector of the original expansion. No typicality at
the physical value \(D=I\) is assumed.

For a normalized eigenstate \(\psi_i\) of \(U_D\), let
\(\mu_i=\|P\psi_i\|^2\), \(g_i=1/\mu_i\). There are no zero port masses
because \(K\) has spectral radius below one. Set \(C_0=QUP\),
\(R(z)=(I-zK)^{-1}\). At the inverse eigenphase \(z=e^{it}\), the hidden
component is \(zR(z)C_0P\psi_i\). The boundary delay matrix is
\[
 \Gamma(z)=\Phi(z)^*z\Phi'(z)=I+C_0^*R(z)^*R(z)C_0.
\]
For the identity, the unitary block realization yields
\(I-\Phi(z)^*\Phi(z)=(1-|z|^2)(I+|z|^2 C_0^*R(z)^*R(z)C_0)\);
take the radial derivative at the boundary, where
\(\Phi^*z\Phi'\) is Hermitian. Thus for the normalized port eigenvector
\(u_i=P\psi_i/\sqrt{\mu_i}\), one has \(g_i=\langle u_i,\Gamma u_i\rangle\).
The entry bounds on \(A_j\) give each column of \(z\Phi'(z)\) bounded
Euclidean norm uniformly, so \(\mathrm{Tr}\Gamma(z)^2\le C d\).

Fix relative port phases and average their common phase \(\delta\).
The branches of the eigenphases of \(D\Phi(e^{it})\) have slopes
\(\ell_j(t)=\langle u_j,\Gamma(e^{it})u_j\rangle\ge1\); the root condition
adds \(\delta\) to each phase, and the eigenphase of \(U_D\) is \(-t\).
Take a local Hermitian logarithm with a branch cut outside the local
spectrum. Its ordered eigenvalues are locally Lipschitz by the min-max
principle. First-order compression to each repeated eigenspace gives the
multiset of derivatives wherever the ordered branches are differentiable:
the separated complementary block contributes only a quadratic error by
Schur elimination. On the eigenspace the derivative of the logarithm is
the compression of \(\Gamma\), by differentiating its exponential.
Consequently the branches have slope at least one almost everywhere
and the ordinary one-dimensional change of variables applies, counting
multiplicity. The corresponding lifted vectors are orthogonal because
their Gram matrix is exactly the compression of \(\Gamma\).
For any circular arc \(I\) of length \(|I|\) in radians and
\(n=\#\{\lambda_i\in I\}\), put \(B_I=\sum_{i\in I}g_i\). The derivative
Jacobian is \(\ell_j\), while \(g_i\) at that root is another \(\ell_j\).
Hence
\[
 \mathbf E_D B_I \le \frac{1}{2\pi}\int_{-I}\mathrm{Tr}\Gamma(e^{it})^2\,dt
 \le C N |I|.
\]
Branches and arcs crossing the angle seam are handled using local real
lifts; all endpoints have zero average spectral mass by the same flow.

For each port \(x\), resample just its phase independently, and call
the new arc count \(n'_x\). Rank-one unitary interlacing gives
\(|n-n'_x|\le1\) for any half-open arc. Indeed on the cyclic subspace of
\(x\), the rank-one determinant lemma gives the level sets of the circle
cotangent sum with positive spectral weights. It is strictly decreasing
from positive to negative infinity in each consecutive gap, including the
wrapping gap. Thus the active eigenvalues alternate, and the unaffected
spectral multiplicities cancel from the count difference.
The conditional mean of \(\langle x,\mathbf1_I(U_D)x\rangle\) over
the original \(x\)-phase is exactly \(|I|/(2\pi)\): for positive Fourier
index \(m\), every term of \((U_D^m)_{xx}\) has a factor \(D_x\)
and no constant term; negative indices are conjugates.

Set \(S_I=\sum_{i\in I}\mu_i\), \(s=N|I|\), \(Y=\mathbf E n^2\), and
\(b(n)=(n-1)_+(n-2)_+\). Interlacing gives
\(b(n)\le n'_x(n'_x-1)\) whenever \(n\ge3\), and trivially otherwise.
The new count is conditionally independent of the old \(x\)-phase.
Sum the one-site averages to get
\(\mathbf E[b(n)S_I]\le d|I|Y/(2\pi)\).
For \(n\ge3\), \(n^2\le S_IB_I\) by Cauchy, and
\(b(n)\ge2n^2/9\); hence \(n^2\le(3/\sqrt2)\sqrt{b(n)S_IB_I}\).
Including \(n<3\) and applying Cauchy in the phase measure,
\[
 Y\le4+C s\sqrt{Y},\qquad \mathbf E\,n^2\le C(1+s^2).
\]
No full-coordinate phase randomization or ensemble universality is used.

Partition the unfolded circle of length \(N\) into unit bins with
counts \(b_j\). The last estimate gives \(\mathbf E\sum_j b_j^2=O(N)\).
For any lifted integer bin offset \(h\) the ordered pair count is at most
\(\sum_j b_j^2\) by Cauchy. By Poisson summation the spatial kernel for
the canonical band is \(K_0(u)\cos(3\pi u)\) and its \(N\)-periodization,
with \(K_0=\widehat{16(1-4|\cdot|)_+^2}\); see
[TRACE-683](physical_native_plateau_unsigned_barrier.md). For the lifted
separation \(u\) at bin offset \(h\) its magnitude is \(O((1+h^2)^{-1})\).
After the factor \(1/N\), summation in \(h\) bounds the averaged band by
\(O(1)\). The subtracted hidden trace changes this band by \(o(1)\) uniformly
in \(D\), using \(|\mathrm{Tr} U_D^m|\le N\) and exponential decay of
\(\mathrm{Tr}K^m\) for \(m\asymp N\). This proves \(H_N=O(1)\).
Nonnegativity of the full band also gives a uniform lower bound \(-C\)
for the signed distinct-occupation subtotal, not its order-one limit.

## 3. All fixed annealed local moments

There is an exponential annealed count tail and a near-Minami bound
at shorter arcs. Write \(R=(I-zK)^{-1}\), \(|z|=1\). Block unitarity
gives \(C_0C_0^*=I_Q-KK^*\), and direct multiplication gives
\[
 RC_0C_0^*R^*=R+R^*-I_Q .
\]
Thus the nonzero singular values of \(\Gamma-I_P=C_0^*R^*RC_0\)
are exactly those of \(R+R^*-I_Q\). For all integers \(p\ge2\) the
Schatten norm estimate \(\|K^j\|_p\le C N^{1/p}\rho^{2j/p}\)
follows from \(\|K^j\|\le1\) and
\(\|K^j\|_F\le C\sqrt N\rho^j\), the latter from the fixed-end entry
bound of TRACE-849 §1. Summing the resolvent series gives
\(\|\Gamma(z)\|_p\le C p\,N^{1/p}\) with \(C\) independent of \(p,N,z\).
In particular \(\mathrm{Tr}\Gamma(z)^p\le (Cp)^p N\).

Common-phase integration with the same Jacobian now yields both
\(\mathbf E n\le Cs\) and
\(\mathbf E\sum_{i\in I}\mu_i^{-(p-1)}\le (Cp)^p s\). Single-site
resampling similarly yields
\[
 \mathbf E\sum_{i\in I}\mu_i(n-1)^p
     \le \frac{d|I|}{2\pi}\mathbf E n^p.
\]
Only terms with \(n\ge1\) enter on the left. Hölder on the combined
probability and counting space gives
\[
 \mathbf E[n(n-1)^{p-1}]
 \le \left(\mathbf E\sum_{i\in I}\mu_i(n-1)^p\right)^{(p-1)/p}
      \left(\mathbf E\sum_{i\in I}\mu_i^{-(p-1)}\right)^{1/p}
 \le C p s\,(\mathbf E n^p)^{(p-1)/p}.
\]
Put \(X=\|n\|_{L^p}\) and \(A=(Cs)^{1/p}\). Since
\(n=(n-1)_++\mathbf1_{\{n\ge1\}}\), we have
\(X\le A+\|(n-1)_+\|_{L^p}\), and the \(p\)th power of the latter
norm is bounded by the preceding Hölder estimate. If \(X\ge2p A\),
then \((X-A)^p\ge X^p/2\), so \(X\le 2Cps\); otherwise \(X<2p A\).
As a result
\[
 \mathbf E n^p\le(Cp)^p(s+s^p).
\]
Optimizing the integer order gives \(\Pr(n\ge u)\le C s e^{-cu}\)
for \(0<s\le1\), and exponential decay with constants depending on a
bound for \(s\) for \(s>1\).

Write \((n)_r\) for the falling factorial. For \(0<s\le1\), common-phase
integration and the delay moments just proved imply
\(\mathbf E\sum_{i\in I}\mathbf1_{\{g_i>L\}}\le C s e^{-cL}\),
by optimizing the Markov moment order. Split
\(\mathbf E(n)_r=\mathbf E\sum_{i\in I}(n-1)_{r-1}\) according to
\(g_i\le L\) or \(g_i>L\). The first term is at most
\(CLs\,\mathbf E(n)_{r-1}\) by rank-one resampling with the insertion
\(\mu_i g_i=1\); interlacing implies
\((n-1)_{r-1}\le(n'_x)_{r-1}\) on \(n\ge1\).
The second term is at most
\((Cs e^{-cL}\,\mathbf E n^{2r-1})^{1/2}\le C_r s e^{-cL/2}\)
by Cauchy. Taking \(L=C'_r\log(e/s)\) and inducting from
\(\mathbf E n\le Cs\) proves
\(\mathbf E(n)_r\le C_r s^r[\log(e/s)]^{r-1}\).
All of these count estimates are for the auxiliary phase average,
not for the literal configuration \(D=I\).

The earlier [full-coordinate occupation bounds](../spectral_research/proofs/research_round6_2026_10_21/r6_occupation_minami_band_tail.md)
and [full-coordinate Abel bound](../trace-bridge/uniform_phase_pair_abel_bound.md)
use rank-one interlacing and scalar phase averaging over **all** coordinates.
For that law, summing all coordinate spectral weights is exactly the arc
count. For partial-port randomization this fails: the weights sum to
\(S_I\), and the Schur delay controls the inverse port masses needed to
pass to unweighted counts.

TRACE-088 already proves a BEST compensation mechanism on elementary
single-date coordinate loops. Here the exact physical-clock coefficients
include coherent hidden histories; the bound on the same-occupation sum
uses the squared delay trace and rank-one spectral averaging on the ports.
The distinct-occupation sum and the limit of \(H_N\) remain open.
This result does not compute the CUE correction \(-4/3\), prove Sine₂, or
assert a Lean proof or large-dimension spectral computation.
