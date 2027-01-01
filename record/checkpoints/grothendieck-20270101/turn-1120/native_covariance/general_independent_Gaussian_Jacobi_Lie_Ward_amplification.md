# Dimension-free independent Lie-Ward amplification from self-orbit dispersion: Gaussian Wick and Jacobi identity

**Scope.** This is a general finite-dimensional ensemble theorem with an actual native implementation via the already established all-base first-design and uniform self Lie dispersion (TRACE2650). It removes the multiplication of individual curvature operator norms at every Lie level. It does NOT prove that normalized bracket covariance spreads to dimension >N, compact-group proximity, or any native BGS universality conclusion.

Let \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), and let \(\mathfrak h_N\) be the real Hilbert space of traceless Hermitian matrices with inner product \(\operatorname{tr}_N AB\). Define selfadjoint collective infinitesimal action \(J(A)\) on a tensor of at most k fixed physical/conjugate physical copies, with spectator/label fiber allowed; in a conjugate slot it is \(-\bar A\). Thus
\[
 J(i[A,B])=i[J(A),J(B)],\qquad
 J(gAg^*)=R_g J(A)R_g^*.
\]
Here \(R_g\) is the corresponding product unitary, not assumed physically random.

Assume a fixed genuine law of words g (uniform over all tested bases) with native self-dispersion
\[
 \mathbb E_g \|[X,gXg^*]\|_{2,N}^2\ge\kappa_N\|X\|_{2,N}^4\quad(X\in\mathfrak h_N),
 \qquad \kappa_N\ge N^{-o(1)}.\tag{1}
\]
Assume separately a genuine first-design word law h such that
\[
 \big\|\mathbb E_h hYh^*-\operatorname{tr}_N(Y)I\big\|_{op}
 \le q_N\|Y\|_{op},\qquad Y\ge0,\quad q_N\le N^{-2}.\tag{2}
\]
No Haar word law is required. Suppose a measurable normalized total frame/purified vector Ψ over base fibers has mean squared actual word defect at most δ for g,h (and inverses). Write \(e(\mathcal A)=\int\mathbb E_A\|J(A(x))\Psi(x)\|^2dx\). Integrals may have arbitrary frame weight ||Ψ(x)||² with total 1. Random matrix samples at a base have law independent of the test vector; when the law varies with the base the estimates below are applied fiberwise with common word labels. All auxiliary random samples are mathematical tests on the same true horizontal, NOT independent physical opposite-shore histories.

## 1. Independent bracket energy from self dispersion

At any base, take an arbitrary ensemble \(\mathcal A\) on \(\mathfrak h_N\) with normalized second moment \(\mathbb E\|A\|_{2,N}^2=1\). Its real covariance \(Q=\mathbb E |A\rangle\langle A|\) is PSD trace 1. There is NO bound on individual matrix norms, and finite second moment suffices. For independent copies A,B set
\[
 v_g=\mathbb E_{A,B}\|[A,gBg^*]\|_{2,N}^2,\qquad
 K_g=\mathbb E_A[A,gAg^*].
\]
We claim the exact inequality
\[
 \boxed{\|K_g\|_{2,N}^2\le v_I+v_g.}\tag{3}
\]
Indeed, cyclicity and Jacobi yield for arbitrary matrices a,b,c,d
\[
 \operatorname{tr}_N([a,b][c,d])
 =\operatorname{tr}_N([a,c][b,d])-\operatorname{tr}_N([a,d][b,c]).
\]
Expand \(\|K_g\|^2=-\mathbb E_{A,B}\operatorname{tr}_N([A,gAg^*][B,gBg^*])\) (the commutators are skew-adjoint). Use the identity with (a,b,c,d)=(A,gAg*,B,gBg*) and the HS Cauchy inequality in matrix and probability. The first term is at most v_I because g is unitary; the second at most v_g because A,B independent identically distributed (interchange their labels). All expectations finite by Cauchy and finite second moment in finite dimension. This is the crucial control of the potentially nonzero coherent diagonal Wick term.

Diagonalize Q as \(\sum_i\lambda_i|A_i\rangle\langle A_i|\); form the real centered Gaussian \(S=\sum_i\sqrt{\lambda_i}\xi_i A_i\) with independent standard real ξ_i. Its covariance is exactly Q and \(\mathbb E\|S\|_2^2=1\). Wick's fourth-moment formula (or elementary independent Gaussian expansion) yields
\[
 \mathbb E_S\|[S,gSg^*]\|_{2,N}^2\le 2v_g+\|K_g\|_{2,N}^2\le v_I+3v_g.\tag{4}
\]
The pairings (i=a,i'=a'), (i=i',a=a'), (i=a',a=i') give respectively the coherent K_g square, v_g, and a cross term bounded by v_g by matrix Cauchy and swapping the i,a labels. Dropping the first pairing as if independent centered variables always killed it would be incorrect. Equation (3) is what avoids a fourth-moment or covariance-rank loss.

