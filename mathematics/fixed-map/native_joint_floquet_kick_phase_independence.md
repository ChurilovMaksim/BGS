# Native relative-field Floquet phase obstruction and exact joint late-time Haar law

**Stable claim:** BGS-TRACE-1163.

**Scope.** The exact literal map \(U_N=e^{itA_N}M_N\) at \(N=41^n\), \(t=N10^{-80}\), zero characteristic. This extends the algebraic-constant relation theorem TRACE-1005 to nonconstant rational functions of all kick eigenphases, by the same already audited toric wall monodromy. It yields exact finite-dimensional **joint infinite-time** decoupling between the projective Floquet eigenphase orbit and the complete generator phase orbit. Neither abstract projective freeness of a set of matrices nor transcendental trace nonvanishing alone would prove this. It is not an effective Heisenberg-clock theorem.

## 1. Exact relative multiplicative relation obstruction

Write the eigenvalues of \(A_N\) as \(a_j\) and set \(\ell_j=200a_j\), as in TRACE-826 §5.2. Choose a rational basis \(b_1,\ldots,b_d\) of the real algebraic linear span of the \(\ell_j\), after clearing denominators so \(\ell_j=\nu_j\cdot b\) with \(\nu_j\in\mathbb Z^d\). Put
\[
 X^\ast_k=e^{it b_k/200},\qquad
 \kappa_j=e^{it a_j}=(X^\ast)^{\nu_j}.
\]
Thus the \(\kappa_j\) are the actual eigenvalues of the literal kick \(K_N=e^{itA_N}\). The \(X^\ast_k\) are algebraically independent over \(\overline{\mathbb Q}\): in a nonzero polynomial, distinct monomials have exponents \(it\,m\cdot b/200\) distinct and algebraic, so Lindemann--Weierstrass precludes their cancelling. This is exactly the toric field identification in TRACE-826 §5.2.

Let \(\lambda_1,\ldots,\lambda_N\) be the Floquet eigenvalues at the actual pin. We prove
\[
 \boxed{\quad\prod_j\lambda_j^{u_j}\in
        \overline{\mathbb Q}(X^\ast_1,\ldots,X^\ast_d)^\times
       \quad\Longleftrightarrow\quad u_1=\cdots=u_N,
       \qquad u\in\mathbb Z^N.\quad}                         \tag{A}
\]
In particular the same obstruction applies over the smaller field of rational functions of the physical \(\kappa_j\).

For the forward implication suppose \(\lambda^u=R(X^\ast)\) for a nonzero rational function \(R\) over \(\overline{\mathbb Q}\). The algebraic independence identifies the abstract rational function field with the evaluated one, including nonzero denominators. In the A-eigenbasis the algebraic secular family is
\[
               U(X)=\operatorname{diag}(X^{\nu_i})\,\widetilde M .
\]
The field isomorphism extends to algebraic closures; the specialized characteristic polynomial is identified coefficient by coefficient, so the equality transfers to an algebraic branch product \(L(X)^u=R(X)\) of the secular eigenvalues, choosing their labeling over the pin accordingly. The nonzero reciprocal powers are legitimate since the secular matrix has invertible monomial determinant on the torus. No rationality of the eigenvalue branches themselves is assumed.

Use precisely the already proved actual 41-tower wall-monodromy input of TRACE-1005 §§1–3 (in turn based on TRACE-826 §5.2). At a generic wall tied scale groups are disjoint pairs; the finite abelian monodromy group G on these branches has nontrivial, pairwise distinct swap characters \(\chi_e:G\to\{\pm1\}\) for the tied pairs \(e=\{a,b\}\). The scalar right-hand side \(R(X)\) belongs to the base rational function field and is fixed by every monodromy continuation. This is the only property of the algebraic **constant** right-hand side used in the original TRACE-1005 projection. Continue the above identity by every \(g\in G\), obtaining \(L(X)^{gu}=R(X)\) with exactly the same rational right-hand side. Multiply these identities with exponents \(\chi_e(g)\) (negative exponents mean inversion). Since \(\sum_g\chi_e(g)=0\), that right-hand side cancels, while character orthogonality gives
\[
 L(X)^{\sum_g\chi_e(g)g u}
  = (L_a(X)/L_b(X))^{(|G|/2)(u_a-u_b)}=1 .
\]
If \(u_a\ne u_b\), the different toric orders of those branches in an adjacent generic chamber contradict this identity. Thus each tied pair has equal coefficients. Follow the same generic path of toric weights to its negative as in TRACE-1005 §3; rank coefficients stay unchanged at each equal-coefficient adjacent swap, and each adjacent cut exchanges its top set somewhere on the reversal. Hence all coefficients are equal. Rational-function zeros/poles cause no extra monodromy: the relation is an identity in the algebraic function field, and local loops act over the base. Equivalently one can restrict all analytic continuation paths to the open set where its numerator and denominator are nonzero; the single-valued meromorphic right-hand side remains fixed. No new paired-wall geometry or evaluation at special rational-function poles is needed.

