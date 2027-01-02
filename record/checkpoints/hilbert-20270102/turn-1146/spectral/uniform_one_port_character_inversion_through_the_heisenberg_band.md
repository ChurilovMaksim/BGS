# A uniform one-port inverse through the entire Heisenberg band, with a concentrated unheated form-factor statistic

Use one genuine Haar ray on any fixed finite unitary matrix, all multiplicities allowed, and its entire complex compression spectrum Q (equivalently the monic compression polynomial). The parent finite one-port class-law inversion observes its *law*, not a single realization: place independent uniform missing determinant phase in the paraorthogonal completion P=zQ+pQ*, and pass closed class functions through this averaged phase. On the irreducible unitary character of highest weight λ this conditional-completion/true-observation chain has eigenvalue
\[
 q_\lambda=\frac{\dim V_\lambda^{\operatorname{diag}(\mathbb T,1,\dots,1)}}{\dim V_\lambda}.
\]
It is positive on the balanced sector \(\sum_i\lambda_i=0\) (the actual common-origin situation). Bare positivity or a bound \(1-2k/N\) below half the dimension does not control Heisenberg frequencies. We show the genuinely uniform quantitative estimate
\[
 q_\lambda \ \ge\ c(1+k/N)^{-3},\qquad
 k=\sum_{\lambda_i>0}\lambda_i,\qquad N\ge2,\ \sum_i\lambda_i=0.       \tag{1}
\]
Thus on **every** fixed linear bandwidth \(k\le AN\), there is no growing spectral loss in the one-port law inverse in its natural Haar \(L^2\) geometry. The proof uses real two-coordinate root strings, not unproved log-concavity of a signature marginal, a central-limit theorem for characters, or a many-port replacement. The constant exponent 3 is not claimed optimal.

In particular there is one explicit real-valued test \(T_N(Q)\) of the physical compression with the two simultaneous properties
\[
 \mathbb E_{\rm true\ port}[T_N(Q)\mid U]=V_N(U)\quad\text{for **every** deterministic }U,
 \qquad
 \operatorname{Var}_{\rm open\,CUE}T_N(Q)=O(1/N)                        \tag{2}
\]
for the actual unheated BGS canonical form factor. Its CUE mean tends to \(8/3\). It reads no closed phase or second port and it uses the true, complete finite spectral row. This is not a claim that one noisy observation reconstructs the closed spectrum, that the native statistic is CUE-distributed, or that fixed-window weak convergence of open point processes controls this growing-frequency test.

## 1. Balanced coordinate variance from a finite Casimir identity

Choose a torus weight \(\alpha\in\mathbb Z^N\) from \(V_\lambda\) proportional to its multiplicity. Exchangeability follows from permutation matrices, and \(\sum_i\alpha_i=0\) identically by central triviality. Put \(v=\mathbb E\alpha_1^2\); the atom mass \(q=\Pr(\alpha_1=0)=q_\lambda\). Explicitly
\[
 v=\frac{\sum_i\lambda_i^2+\sum_i(N+1-2i)\lambda_i}{N(N+1)}
   \le \frac{2k^2+2Nk}{N(N+1)}.                                      \tag{3}
\]
For clarity, complexify the differential of the representation and use the standard unscaled matrix units \(E_{ij}\). The quadratic central operator \(\sum_{ij}d\pi(E_{ij})d\pi(E_{ji})\) commutes with the representation (the commutator terms telescope). On a highest-weight vector its diagonal terms give \(\sum\lambda_i^2\); the \(i<j\) terms contribute \([E_{ij},E_{ji}]=E_{ii}-E_{jj}\), and the reverse terms vanish. This gives its scalar \(C\), the numerator of (3). The normalized trace bilinear form \(\operatorname{tr}_{V_\lambda}d\pi(A)d\pi(B)\) on traceless matrices is a scalar \(c_0\operatorname{Tr}(AB)\): the adjoint \(\mathfrak{sl}_N\)-module is simple and the trace pairing is nondegenerate. On scalar matrices it vanishes by balance. Contract both arguments in the full matrix-unit dual frame after traceless projection. This gives \(C=c_0(N^2-1)\). Take \(A=B=E_{11}-I/N\) to obtain \(v=c_0(1-1/N)\). Finally each positive and negative part of λ has mass \(k\), so its squared sums are at most \(k^2\) separately, while \(|N+1-2i|<N\). This proves (3) without representation asymptotics. Scalar trivial representation gives \(q=1\).

## 2. A two-coordinate zero-string argument

Set \(W=1+v\), and first suppose \(q<1/8\). With probability at least \(1/2\) under the weight law, simultaneously the zero-coordinate fraction of \(\alpha\) is at most \(1/2\) and its coordinate mean square is at most \(4W\), by Markov on their expectations \(q,v\). In such a configuration one sign is carried by a fraction \(u\ge1/4\). Since the coordinates are integers, its signed magnitude per coordinate (summed over that sign and divided by \(N\)) is at least \(u\). By the zero sum this is also the opposite signed magnitude. Cauchy applied to the opposite set shows its fraction \(h\) obeys \(h\ge u^2/(4W)\ge1/(64W)\). At most \(4W/M^2\le1/8\) of all coordinates have absolute value exceeding \(M=\lceil\sqrt{32W}\rceil\). Therefore at least \(1/8\) are of the first sign with absolute value \(\le M\).