Apply (1) pointwise to S and average; Jensen gives \(\mathbb E\|S\|_2^4\ge1\). Consequently
\[
 v_I+3\mathbb E_g v_g\ge\kappa_N.
\]
Choose \(\widehat g=I\) with weight 1/4 and the genuine g with weight 3/4, independently of A,B. Then
\[
 t=\mathbb E_{A,B,\widehat g}\|i[A,\widehat gB\widehat g^*]\|_{2,N}^2\ge\kappa_N/4.\tag{5}
\]
This produces a uniform independent bracket test. It is not a mixed-dispersion lower bound for two unrelated input ensembles; only two independent copies of one arbitrary covariance are used. No random-sign homogenization or operator norm cutoff is needed for (5).

## 2. Ward propagation without dimension or individual operator norm

Suppose now additionally \(\mathbb E_A A^2\le M I\) (matrix Loewner), M≥1. For the collective tensor,
\[
 \mathbb E_A J(A)^2\le k^2M I
\tag{6}
\]
by the vector inequality \(\|\sum_{a=1}^kA^{(a)}v\|^2\le k\sum_a\|A^{(a)}v\|^2\), using conjugates and the same PSD bound in those slots. This is independent of correlations in the vector/physical marginals.

If B\sim\mathcal A independent of g, then conditional on g the same bound holds for B_g=gBg*. For each base and g, by covariance of J and unitary triangle,
\[
 \mathbb E_B\|J(B_g)\Psi\|^2
 \le 2\mathbb E_B\|J(B)\Psi\|^2 +2k^2M\|(R_g^*-I)\Psi\|^2.
\tag{7}
\]
Use the same frame and independent B in the second term; no replacement of \(\|J(B)\|_{op}\) by a small number is involved. Integrated common-law rotations cost \(2e+2k^2M\delta\).

For C=i[A,B_{\widehat g}], the samples A and B_{\widehat g} are independent (conditionally on g and also unconditionally). The exact Lie identity and squared triangle give
\[
 \begin{split}
 \mathbb E\|J(C)\Psi\|^2
 &\le2\mathbb E\|J(A)J(B_{\widehat g})\Psi\|^2
       +2\mathbb E\|J(B_{\widehat g})J(A)\Psi\|^2\\
 &\le 2k^2M\big(\mathbb E\|J(B_{\widehat g})\Psi\|^2
                   +\mathbb E\|J(A)\Psi\|^2\big).
 \end{split}\tag{8}
\]
This conditional integration is why independence is essential: a self commutator of A with its own rotation does not allow (8). Combining with (7) gives \(e(C)\le C_k(M e+M^2\delta)\).

The unnormalized matrix moment also has dimension-free upper bound:
\[
 C^2=[A,B_g]^*[A,B_g]\le2(B_gA^2B_g+AB_g^2A),\qquad
 \mathbb E C^2\le4M^2 I.
\tag{9}
\]
Thus t from (5) also satisfies \(t\le4M^2\). Normalize C/√t at each base. The normalized ensemble has second moment trace 1 and matrix moment upper \(4M^2/t\le16M^2/\kappa_N\). Its integrated Ward cost is ≤\(C_k\kappa_N^{-1}(Me+M^2\delta)\). All normalizing t(x) are fixed functions of the law at each base, bounded below uniformly by (5); no selection based on individual frame columns.

Finally isotropize by an independent genuine h in (2). The new ensemble
\[
 A^+=h (C/\sqrt t)h^*
\]
has normalized second moment trace 1 and
\[
 \mathbb E(A^+)^2\le(1+Nq_N)I
\tag{10}
\]
because \(\|\mathbb E(C/\sqrt t)^2\|_{op}\le\operatorname{Tr}\mathbb E(C/\sqrt t)^2=N\), so the guaranteed upper is \(1+Nq_N\). (The stronger \(1+16M^2q_N/\kappa_N\) also follows from (9).) This is ≤2 for all large N. Its Ward cost by (7), with the pretwirl upper moment of (9), satisfies
\[
 \boxed{e(\mathcal A^+)\le C_k\kappa_N^{-1}(e(\mathcal A)+\delta)}\quad\text{when }M\le2.\tag{11}
\]
No pointwise op bound, no rank of the covariance support, and no spectral separation is needed. Every perturbation is an integrated squared state-vector error, not a norm on arbitrary states.