Conversely a constant vector gives a power of \(\det U_N(t)=\det M_N\), algebraic because \(\operatorname{Tr}A_N=0\) on the 41 tower. This proves (A).

For any individual Floquet eigenvalue product whose nonzero integer power lies in the base field, (A) applies to that power. In particular a nonconstant-exponent product cannot be a monomial in rational powers of the \(X^\ast_k\) and algebraic constants. No blanket assertion about arbitrary radical or algebraic extensions of the base field is made; the Floquet eigenvalues are themselves algebraic over it by their characteristic polynomial.

## 2. Full joint time-phase independence

Define the projective Floquet coordinates \(\rho_i=\lambda_i/\lambda_N\) for \(i<N\). Every nonzero integer character of the joint vector \((\rho_1,\ldots,\rho_{N-1},X^\ast_1,\ldots,X^\ast_d)\) is transcendental. If its Floquet exponent vector \(u\) is nonzero, its associated full exponent vector \((u_1,\ldots,u_{N-1},-\sum_i u_i)\) is nonconstant; were the joint character algebraic, the corresponding \(\lambda\)-product would be algebraic times an inverse \(X^\ast\)-monomial, contradicting (A). If its Floquet exponent vanishes, the remaining nonzero \(X^\ast\)-monomial is transcendental directly by Lindemann--Weierstrass, since the basis is rationally independent and t is nonzero algebraic. Therefore no nontrivial joint character has value 1 or any root of unity.

By the elementary Weyl character criterion (finite geometric means followed by uniform trigonometric approximation), for each **fixed** native dimension
\[
 \big( (\rho_i^m)_{i<N},((X_k^\ast)^m)_{k\le d}\big)_{m\ge1}
\]
is equidistributed on the full \(\mathbb T^{N-1+d}\) under Cesàro averaging in m. Push forward the last d coordinates by the integer monomial map with rows \(\nu_j\). Its image is the compact connected kick-phase subgroup \(\mathcal K_N=\{(z^{\nu_j})_j:z\in\mathbb T^d\}\); Haar pushes forward to Haar, and this is also the closure of the powers of \((\kappa_j)_j\) by the same character argument. Consequently the entire projective Floquet time-phase law is exactly independent of the entire literal kick time-phase law:
\[
 \lim_{L\to\infty}\frac1L\sum_{m=1}^L
      f((\rho_i^m)_{i<N})\,g((\kappa_j^m)_j)
   =\int_{\mathbb T^{N-1}} f\,dH\ \int_{\mathcal K_N}g\,dH_{\mathcal K_N}
\]
for arbitrary continuous tests f and g. This is a joint exact Haar law, stronger than separate equidistribution of the two phase processes; independence between the two does not imply independent kick coordinates (generator rational relations may persist).

For instance with any fixed marks \(c_j\), any integer \(h\ge1\), and any continuous kick-phase test g, the left-hand average of
\[
       \left|\sum_j c_j\lambda_j^m\right|^{2h}
                    g((\kappa_j^m)_j)
\]
equals in the infinite-time limit
\[
 \left(\sum_{k_1+\cdots+k_N=h}
        \frac{(h!)^2}{\prod_j(k_j!)^2}\prod_j |c_j|^{2k_j}\right)
      \int_{\mathcal K_N}g\,dH_{\mathcal K_N}.
\]
The common global \(\lambda_N^m\) drops from the modulus. The projective Haar marginal gives exactly the same phase-invariant moments as N independent Haar phases. In particular the centered covariance between \(|\operatorname{Tr}U_N^m|^2\) and any continuous function of the entire kick eigenphase-power vector is zero in this infinite-time average. Such a joint statement cannot be obtained merely from separate single-matrix nonresonance.

## 3. Interpretation and rigorous boundary