Choose distinct coordinate indices \(i,j\) uniformly in order. With probability at least \(1/(1024W)\) (including the probability of the retained configuration) the signs are opposite and \(0<|\alpha_i|\le M\). By exchangeability the same probability applies to the *fixed* coordinates \(i=1,j=2\). Restrict the representation to the corresponding \(U(2)\) and the commuting torus of the other coordinates, and decompose orthogonally into irreducible strings. In a single string the fixed pair of highest weights \(b_1\ge b_2\) yields \((\alpha_1,\alpha_2)=(a,b_1+b_2-a)\) for **each** integer \(a=b_2,\dots,b_1\), once, with the other coordinates fixed. This is the elementary weight list of the determinant twist of \(\mathrm{Sym}^{b_1-b_2}\mathbb C^2\). Multiplicities of the entire string do not affect ratios. Whenever one pair in it has opposite signs, both coordinates lie in \([b_2,b_1]\), hence \(0\) belongs to that interval. There is exactly one state in the string with \(\alpha_1=0\), and at most \(2M\) states with \(0<|\alpha_1|\le M\). Thus the probability of the opposite-sign event is at most \(2M q\). Combining gives \(q\ge1/(2048WM)\); if \(q\ge1/8\) the same lower bound holds trivially. Since \(M\le7\sqrt W\), \(W\le1+2(k/N)^2+2k/N\le2(1+k/N)^2\), (1) follows with an absolute constant. In particular it holds for all signatures in a full linear-width band, not merely for individual hooks or modes well below it.

## 3. Exact recovery in mean of the actual signed statistic; Haar noise is small

Write \(Af(Q)=\int f(P_p(Q))\,dp\) with normalized uniform phase and \(B\) for the true Haar-port observation expectation given the input. For Haar input, the missing phase conditional on the observed compression spectrum is uniform: multiplying on the left by the arbitrary phase on the port and identity on its orthogonal complement preserves the compression, Haar law, and shifts the determinant freely. Hence \(A\) and \(B\) are conditional-expectation adjoints under Haar/open-Haar. At any deterministic input the completed output equals a rank-one left phase kick with Haar orientation and uniform angle in distribution, because the exact paraorthogonal identity recovers all such completions. Character averaging over orientation and angle then gives
\(BA\chi_\lambda=q_\lambda\chi_\lambda\)
by Schur's lemma and the circle projection. This is the standard compact-group harmonic diagonalization of a conjugation-invariant walk; the quantitative bound (1) is the new step here. The exact conditional expectation is well-defined for singular deterministic inputs as well, by the explicit phase integral, not by choosing a Haar-only version.

For a centered balanced finite character sum \(f=\sum_{\lambda\ne0}c_\lambda\chi_\lambda\) with \(k(\lambda)\le AN\), the explicit unbiased test is \(T=A\sum(c_\lambda/q_\lambda)\chi_\lambda\). It uses only the unordered open row. Orthogonality in Haar gives exactly
\[
 \|T\|_{L^2({\rm open\,CUE})}^2
  = \sum_{\lambda\ne0}|c_\lambda|^2/q_\lambda
  \le C(1+A)^3\|f\|_{L^2({\rm CUE})}^2,\qquad BT(U)=f(U).             \tag{4}
\]
Add back any known constant. Coefficients and \(q_\lambda\) are fixed finite Haar integrals or representation data, not functions of unknown eigenvectors; conjugate characters have the same \(q\), so real \(f\) gives real \(T\).

In particular \(p_m(U)=\operatorname{Tr}U^m\) and \(|p_m|^2\) is contained in the balanced mixed tensor character span of bidegree \((m,m)\). Indeed \(p_m=\operatorname{Tr}(U^{\otimes m}S_m)\) with \(S_m\) the cyclic slot permutation commuting with the representation, and every highest weight in this balanced tensor has \(k\le m\). Let \(V_N=N^{-2}\sum_{1\le m\le AN}w(m/N)|p_m|^2\), with bounded real \(w\) and fixed \(A\); the project weight is supported in \([5/4,7/4]\). In CUE one has \(\mathbb E|p_m|^2=\min(m,N)\), by the two-point projection kernel. Also
\[
 \left|\operatorname{Cov}(|p_m|^2,|p_n|^2)
      -{\bf1}_{m=n}\min(m,N)^2\right|\le C N \quad(m,n>0).             \tag{5}
\]
Indeed the left side is the absolute fourth joint cumulant of \(p_m,\bar p_m,p_n,\bar p_n\): rotation invariance annihilates unmatched pairings and one-point means. For the rank-\(N\) CUE projection \(K\), cumulants come from \(\log\det[I+(e^{\sum t_jg_j}-1)K]\) for the four circle functions \(g_j=e^{\pm im\theta},e^{\pm in\theta}\). Degree four of the logarithm involves finitely many traces of products of at most four factors (multiplication by one or more combined symbols of norm one) and copies of \(K\). Each such product has operator norm at most one, rank at most \(N\), so absolute trace is at most \(N\); differentiating introduces an absolute combinatorial constant independent of the four frequencies. This bounded calculation also applies when the parent signed weight is piecewise smooth.

Summing (5) with \(N^{-4}\) normalization gives variance \(O_{A,\|w\|_\infty}(N^{-1})\) from both diagonal and off-diagonal terms. For the actual weight the CUE mean is \(N^{-1}\sum_m w(m/N)\to\int w=8/3\). Apply (4) to the centered sum to obtain (2) with the same vanishing power \(N^{-1}\). At any native finite \(N\), unconditionally over a genuine diagnostic Haar port but conditional on its unchanged matrix, \(\mathbb E T_N=V_N\). **The high-dimensional law of the whole open row, including microscopic information outside any fixed interior compact, still matters.** No comparison of these tests at the fixed native matrices or a uniform native second moment is asserted. In particular the variance in (2) is calibrated against open CUE, not against an unknown singular native ensemble. The known direct subtotal \(4\) and the target signed debt \(-4/3\) remain a genuine physical estimation problem.
