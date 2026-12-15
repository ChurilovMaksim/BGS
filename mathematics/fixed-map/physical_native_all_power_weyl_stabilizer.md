# Projective Weyl translations do not stabilize any nonzero physical power outside seven

**BGS-TRACE-782.** Fix the original odd-dimensional, zero-character model
\[
 U_N(t)=e^{it A_N}M_N,\qquad
 D_{q,p}f(x)=e_N\big(q(x+p/2)\big) f(x+p),\qquad e_N(v)=e^{2\pi i v/N},
\]
where the labels and midpoint of \(D_{q,p}\) are modular, and \((A_N,M_N)\) are those of the [fixed model](fixed_model_symmetry_theorem.md). The physical value is \(t=N10^{-80}\). We allow any nonzero real algebraic \(t\), always with the same \(A_N\) and \(M_N\).

**Theorem.** For every odd \(N\ge3\), \(N\ne7\), and every integer \(m\ne0\), if
\[
 D_v U_N(t)^m D_v^{-1}=c\,U_N(t)^m
\]
for a scalar \(c\), then \(v=0\) modulo \(N\) and \(c=1\). At \(N=7\), the label stabilizer is the entire modular Weyl group if \(3\mid m\), and only the zero label otherwise; in either case the stabilizing phase is \(c=1\).

For \(7\nmid N\) and for \(N\in\{21,35,49,63\}\), the conclusion holds more generally for invertible algebraic-entry matrices in place of \(D_v\): such a matrix must be scalar. No statement about all complex commuting matrices, or about all Weyl normalizers in the other seven-divisible dimensions, is made.

## 1. Algebraic time transfers identities, not estimates