This rules out exact formulas expressing a nonconstant Floquet eigenvalue product as a rational expression in the commuting generator phase variables, including any algebraic-constant-times-phase-monomial or a root of such a monomial. It is a spectral obstruction of the rational-phase/cycle-coboundary type in addition to the prior algebraic Weyl normalizer/cycle exclusions and the actual free-word theorem. It is not a claim that symmetric traces lack such expressions: indeed \(\operatorname{Tr}U(X)^m\) are finite rational/Laurent polynomial expressions in the X variables at each integer m. The obstruction is on nonconstant-exponent **eigenvalue products** rather than symmetric sums. This distinction is critical.

Like the free-word theorem, (A) is exact and has no uniform metric separation. The geometric mean proof of the time independence gives no estimate for its onset on the growing tower, and the single physical \(m\asymp N\) clock window is not a Cesàro average as \(L\to\infty\) at fixed dimension. In particular the theorem does not prove the original canonical sign, a bound toward \(8/3\), or a quantitative primitive pair dephasing estimate. The monodromy and analytic transfer are already established antecedents TRACE-826/1005; this strict relative-field and joint-correlation extension is a corollary, not a claim of independent rederivation of that monodromy machinery.

## Actual chronological Pell repetitions versus full-alphabet shuffles

**Scope.** Actual \(N=41^n\), \(T=5N/41\), fixed algebraic pin \(t=N10^{-80}\), \(U=K_0M\), \(K_j=M^jK_0M^{-j}\in SU(N)\). This is an order-sensitive corollary of the independently proved literal consecutive dense pair, relative Floquet phase independence and fixed-count order equidistribution. No estimate at the single native Pell product or at the prescribed Heisenberg scale is claimed.

### P1. The actual chronological word

In the exact covariance orientation,
\[
 W=K_0K_1\cdots K_{T-1}=U^TM^{-T}.
\]
The bare label matrix has order T, so \(M^T\) commutes with every Weyl (which span the full matrix algebra) and is scalar in the exact zero-character covariance normalization. Hence W is projectively \(U^T\). At every positive integer r, \(W^r\) is exactly r consecutive repetitions of the prescribed full interaction-picture period, using exactly r occurrences of each of the same T labelled kick factors.

For a fixed N, let \(Y_r\) be the uniform random ordering of these same r occurrences of every label. The alphabet contains the actual proven dense pair \(K_0,K_1\); thus its subgroup closure is SU(N). The fixed-count theorem with r occurrences each, count ratio \(1/T\) and fixed T, gives \(Y_r\Rightarrow\) Haar SU(N) as \(r\to\infty\). Distinct words are not asserted distinct operators for the full T-label alphabet (freeness was proved for suitable subsets).

By exact native relative Floquet phase independence, for fixed N the phase ratio vector \((\lambda_i/\lambda_N)_{i<N}\) of U is multiplicatively nonresonant. Taking all powers T preserves nonresonance. Therefore the phase ratio vector of \(W^r\) equidistributes on the full \(\mathbb T^{N-1}\) in Cesàro average as \(r\to\infty\). Its unordered rotation-invariant spectral distribution is exactly the law of N independent uniform circle phases, modulo a common rotation. In contrast the shuffle tends to CUE for phase-invariant observables (Haar SU(N) and U(N) project identically to PU(N)). For example the Cesàro chronological mean of \(|\operatorname{Tr}W^r|^2\) is N, whereas the shuffle mean tends to 1. This is an actual order-specific difference, not an arbitrary substitute alphabet.

### P2. Exact canonical time-average law and its limitation

For iid uniform \(z_j\), put \(p_m=\sum_{j=1}^N z_j^m\) for positive integer m. Rotation-invariant joint moments equal those of the native chronological Cesàro law above. Then
\[
 \mathbb E|p_m|^2=N,\qquad
 \operatorname{Cov}(|p_m|^2,|p_n|^2)=N(N-1)\mathbf1_{m=n}.             \tag{1}
\]
Indeed the off-diagonal terms of \(|p_m|^2-N\) are ordered edges \(i\to j\), \(i\ne j\), each with Fourier exponent vector \(m(e_i-e_j)\). Two such nonzero edge vectors from positive m,n can sum to zero only if m=n and the second edge reverses the first. There are \(N(N-1)\) choices; any other character integrates to zero. This argument permits repeated powers and does not assume independence of distinct p_m.

