# The unit-circle logarithmic-resolution pseudospectral exponent

**Registry:** BGS-TRACE-1835. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem.** Let \(N=41^n\), \(\tau=10^{-80}\), and \(D=PQP\) be the actual broad hard two-copy monitor of TRACE-1603 on the full \(d=N^4\) endpoint space. Write \(H=\log(3+2\sqrt2)\), \(D_2\) for the actual four-endpoint structural collision dimension, and \(c=HD_2/2\). There is a fixed \(b_0>0\) such that, for each fixed \(b>b_0\) and all sufficiently large tower levels, uniformly for **every** \(|z|=1\),
\[
 \frac{c_b}{(\log N)^2}N^{\,4-\pi c/(2b)}
 \ \le\ \#\{j:\sigma_j(D-zI)\le b/\log N\}
 \ \le\ C_b N^{\,4-\pi c/(2b)}.                                   \tag{1}
\]
In particular the normalized count has the exact exponent \(-\pi c/(2b)\) on the \(\log N\) scale. This does not claim matching prefactors, that the logarithmic lower loss is necessary, an effective numerical value of \(b_0\), an exact resonant eigenvalue at the specified phase, or any result for the unmonitored form factor. The limiting Jordan law alone cannot be evaluated at the moving threshold in (1).

## 1. The clock and native inputs

All logarithms are natural. We use both the short-time hard/soft bridge, and the classical inner/outer survival bound proved in the interior-polynomial companion, with the following precise outputs. If \(G\) is the true fixed physical ordinary aperture, the fraction staying in \(G/2\) or \(3G\) at dates \(0,\ldots,T\) is between fixed positive multiples of \(e^{-cT}\). Fix \(M\ge1\) sufficiently large that the \(3G\) upper bound at \(T+M\) is at most one quarter of the \(G/2\) lower bound at \(T\). Thus a continuum set of measure at least \(c_1e^{-cT}\) stays strictly inside \(G\) at all dates \(0,\ldots,T\) but is outside \(3G\) at least once by \(T+M\). This uses the precise two-sided structural pressure (TRACE-1307) and the true four-leg physical displacement bound (TRACE-1259), not independent openings.

The actual hard monitor has \(D^j=P K^j P+O_A(N^{-A})\) for all these positive \(j\), with \(K=BQ\), \(B\) smooth, between 0 and 1, equal to one on \(G\) and supported in \(2G\). This follows from the actual bounded collective innovations and small-lift no-return from TRACE-1603, as established in the separately audited soft-monitor proof. For short enough \(T\le a\log N\), the actual free and smooth-damped packets satisfy the signed finite-order positive localization estimates of that proof. A fixed buffered exit suppresses \(K^k\Gamma_x\) to \(O_A(N^{-A})\) for each fixed \(A\). If the sharp mask is strictly interior through \(T\), then \(D^j\Gamma_x=Q^j\Gamma_x+O_A(N^{-A})\) for \(0\le j\le T\). For all even \(T\le a\log N\), \(T\ge2\), the centered short-log soft-frame argument gives an operator-norm approximation to \(D^T\) of error \(O_A(N^{-A})\) at rank \(q\le Cde^{-cT}\). See the small-clock argument in the interior-polynomial proof: both time directions at the middle date, plus Gaussian thickening at \(N^{-1/2+\eta}\) and uniform short-log expansion. All discarded powers can be chosen before the tower limit.

## 2. A sharp finite-dimensional upper test using the defect observation map

For any contraction \(D\) on a Hilbert space, let \(F_0=(I-D^*D)^{1/2}\) and define the map into \(T\) orthogonal copies of that space
\[
  \mathcal O_T v=(F_0v,F_0Dv,\ldots,F_0D^{T-1}v).
\]
Energy telescoping gives \(\|\mathcal O_Tv\|^2=\|v\|^2-\|D^T v\|^2\); in particular \(\|\mathcal O_T\|\le1\). If \(J_T\) is the usual forward nilpotent shift of length \(T\),
\[
 \mathcal O_T(D-zI)v
 =((J_T^*-zI)\otimes I)\mathcal O_Tv+e_{T}\otimes F_0D^T v .
\tag{2}
\]
The end index \(e_T\) is the last coordinate. For every \(|z|=1\), the smallest singular value of \(J_T^*-zI\) is exactly
\[
                  s_T=2\sin\!\frac{\pi}{4T+2}.                     \tag{3}
\]
Diagonal phase conjugation removes the phase. At phase one, \((J_T-I)^*(J_T-I)\) has diagonal \(2,\ldots,2,1\) and off-diagonals \(-1\); the discrete Dirichlet/Neumann eigenmodes give (3), equally for the adjoint shift.