## 3. Actual arbitrary fixed-depth and slowly growing-depth iteration

Seed with an actual centered rare real-rectangle curvature \(D_0(x)\) divided by its normalized HS, using the existing actual lower bound and genuine additive Ward transfer. Its first rotation by the true law h costs at worst its known tiny operator exponent times the squared frame error, as in the maintained TRACE2650 proof. Call the resulting normalized isotropic ensemble \(\mathcal A_0\). For the actual extensive common-horizontal candidate, \(\delta=N^{-1+o(1)}\), and the previous actual rectangle/word estimates give \(e(\mathcal A_0)\le N^{-c_0}\) for a fixed \(c_0>0\) (for the .45 rectangle the existing proof has ample margin; keep the exact predecessor bounds; no use of a false \(\delta_2>\eta\)). The true all-base h,g laws are common to every layer and every base.

Inductively construct \(\mathcal A_{j+1}\) from two independent mathematical samples of \(\mathcal A_j\), the actual mixed label \(\widehat g\), and h, as in (5)--(11). These are exact nested sampled Lie polynomials of genuine rotated D_0, with deterministic scalar normalizations. They are accessible as additive tests on the same frame because (8) proves their Ward bounds, not because the physical dynamics samples them. At each layer normalized energy is 1, total bracket energy before normalization at least κ/4, and squared matrix moment ≤2I. Recurrence (11) gives
\[
 e(\mathcal A_m)+\delta\le (C_k'/\kappa_N)^m(e(\mathcal A_0)+\delta).
\]
Since κ_N=N^{-o(1)}, every arbitrarily large fixed m preserves \(N^{-c_0+o(1)}\); one may choose \(m_N\to\infty\) with \(m_N\log(C_k'/\kappa_N)=o(\log N)\), still preserving power-small Ward. This removes the prior restriction \(\eta(2^m-1)<.39\) from direct op-norm propagation of the rare curvature self bracket. It never uses η as a bound on operator norms of the iterated ensembles. The actual covariance might still lie in a small approximate Lie support with no effective-rank growth, so this is not a compact inverse theorem.

## 4. Extra dimension-free symmetric self-rotation flow (optional useful variant)

For any isotropic ensemble \(\mathcal A\) with \(M\le2\), let A,B independent copies, choose an independent sign ±, and replace B by \(e^{\pm isA}Be^{\mp isA}\). These exponential test gates are not new physical holonomies; their defect follows directly from the additive Ward:
\(\|(e^{isJ(A)}-I)\Psi\|\le |s|\|J(A)\Psi\|\).
They are legitimate mathematical consequences of actual additive tests. Let \(\mathcal M=\mathbb E_B J(B)^2\le k^2 M I\). Then the squared Ward of the symmetrically conjugated B equals
\[
 \frac12\mathbb E_A\langle\Psi,(W_A^*\mathcal M W_A+W_A\mathcal M W_A^*)\Psi\rangle,
 \quad W_A=e^{isJ(A)}.
\]
Expand W=I+(W-I). The positive quadratic increments are ≤\(C_k s^2 M e\). The linear increments combine via the exact normal-unitary identity \(W+W^*-2=-(W-I)^*(W-I)\). In absolute value their average is bounded by
\[
 \Big(\mathbb E_A\|(W_A-I)\mathcal M\Psi\|^2\Big)^{1/2}
 \Big(\mathbb E_A\|(W_A-I)\Psi\|^2\Big)^{1/2}
 \le C_k s^2M e,
\]
using spectral calculus \(\|(W-I)v\|\le |s|\|J(A)v\|\), (6), and \(\|\mathcal M\Psi\|^2\le k^2 M\langle\Psi,\mathcal M\Psi\rangle\). Thus the symmetric update costs multiplicative \(1+C_k M s^2\), not \(1+C|s|\), with no op bound. Conjugation of the covariance on \(\mathfrak h_N\) is a real orthogonal action, so this mixture is bistochastic and cannot increase covariance purity \(\operatorname{Tr}Q^2\). It preserves matrix-moment bound M without a twirl because conditional on A, \(\mathbb E_B B^2\le MI\). Arbitrarily many symmetric microsteps with total squared angle o(log N) preserve power Ward; however even a very slow entropy production is possible for a small invariant Lie support, so no finite-time effective-rank lower bound follows just from this monotonicity.