For canonical \(f(s)=16(1-4|s-3/2|)_+^2\), \(V_N(Q)=N^{-2}\sum_{m\ge1}f(m/N)|\operatorname{Tr}Q^m|^2\), the exact chronological Cesàro mean and variance at fixed N thus are
\[
 \mu_N=N^{-1}\sum_m f(m/N),\qquad
 \sigma_N^2=\frac{N-1}{N^3}\sum_m f(m/N)^2.
\]
Consequently \(\mu_N\to8/3\), \(\sigma_N^2=O(N^{-1})\). The shuffled Haar mean is exactly the same \(\mu_N\), since every nonzero canonical weight has m>N and Haar \(\mathbb E|\operatorname{Tr}Q^m|^2=\min(m,N)\); its variance is also \(O(N^{-1})\) by the independently proved cumulant calculation. In particular the two quite different time-phase/spectral laws share the same iterated large-N canonical concentration at high clocks. For fixed N the chronological law is a Cesàro law, not ordinary pointwise convergence in r; the variance is about the Cesàro mean. An equivalent statement for selected diagonal random times uses r uniform in \(\{1,\ldots,R_N\}\), with R_N chosen large enough to approximate the first two Cesàro moments. The same low-clock discrepancy remains, independently of this high-clock coincidence.

### P3. Robust operator separation under the same literal labelled counts

By actual simple native spectrum, the commutant algebra \(\mathcal D_U\) is the diagonal algebra in a U-eigenbasis. Let P be its orthogonal projection in normalized Hilbert-Schmidt norm \(\|X\|_{2,N}^2=N^{-1}\operatorname{Tr}X^*X\). Every chronological \(W^r\) belongs to its unitary subgroup. For Haar SU(N), invariance of a column under left multiplication and its unit norm give \(\mathbb E|Y_{jj}|^2=1/N\), hence
\[
 \mathbb E\|P Y\|_{2,N}^2=1/N.
\]
For each N one may therefore take any sufficiently large r = r_N so that the same expectation for the shuffle \(Y_r\) is at most 2/N. By Markov, \(\|P Y_{r_N}\|_{2,N}\to0\) in probability. Consequently
\[
 \operatorname{dist}_{2,N}(Y_{r_N},\mathcal D_U)\to1,\qquad
 \operatorname{dist}_{2,N}(Y_{r_N},\mathcal D_U\cap U(N))\to\sqrt2
\]
in probability. The first squared distance is \(1-\|PY\|_{2,N}^2\). The second squared distance is exactly \(2-2N^{-1}\sum_j|Y_{jj}|\), by independent optimal diagonal unit phases, and is bounded between \(2-2\|PY\|_{2,N}\) and 2. In both cases the deterministic native chronological product has distance identically zero. The random shuffle of the same full-alphabet counts cannot be a uniformly accurate operator surrogate for prescribed chronology at these selected lengths.

### P4. Exact chronological recurrence and complete canonical separation

At each fixed N, simultaneous projective recurrence for the powers of W gives an unbounded sequence of r for which \(\inf_{|c|=1}\|W^r-cI\|_{\rm op}\) tends to zero. This requires no quantitative Diophantine estimate: pigeonhole on the compact diagonal phase torus gives arbitrarily close returns, with unbounded indices by nonresonance (or a finite exact period gives its multiples). On this subsequence choose r_N sufficiently far that the chronological \(V_N\) differs from \(V_N(I)=\sum_m f(m/N)\) by at most \(1/N\). At each fixed N this is possible by continuity and phase invariance. Also require r_N large enough that the shuffled first and second canonical moments differ from Haar by at most \(1/N\) each, and the projection expectation of §3 is at most \(2/N\); all hold eventually by full-alphabet fixed-count equilibration.

Along the literal tower:
\[
 \frac{V_N(W^{r_N})}N\longrightarrow 8/3,\qquad
 V_N(Y_{r_N})\longrightarrow 8/3\quad\text{in probability}.
\]
The second follows from Haar mean, variance and the selected moment errors (the mean is bounded). The two products have the identical literal full-Pell alphabet and identical multiplicity r_N for **every** label, with only order changed. No growth bound on r_N, or assertion for one period r=1, follows. Together with §2, this shows both that a correct high-clock time-averaged canonical value is possible for non-CUE spectra, and that no exact-count Haar theorem can by itself settle the original native chronological canonical statistic.

## Linear independence of distinct literal intensities