Suppose \(D^T\) has an operator-norm rank-\(q\) approximation of error \(0\le\varepsilon_T<1\). On the kernel of that approximant, of codimension at most \(q\), \(\|D^Tv\|\le\varepsilon_T\|v\|\). The contraction \(\mathcal O_T\), (2), and \(\|F_0\|\le1\) give \(\|(D-zI)v\|\ge(s_T\sqrt{1-\varepsilon_T^2}-\varepsilon_T)\|v\|\). Thus at most \(q\) singular values lie strictly below this bound, by min--max. In particular an inclusive threshold strictly smaller than the bound counts at most \(q\). This sharp circular-edge constant does not follow from the elementary norm bound \(T\) for a geometric sum.

## 3. Phase separation throughout a short logarithmic run

We next require pairwise separation of *all* dates, not just finitely many neighbors of \(T\). Let \(gF=Lg\) be the physical-to-structural conjugacy. Both \(g,g^{-1}\) are globally Hölder with exponents \(\beta,\beta'>0\), respectively (TRACE-1274 §4 proves explicit margins). In the physical four-endpoint product max metric, for every integer \(u\ge1\) and \(0<w<w_0\),
\[
 m\{y:d(F_4^u y,y)\le w\}\ \le\ C e^{4Hu}w^{8\beta\beta'}.       \tag{4}
\]
Indeed on one leg the structural difference \((L^u-I)g(y)\bmod\mathbb Z^2\) is at most \(Cw^\beta\). The integer matrix \(L^u-I\) is nonsingular and the number of kernel points of its induced torus homomorphism is \(|\det(L^u-I)|\le C e^{Hu}\). In the fixed eigenbasis, \(\|(L^u-I)^{-1}\|\le C\) uniformly for \(u\ge1\), since neither eigenvalue approaches one. All possible structural points are in balls of radius \(Cw^\beta\) about those kernel points, by lifting the residue and applying that inverse. The physical preimages are consequently covered by the same number of balls of radius \(Cw^{\beta\beta'}\); their ordinary area is \(O(e^{Hu}w^{2\beta\beta'})\). Independent product physical area yields (4). This only concerns deterministic classical approximate recurrences; no distribution or arithmetic independence of periodic points was assumed.

Choose a fixed \(p=1\) positive cap estimate at a uniform expansion margin on the short window and an admissible radius \(N^{-\nu_1}\) in that estimate. Set \(0<\nu<\nu_1/2\). Decrease \(a>0\) so that, for \(T\le a\log N\), \(N^{-1}{\rm Lip}(F_4^{T+M})=o(N^{-\nu})\), the uniform subcritical expansion margin holds, and
\[
                    (4H+c)a<8\beta\beta'\nu.                      \tag{5}
\]
By stationarity, (4) and the union bound, deleting tuples with any pair \(0\le i<j\le T+M\) at distance \(\le4N^{-\nu}\) costs \(O((1+T)^2 e^{4H(T+M)} N^{-8\beta\beta'\nu})=o(e^{-cT})\), uniformly in this interval. Equal-area rounding to the actual product grid preserves the strict interior/outer buffers and leaves all those date pairs at least \(2N^{-\nu}\) apart. It follows that the set \(\mathcal S\) of grid centers with the indicated robust survival, exit and pairwise separation has frame weight \(v=\sum_{\mathcal S} N^{-4}\ge c_2d e^{-cT}\). The physical volume comparisons work for all sufficiently large \(N\) in spite of the tiny fixed \(\tau\).

Set \(k=T+M\), \(\Gamma=\Gamma_x\) with \(x\in\mathcal S\). Then \(D^k\Gamma=O_A(N^{-A})\) in norm, by the soft terminal exit and (soft/hard) pinned endpoint equivalence. There is a fixed \(\kappa>0\) such that, uniformly on this family and \(0\le p<T,\ 0\le j<k,\ j\ne p\),
\[
                 |\langle D^p\Gamma,D^j\Gamma\rangle|
                      \le C N^{-\kappa}.                           \tag{6}
\]
Both vectors at early indices are freely propagated up to arbitrary fixed inverse powers. For a late \(j\), the left test \(Q^p\Gamma\) is still strictly inside the hard aperture at its own date; use (3) of the interior-polynomial proof to remove both endpoint hard projections in the overlap, leaving \(Q^p\Gamma\) against the smooth-damped \(K^j\Gamma\). The full fixed-\(p=1\) legwise Husimi estimate at a fixed margin bounds the absolute mass off \(CN^{-\nu_1}\) by a positive inverse power times a logarithm. Separating the two disjoint centers by \(2N^{-\nu}\) and applying Cauchy--Schwarz to the exact frame overlap establishes (6), decreasing \(\kappa\) to absorb logarithms. A freely propagated \(j=0\) causes no difficulty. We do not assume orthogonality of two *late* damped packets; their joint norm square will remain nonnegative.

## 4. The discrete Neumann termination and a dimension estimate

Set \(\theta_T=\pi/(2T+1)\), \(u_{-1}=0\), and \(u_j=\sin((j+1)\theta_T)\) for \(0\le j<T\). Continue at the **constant** final value \(u_j=u_{T-1}\) for \(T\le j<k\). The initial Dirichlet and terminal Neumann conditions are \(u_{-1}=0,\ \sin((T+1)\theta_T)=u_{T-1}\). The tridiagonal eigenvector identity gives
\[
   B_T:=\sum_{j<T,\ j\ge0}u_j^2=(2T+1)/4,\qquad
   A_T:=\sum_{j<T,\ j\ge0}(u_j-u_{j-1})^2=s_T^2 B_T .
\tag{7}
\]
For \(|z|=1\) apply \(L_{T,z}=\sum_{j=0}^{k-1}z^{-j}u_j D^j\) to each selected initial packet; put \(\psi_x=L_{T,z}\Gamma_x\). Its operator norm as a polynomial is bounded by \(k\). The early norm square differs from \(B_T\) by \(O(k^2N^{-\kappa})\) by (6) and strict interior survival. The early/late cross term has the same bound, and the late/late norm square is nonnegative. Hence
\[
                   \|\psi_x\|^2\ge B_T-O(k^2N^{-\kappa}).
\]
On applying \(D-zI\), all coefficients at dates \(T,\ldots,k-1\) cancel exactly by the constant extension. The early coefficients are \(-z^{1-j}(u_j-u_{j-1})\), and the terminal coefficient \(z^{1-k}u_{k-1}\) multiplies the negligible actual \(D^k\Gamma_x\). Thus uniformly in the phase
\[
             \|(D-zI)\psi_x\|^2\le s_T^2B_T+O(k^2N^{-\kappa'})
\tag{8}
\]
for some fixed \(\kappa'>0\). This is why a forced outer exit after a fixed delay can realize the mixed-boundary constant \(\pi/2\) without demanding exit at one prescribed exact date.

Let \(M_{\mathcal S}=\sum_{\mathcal S}N^{-4}|\Gamma_x\rangle\langle\Gamma_x|\le I\), \({\rm Tr} M_{\mathcal S}=v\), and \(\Omega=L_{T,z}M_\mathcal S L_{T,z}^*\). We have \(\|\Omega\|\le k^2\), \({\rm Tr}\Omega\ge v(B_T-O(k^2N^{-\kappa'}))\), and by (8) the corresponding loss trace is at most \(v(s_T^2 B_T+O(k^2 N^{-\kappa'}))\) after decreasing \(\kappa'\) if necessary. At threshold \(x>s_T\), set \(H_z=(D-zI)^*(D-zI)\) and \(\Pi_x=\mathbf1_{[0,x^2]}(H_z)\). By \(H_z\ge x^2(I-\Pi_x)\), positivity gives \(\operatorname{Tr}((I-\Pi_x)\Omega)\le x^{-2}\operatorname{Tr}(H_z\Omega)\), regardless of whether \(H_z\) and \(\Omega\) commute. Thus
\[
 {\rm Tr}(\Pi_x\Omega)\ \ge\
 v\{B_T(1-s_T^2/x^2)-O((1+x^{-2})k^2N^{-\kappa'})\}.             \tag{9}
\]
In particular when \(T\asymp\log N\), \(x\asymp T^{-1}\), \(x-s_T\ge c_3 T^{-2}\), the right-hand side is at least \(c_4v\) since \(B_T\asymp T\) and the error tends to zero. Consequently \({\rm rank}\,\Pi_x\ge c v/k^2\). This argument extracts genuinely many singular vectors rather than counting a highly redundant family of tested packets.

## 5. Rounding the two clocks

Take \(x=b/\log N\). For the upper bound select an even integer \(T\) between \(\pi/(2x)-5\) and \(\pi/(2x)-2\), and for the lower bound select an integer \(T\) between \(\pi/(2x)+2\) and \(\pi/(2x)+4\). Since \(s_T=\pi/(2T+1)+O(T^{-3})\), the upper choice has \(s_T-x\ge c_5T^{-2}\), the lower \(x-s_T\ge c_5T^{-2}\). For every fixed \(b>\pi/(2a)\), both clocks and their fixed padding fit all the preceding estimates for sufficiently large \(N\). The arbitrary-order upper-tail \(\varepsilon_T\) from §1 is \(o(T^{-2})\). Hence \(s_T\sqrt{1-\varepsilon_T^2}-\varepsilon_T>x\) for the upper clock and (2) gives the inclusive count at most \(Cde^{-cT}\). Equations (7)–(9) give at least \(c'de^{-cT}/(\log N)^2\) for the lower clock. Both exponentials are comparable to \(N^{-\pi c/(2b)}\), proving (1).

The exterior zero block contributes only the shifted singular value one. Removing the two exact reducing permutation components changes counts by at most two, immaterial here: \(a\) may be chosen so small that throughout \(b>b_0=\pi/(2a)\) the exponent \(4-\pi c/(2b)\) is positive. No phase exclusion at \(z=1\) is needed. The different fixed interior law at \(N^{-s}\) and the iterated limiting unit-circle CDF \(\asymp e^{-\pi c/(2x)}\) do not by themselves prove the finite-level moving-scale conclusion.