It is enough to take \(m>0\), since the equation for an inverse yields the equation for the positive power with reciprocal phase. Take an invertible matrix \(X\) with algebraic entries and suppose
\[
 XU_N(t)^mX^{-1}=c\,U_N(t)^m .
\]
Determinants give \(c^N=1\). The matrices \(A_N\) and \(M_N\) have algebraic entries in the fixed metaplectic convention; a common scalar phase on \(M_N\) would cancel from the conjugacy relation. The distinct eigenvalues of \(A_N\) are real algebraic, and their spectral projectors are algebraic polynomials in \(A_N\) by interpolation, also when a projector has rank greater than one. Thus each entry of the difference of the two sides at a complex parameter \(z\) is a finite sum \(\sum_\nu d_\nu e^{iz\nu}\) with algebraic \(d_\nu,\nu\). Group equal \(\nu\). At the given nonzero algebraic \(t\) the resulting exponents \(it\nu\) are distinct algebraic numbers. [Lindemann–Weierstrass](https://arxiv.org/pdf/2306.14352v2), in the form already used in [FM-010](frozen_arithmetic_trace_rigidity.md), makes each coefficient zero. Hence the conjugacy holds for every complex \(z\).

In fact \(c=1\) already at \(z=0\). The bare Weyl action is the permutation \(T(q,p)=(3q+2p,4q+3p)\) in this convention, so
\[
 |\mathrm{Tr}\,M_N^m|^2
   = \mathrm{Tr}_{\rm HS}\operatorname{Ad}_{M_N^m}
   = \#\ker(T^m-I\bmod N)\ge 1.
\]
Taking the trace of the continued conjugacy at zero proves the assertion. This argument also recalls the bare nonvanishing input of FM-010; it gives no quantitative control of the conjugacy away from exact equality.

## 2. Dimensions with a full pivot flag

For \(7\nmid N\), [FM-008](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences) gives simple \(A_N\) and nonzero metaplectic principal minors in its eigenbasis. The [exact finite pivot certificates](finite_seven_spectral_pivots.md) give simple \(A_N\) and all leading principal minors in decreasing order for \(N=21,35,49,63\). The increasing-order flag follows from Jacobi's complementary-minor identity: for unitary \(M_N\) each principal minor is, up to multiplication by \(\det M_N\), the conjugate of the complementary one.

Now \(U_N(is)=e^{-s A_N}M_N\), \(s>0\). The leading-minor argument in FM-008 §4 gives pairwise distinct eigenvalue modulus scales for all sufficiently large \(s\), ordered by the eigenvalues of \(-A_N\). Therefore the \(m\)th powers of these eigenvalues are also distinct. A matrix commuting with \(U_N(is)^m\) commutes with \(U_N(is)\): each one-dimensional eigenspace of the power is already an eigenspace of the matrix. The identity theorem implies \([X,U_N(z)]=0\) for all complex \(z\). Evaluation and differentiation at zero give \([X,M_N]=[X,A_N]=0\). The [joint-commutant theorem FM-024](actual_seven_primary_commutant.md) gives that \(X\) is scalar.

For a finite raw-Weyl unitary normalizer the same conclusion applies **in these dimensions only**. All its conjugation phases on raw Weyls are \(N\)th roots because those Weyls have order dividing \(N\). The resulting intertwining equations are algebraic linear equations with one-dimensional solution space by irreducibility of the Weyl system. An invertible solution is therefore algebraic up to a nonzero common scalar, which is irrelevant to the conjugacy. Away from divisibility by seven one can alternatively deduce the all-power conclusion directly from FM-008's transcendental eigenvalue ratios, FM-010's nonvanishing, and FM-024. We do not count this earlier rigidity mechanism as part of the new tail argument.

## 3. Seven-divisible tail: a single supporting eigenline suffices

Suppose \(7\mid N\), \(N\ge49\). The [extreme-chain and nonzero cat contraction proofs in TRACE-779, §§2–3](physical_native_all_power_spectral_reflection.md) give a simple lowest eigenvalue \(a_{\min}\) of \(A_N\). Its unit eigenvector \(v_*\) is supported on exactly the \(N/7\) consecutive sites of the chain immediately to the right of \(1/2\): the eigenvector in that irreducible chain is strictly positive after a diagonal phase change. The same source gives \(d=\langle v_*,M_N v_*\rangle\ne0\) by the rank-one valuation argument inside this chain. These two inputs do not require a full spectral flag across the seven chains.

Put \(P=v_*v_*^*\). At this fixed \(N,m\), as \(s\to+\infty\), the spectral theorem and norm continuity of a fixed matrix power give
\[
 e^{sm a_{\min}}U_N(is)^m
 =\big(e^{-s(A_N-a_{\min}I)}M_N\big)^m
 \longrightarrow (P M_N)^m=d^{m-1}P M_N .
\]
The right hand side is a nonzero rank-one operator with range \(\mathbb C v_*\). By §1, a projectively commuting \(X\) commutes with this limit, hence preserves that line. For \(X=D_{q,p}\), the support shifts by \(-p\), so the proper consecutive support interval is invariant under that translation. Such an interval has exactly one oriented \(0\)-to-\(1\) boundary in the cyclic list of its indicators; invariance forces \(p=0\). With the shift gone, the modulation \(e_N(qx)\) must be constant on the support. The support contains two consecutive sites, giving \(q=0\) modulo \(N\). This proves the claimed all-power exclusion on the tail, even without any assertion about the complex commutant of the power.

At \(N=7\), the [maintained exceptional model](actual_seven_primary_commutant.md) has \(A_7=(9/10)I\). Modulo seven the eigenvalues of \(T\) are \(2,4\), each of order three, so the fixed-label space of \(T^m\) is the full label space when \(3\mid m\) and zero otherwise. The modular Weyl conjugation identity proves exactly the asserted stabilizer. This is a label statement about the exceptional model.

## 4. Finite axis check and boundary of the result

As a direct algebra check on the Weyl part of §2, commute first with \(A_N\). Raw Weyl conjugation multiplies each of its Fourier coefficients by the corresponding symplectic character. The two axes \((1,0)\), \((0,1)\) have nonzero coefficients for every odd \(N\ne7\); preserving them already forces the conjugating label to be zero. In the raw modular convention the coefficients, multiplied by \(4000\), are
\[
\begin{array}{c|cc}
 N &(1,0)&(0,1)\\ \hline
 3&1900-15i&-6-8i\\
 5&100-35i&-12-16i\\
 7&0&0\\
 9&100-30i&-12-16i\\
 \text{odd }N\ge11&200-20i&-12-16i .
\end{array}
\]
To obtain the finite rows, fold the Laurent coefficients modulo \(N\). Specifically, if \(r_4(k)\) is the \(k\)th coefficient of \(4(1-\cos(7\theta))(1+\cos\theta)\), its nonzero values are \(4,2,-2,-1,-1\) at \(0,\pm1,\pm7,\pm6,\pm8\), respectively. The horizontal coefficient is the sum over \(k\equiv1\bmod N\) of
\[
 100r_4(k)+2000\,\mathbf1_{\{|k|=7\}}-5i\big(r_4(k-1)-r_4(k+1)\big);
\]
the vertical coefficient is \((-3-4i)\sum_{k\equiv0\bmod N}r_4(k)\).
The support bounds \(|k|\le9\), \(|p|\le1\) imply there are no aliases **at these two coefficients** for odd \(N\ge11\). This claim does not require the entire symbol to be alias-free. The local finite guard `NativeAllPowerWeylStabilizerGuard.lean` was compiled with Lean 4.33.1 (source SHA-256 `b9ee349d17ced59e49039e62722108ab979326688ab17d738bdfa07925982815`); its two `decide` checks are for \(N=3,5,7,9,11,13,15,17,19,21,35\). It does not formalize either the analytic continuation or the extreme-chain argument. The axis check is not needed to replace either of them.

The new statement is an exact all-clock stabilizer exclusion, particularly for the actual seven-divisible tail where the bare modular permutations can have large fixed-label spaces. The bare closure kernel is already part of the [maintained arithmetic](frozen_arithmetic_trace_rigidity.md), while FM-010 and FM-024 give the one-clock and joint-commutant antecedents. Nothing here rules out increasingly accurate approximate symmetries, estimates signed Weyl covariance, or gives level statistics.

[Exact finite verification and scope](../../evidence/research/20261215_all_power_weyl_stabilizer/README.md).