**Scope.** A concise algebraic corollary of the imaginary-time witness in FM-008 and its Lindemann--Weierstrass transfer. FM-008 already proves transcendence of each individual nonzero-power squared trace for odd \(7\nmid N\); TRACE-382 gives finite-dimensional algebraic-independence rank in its certified dimensions, and TRACE-661 gives field rank of consecutive and other trace blocks. The assertion here is *arbitrarily long finite algebraic linear independence* of the distinct positive-time intensities, including the constant. It is stronger in that particular linear sense, not a further transcendence-degree claim. No metric lower bound, asymptotic independence, or canonical BGS limit is claimed.

**Theorem.** For the original literal \(U_N(t)=e^{itA_N}M_N\) at any odd \(N\ge3,\ 7\nmid N\) and each nonzero real algebraic \(t\) (in particular \(t=N10^{-80}\), \(N=41^n\)), the family
\[
             \{1\}\cup\{|\operatorname{Tr}U_N(t)^m|^2:m=1,2,\ldots\}
\]
is linearly independent over \(\overline{\mathbb Q}\). Thus every finite nonzero algebraic linear combination of distinct positive-time squared traces is transcendental. In particular the original full weighted canonical \(V_N\), whose support contains positive clocks and whose nonzero weights are rational at integer \(m,N\), is transcendental at every \(N=41^n\); it is never exactly \(8/3\) at such a finite dimension. The conclusion does not exclude convergence to that or any algebraic limit.

**Proof.** Extend the operator analytically in the complex variable \(z\), and for \(m\ge1\) set
\[
 F_m(z)=\operatorname{Tr}(e^{izA_N}M_N)^m\
               \operatorname{Tr}(e^{izA_N}M_N)^{-m}.
\]
For real z the operator is unitary, so this equals the squared absolute trace. The inverse is \(M_N^{-1}e^{-izA_N}\); by resolving the algebraic Hermitian \(A_N\) into algebraic spectral projectors for its distinct real algebraic eigenvalues, both factors and their product are finite exponential polynomials \(\sum_j c_j e^{iz\beta_j}\) with algebraic coefficients and real algebraic frequencies. This is the exact analytic transfer class used in FM-008 and FM-010, independently of the clock size.

Write the distinct generator eigenvalues in increasing order \(a_1<\cdots<a_N\). The same nonzero-principal-minor imaginary-time root asymptotic of FM-008 says that as \(s\to+\infty\) the eigenvalues of \(U_N(-is)\) have the asymptotics
\[
 \Lambda_j(s)=d_j e^{s a_j}(1+o(1)),\qquad d_j\ne0 .
\]
This is a fixed N statement and supplies no uniform error in N. At any fixed positive m the leading term of \(\operatorname{Tr}U_N(-is)^m\) is the largest-root term \(\Lambda_N^m\), uniquely largest in modulus order, whereas the leading term of the negative-power trace is \(\Lambda_1^{-m}\), uniquely largest in inverse modulus order. Hence
\[
 F_m(-is)= (d_N/d_1)^m e^{s m(a_N-a_1)} (1+o(1)).
\]
Since \(a_N-a_1>0\), the exponential growth rates are strictly ordered by m.

Suppose \(\sum_{m\in J} c_m F_m(t)+c_0=0\) at a nonzero real algebraic t, where J is a nonempty finite set of distinct positive integers, the \(c_m,c_0\) are algebraic, and at least one \(c_m\ne0\). Let \(m_*\) be the largest index with nonzero coefficient. The growth asymptotic shows
\[
 e^{-s m_*(a_N-a_1)}
       \big(\sum_{m\in J}c_m F_m(-is)+c_0\big)
       \longrightarrow c_{m_*}(d_N/d_1)^{m_*}\ne0 .
\]
Thus the finite entire exponential polynomial is not identically zero. Group equal algebraic frequencies and evaluate at the stipulated t; the remaining exponentials have distinct algebraic exponents \(it\beta_j\) and are linearly independent over algebraic numbers by the same Lindemann--Weierstrass theorem used by FM-008. It therefore cannot vanish. The case of just a nonzero constant is immediate. This proves arbitrary finite linear independence.

**Boundary.** The exact canonical exclusion is substantive only at finite dimensions and is an algebraic continuation of an already available nonconstancy mechanism. No lower bound on \(|V_N-8/3|\) at the asymptotic scale follows, and the actual canonical limit remains open. We do not replace the unmeasured physical trace interference with a torus average or claim that algebraic differentness entails appreciable separation.
