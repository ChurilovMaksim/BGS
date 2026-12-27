# Sharp homogenized Haar gap at growing balanced degree and genuine weak Heisenberg Haar convergence

**Registry:** BGS-TRACE-1750. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**New result, 27 December 2026.** This is a degree-growing extension of the *native compatible conditional* critical effective-channel law. It proves an actual gap for the homogenized critical generator in the whole balanced Haar complement, and consequently a growing-degree Haar moment result on Heisenberg clocks in a vanishing dimensionless-kick range. The norm is Hilbert–Schmidt **operator** norm of the full conditional degree-\(r\) superoperator. This is not a relative/strong Weingarten or all-genus expansion at Heisenberg time, not unnormalized trace-norm convergence for growing dimension, not the fixed physical \(t=10^{-80}\) asymptotic, and not pinning. We use the \(41\)-power tower and the exact native score table; the representation-theoretic and Bell-overlap ingredients are more general but no arbitrary odd-modulus arithmetic orbit estimate is assumed.

## 1. Statement

Use the notation of critical-window-effective-channel.md and growing-degree-critical-effective-law.md. For \(p=41,N=p^n\) and each integer \(r\ge1\), let \(\rho_r(U)=\operatorname{Ad}(U^{\otimes r})\), \(\mathcal K_r=\operatorname{End}((\mathbb C^N)^{\otimes r})\) in normalized Hilbert--Schmidt norm, \(D=\rho_r(M_N)\), and let \(P_{N,r}\) be the Haar-orthogonal projection onto the invariant operators of \(\rho_r\). Denote
\[
  C_v X=[\sum_{i=1}^r W_v^{[i]},X],\qquad
  G_{N,r}=\sum_v c_v C_v^*C_v,\qquad
  \bar G_{N,r}=\frac1{P_n}\sum_{j=0}^{P_n-1}D^jG_{N,r}D^{-j}.
\]
Here \(P_n=5p^{n-1}\), \(c_v=\frac12|g_v|^2+\sum_{u:Tu=v}\operatorname{Re}(\overline{g_v}g_u)>0\) are the exact native dimension-independent weights from the critical Schur memory proof, with sum \(c_*=\sigma_g^2/2\), \(\sigma_g^2=1650797/4000000\). The complete average is over the actual bare period \(D^{P_n}=I\). The generator is positive self-adjoint and its Haar invariants are zero vectors.

Let \(\lambda_*\) be the precise conductor-one rate from critical-window-effective-channel.md §5/critical-two-copy-norm-profile.md, with
\[
    \lambda_*=\sigma_g^2(1-\rho_*),\qquad
    \rho_*=\max_{a\ne0} r_N(a),\qquad
    .068170<\lambda_*<.068172,
\]
where the actual maximizing nonzero labels are of conductor 41 and the primitive reduction is in the orbit \(\{\pm T^j(19,0):0\le j<5\}\). The bound on \(\lambda_*\) and maximizer were checked by exact finite rational cosine intervals; this result uses that previously established one-body computation.

**Theorem A (sharp general-degree gap).** With a fixed absolute constant C independent of r,N,
\[
 \boxed{
 \lambda_*-Cr^2 N^{-1/6}\ \le\
 \lambda_{N,r}:=\min_{\substack{\|X\|_2=1\\X\perp\operatorname{ran}P_{N,r}}}
               \langle X,\bar G_{N,r}X\rangle
 \ \le\ \lambda_* . }                                                   \tag{1}
\]
In particular \(\lambda_{N,r}\to\lambda_*\) uniformly along every \(r=o(N^{1/12})\). The lower bound is useful in this range; it need not be positive for very large r. The upper is an exact eigenvector comparison for each r. This theorem concerns the full Haar complement; it is not restricted to zero total Weyl label or to an individual irrep.

**Theorem B (growing-degree critical norm profile and above-critical weak Haar).** For fixed \(0<a<A<\infty\), let \(aN\le m\le AN\), \(X_N=N\beta_N^2\), real \(\beta_N\), and regard the exact deckwise degree-r moment \(\mathcal M^{(r)}_{h,m}\) of the native separate compatible lift fibre. If \(X_N=O(1)\), \(r=o(N^{1/16})\), then uniformly every h and these times,
\[
               \|\mathcal M^{(r)}_{h,m}-P_{N,r}\|_{2\to2}
                                  =e^{-m\beta_N^2\lambda_*}+o(1).
                                                                         \tag{2}
\]
Moreover in the growing range
\[
                   X_N\to\infty,\qquad X_N r_N^2=o(N^{1/8}),              \tag{3}
\]
the same true compatible degree-\(r_N\) channels satisfy
\[
     \sup_{h,\ aN\le m\le AN}\|\mathcal M^{(r_N)}_{h,m}-P_{N,r_N}\|_{2\to2}
                             \longrightarrow0 .
\]
This is a genuine weak-norm growing-degree Haar result at Heisenberg time, not an inference from a degree-two moment. For example \(\beta=N^{-a_0}\) with \(7/16<a_0<1/2\), \(r=\lfloor N^\gamma\rfloor\) and \(0<\gamma<a_0-7/16\) meet (3). These \(\gamma\)'s describe a sufficient power range, not an asserted optimal degree scaling. No relative individual Haar-entry accuracy is asserted.

## 2. Uniform Bell projections on shared legs

Vectorize \(\mathcal K_r\) as \(\mathcal H^{\otimes r}\otimes\overline{\mathcal H}^{\otimes r}\), \(\mathcal H=\mathbb C^N\), using its normalized Hilbert--Schmidt identification. Label left slots by \(i=1,\ldots,r\) and right conjugate slots by \(j=1,\ldots,r\). Let
\(\Omega=N^{-1/2}\sum_{a=1}^N e_a\otimes\overline{e_a}\), and \(\Omega_v=(W_v\otimes I)\Omega\). The \(N^2\) normalized vectors \(\Omega_v\) form an orthonormal basis of a left/right pair by normalized Weyl orthogonality. For a finite subset \(K\) of ordinary Weyl labels let \(P_{ij}^K\) be the projection to the span \(\{\Omega_v:v\in K\}\) on pair \((i,j)\), tensored with identity on every unused slot; write \(P^0_{ij}\) for \(K=\{0\}\).

For a fixed left index i and distinct right indices j,k,
\[
                \|P_{ij}^K P_{ik}^K\|\le |K|/N .                        \tag{4}
\]
Here is the normalized rank check, including entanglement with all other slots. For each v introduce the isometry \(E_{ij,v}\) from the tensor product of the other \(2r-2\) slots which inserts \(\Omega_v\) in the pair \((i,j)\). Two such isometries on the same pair have orthogonal ranges when their Weyl labels differ. For different pairs sharing i, the operator \(E_{ij,v}^*E_{ik,u}\) contracts the common maximally entangled vector factor. Concretely, the unused input on \(\bar{\mathcal H}_j\) is mapped to the unused output on \(\bar{\mathcal H}_k\) by a matrix of the form \(N^{-1}\) times a unitary (the transpose/conjugate of a product of the indicated two Weyl matrices). To see this directly, expand \(\Omega_v=N^{-1/2}\sum_{a,b}(W_v)_{ab}\, e_a\otimes\overline{e_b}\): contraction over the shared left index gives the matrix \(N^{-1}\sum_a\overline{(W_v)_{ab}}(W_u)_{ac}\) up to transpose from the swapped input/output order. Its operator norm is exactly \(1/N\). All additional unused tensors are simply permuted/retained by identity, so the same bound holds in the presence of arbitrary entangled spectator inputs.

Define the isometric row \(E_{ij}=\bigoplus_{v\in K}E_{ij,v}\), mapping the orthogonal direct sum of \(|K|\) copies of the unused-slot space onto the range of \(P_{ij}^K\). Thus \(P_{ij}^K=E_{ij}E_{ij}^*\). Each block of the cross map \(E_{ij}^*E_{ik}\) has operator norm \(1/N\). For any vector of \(|K|\) input components \((u_b)\), Cauchy--Schwarz bounds the norm of each output component by \(\sqrt{|K|}\|u\|/N\). Summing those \(|K|\) squared output bounds gives \(\|E_{ij}^*E_{ik}\|\le |K|/N\). Inserting the two isometries proves (4). In particular the bound is \(|K|/N\), not \(|K|^2/N\) and not a bound in dimension \(N^{2r}\).

For fixed i, stack all \(r\) such isometries as a single row. The diagonal blocks of the row Gram have norm one and the off-diagonal blocks have norm at most \(|K|/N\). Cauchy--Schwarz on the component norms, or its elementary scalar row-sum bound, yields
\[
 \left\|\sum_{j=1}^r P_{ij}^K\right\|\le1+(r-1)|K|/N,\qquad
 \sum_{i,j=1}^r P_{ij}^K\le [r+r(r-1)|K|/N]I .
                                                                         \tag{5}
\]
No projection-pair commutation is assumed. The proof bounds sharing a left index; there is no need to estimate all \(\binom{r^2}{2}\) pairs, most of which can commute on disjoint factors.

## 3. Exact full Weyl Casimir floor

Consider the **auxiliary** full finite Weyl average
\[
           \mathcal C_{\rm all}=\frac1{N^2}\sum_{v\in(\mathbb Z/N)^2}
                                         C_v^* C_v .
\]
It is not the native orbit average; it is used only for the following reference inequality. On the vectorized space, each \(C_v\) is the sum of its r left and r negative right multiplication factors. Expanding its square and averaging over all modular Weyls gives the exact identity
\[
 \mathcal C_{\rm all}
  =2r I+\frac2N\left(\sum_{i<i'}S^{LL}_{ii'}
                       +\sum_{j<j'}S^{RR}_{jj'}\right)
                                      -2\sum_{i,j=1}^r P^0_{ij}.         \tag{6}
\]
The two types of S are the ordinary slot swaps on the corresponding left or conjugate-right tensor group. To verify the coefficients: a same-side mixed average is \(N^{-2}\sum_v W_v^*\otimes W_v=\mathrm{Swap}/N\), by exact Weyl orthogonality; its conjugate/right version gives the same selfadjoint swap. Averaging the opposite pair yields \(P^0_{ij}\), because in the paired left/right Weyl chart conjugation character averaging is one on the zero label and zero on every other label. Squaring the signs gives all \(2r\) diagonal units and each pair contributes twice its real part. Weyl scalar rephasing in the standard modular-half convention cancels inside every squared/pair term. This is valid for any finite r, independently of whether a particular permutation basis of Haar invariants is linearly independent.

On the Haar complement the full Casimir has the uniform rigorous spectral floor
\[
                       \mathcal C_{\rm all}\ge2 I .                     \tag{7}
\]
For completeness, use the standard compact \(U(N)\) highest-weight classification of finite-dimensional unitary irreducibles \(\lambda_1\ge\cdots\ge\lambda_N\in\mathbb Z\). The normalization can be verified directly instead of importing an unexplained metric factor. The Weyl matrices divided by \(\sqrt N\) are an orthonormal basis for ordinary matrix HS inner product (not normalized trace). Let \(C_A\) denote the complexified Lie differential on the internal representation. By a change of orthonormal matrix basis the full average is 
\[
                      \mathcal C_{\rm all}
                          =N^{-1}\sum_{i,j=1}^N C_{E_{ij}}C_{E_{ji}} .
\]
The order of the two factors can be interchanged in the sum by relabelling. The quadratic Lie-algebra element is central: one may verify its bracket with each \(E_{ab}\) by substituting \([E_{ab},E_{ij}]=\delta_{bi}E_{aj}-\delta_{ja}E_{ib}\), where the two sums cancel after relabelling. On an irreducible highest-weight vector, raising operators \(C_{E_{ij}}\) for \(i<j\) annihilate it, so the combined two off-diagonal products act by their bracket \(\lambda_i-\lambda_j\); diagonal products contribute \(\lambda_i^2\). Thus the scalar eigenvalue is exactly
\[
        \frac1N\left(\sum_i\lambda_i^2+\sum_{i<j}(\lambda_i-\lambda_j)\right)
       =\frac1N\sum_{i=1}^N\lambda_i(\lambda_i+N+1-2i).                  \tag{8}
\]
This is also the conventional normalized quadratic Casimir formula for U(N); see [Lemoine–Maïda, *The central heat trace on large compact classical groups*, arXiv:2511.08288v2, Table 1](https://arxiv.org/pdf/2511.08288) with its stated metric normalization. The direct computation fixes the factor \(1/N\) here.

Since the original balanced representation is trivial under scalar unitaries, every occurring highest weight has \(\sum_i\lambda_i=0\). A nontrivial such weight has at least one positive and one negative integer, so \(\sum_i\lambda_i^2\ge2\). Its ordered partial sums \(S_k=\sum_{i=1}^k\lambda_i\) satisfy \(S_k\ge1\) for \(1\le k<N\): a nonpositive prefix would force \(\lambda_k\le0\), hence all suffix entries nonpositive; the total zero would force both sums zero, then all suffix entries zero and all prefix entries nonnegative with zero sum, contradicting nontriviality. The linear part in (8) equals \(2\sum_{k=1}^{N-1} S_k\) since the total sum is zero. It is at least \(2(N-1)\). Hence (8) is at least 2 on every nontrivial balanced irrep. Complete reducibility of the unitary finite-dimensional representation identifies its trivial part with precisely the Haar invariant space; this proves (7) for **every** balanced degree. There is no estimate on the number, dimensions, or decomposition multiplicities of these irreps.

In (6) each same-side swap has norm one, and their total count is \(r(r-1)\). Consequently, for every unit vector orthogonal to Haar invariants,
\[
            \left\langle X,\sum_{i,j}P^0_{ij}X\right\rangle
                           \le r-1+\frac{r(r-1)}N .                     \tag{9}
\]
This is the sharp missing constraint on how many zero Bell pairings can occur in an arbitrary vector outside the collective Haar commutant. It cannot be obtained by counting the number of basis vectors individually invariant under two copies.

## 4. Apply to the actual weighted full-period bare orbits

Define the fixed scalar potential
\[
  R_N(a)=c_*^{-1}\sum_v c_v\,\frac1{P_n}\sum_{j=0}^{P_n-1}
                           \Re e_N([T^jv,a]).
\]
By the native rank-one analysis, \(R_N(0)=1\), \(R_N(a)\le\rho_*\) for every nonzero a, and the maximum is attained by the exact low-conductor orbit above. Every native seed has both split coordinates units at p, so for additive order \(p^s\), \(s\ge2\), the actual untwisted complete stationary count gives an absolute bound \(|R_N(a)|\le 17/p^{\lfloor s/2\rfloor}\) (even \(2/P_{\lfloor s/2\rfloor}\) is available). All \(c_v>0\), so their weighted average preserves these pointwise bounds.

Expand the actual \(c_*^{-1}\bar G_{N,r}\) as a \(2r\)-leg collective commutator square over full bare periods. Write \(V_{ij}\) for its opposite-side real potential in the paired \(i,j\) chart. In this chart, it is the diagonal operator with eigenvalues \(R_N(a)\) on \(\Omega_a\), tensored with identities on the other legs: left multiplication by \(W_v^*\) and right multiplication by \(W_v\) is a pure Weyl conjugation once those two legs are paired. On distinct slots the same interpretation is obtained by the fixed right slot permutation. Each one of these chart operators is exact, with no simultaneous diagonalization claim. The two same-side mixed Weyl families for every pair have full-period operator norm at most
\[
              \eta_N=O(((1+n)/N)^{1/4})
\]
by the already audited restricted additive-energy estimate on each primitive split seed and its \(N\)-dimensional mixed Weyl blocks. They act by identity on all unused slots, so their norms are independent of r. Hence in quadratic form
\[
                 c_*^{-1}\bar G_{N,r}
                  \ge 2r I-2r(r-1)\eta_N I
                                         -2\sum_{i,j} V_{ij}.            \tag{10}
\]

Set \(S_n=\lfloor n/3\rfloor\), \(K_n=(\mathbb Z/N)^2[p^{S_n}]\), the additive \(p^{S_n}\)-torsion including zero, and let \(P_{ij}^{K_n}\) be as in §2. Its cardinality is \(p^{2S_n}\). Write
\[
       b_n=17/p^{\lfloor(S_n+1)/2\rfloor}=O(N^{-1/6}),\quad
       \delta_n=|K_n|/N\le N^{-1/3}.
\]
For every paired potential the scalar bounds on its own Bell chart imply the valid quadratic inequality
\[
       V_{ij}\le b_n I+\rho_*P_{ij}^{K_n}
                                      +(1-\rho_*)P^0_{ij}.              \tag{11}
\]
Indeed on the complement of \(K_n\), \(R_N(a)\le b_n\); on its nonzero labels, \(R_N(a)\le\rho_*\); at zero, \(R_N(0)=1\). This estimate deliberately permits extra \(b_n\) on the low labels. It does not impose a uniform limit \(R_N(a)\to0\) for all nonzero a (which would contradict the exact positive conductor-one maximal mode).

Summing (11) and applying (5),(9), for unit \(X\) orthogonal to Haar invariants,
\[
 \begin{split}
 \left\langle X,\sum_{ij}V_{ij}X\right\rangle
   &\le r^2 b_n+\rho_*[r+r(r-1)\delta_n]
                    +(1-\rho_*)[r-1+r(r-1)/N]\\
   &= r-(1-\rho_*)+ O\big(r^2(b_n+\delta_n+N^{-1})\big).
 \end{split}
\]
Insert into (10) and multiply by \(c_*=\sigma_g^2/2\). Since \(\eta_N=O(n^{1/4}N^{-1/4})=O(N^{-1/6})\) for all sufficiently large n, this gives the lower inequality in (1), with an absolute constant independent of r. This uses neither number- or size-weighted counting of high irreducible representations nor treating the \(r^2\) paired charts as commuting.

For the exact upper, choose the one-body maximizing conductor-one Weyl \(Y=W_a\) with \(a=(N/41)(19,0)\), and embed \(X=Y\otimes I^{\otimes(r-1)}\). Its normalized HS norm equals one. It is orthogonal to all Haar invariants because its Haar group average is the tensor embedding of the traceless one-copy Haar average, zero. This argument does not require the Haar commutant permutation basis even for r>N. Both \(C_v\) and \(C_v^*\) preserve the subspace \(Y\otimes I^{\otimes(r-1)}\) (where Y varies), so the averaged generator on that subspace is the one-body generator. Thus \(X\) is an exact eigenvector of \(\bar G_{N,r}\) with eigenvalue \(\lambda_*\) at every N. This proves the upper and completes Theorem A.

## 5. Genuine growing-degree Heisenberg Haar in weak operator norm

The raw critical effective law of growing-degree-critical-effective-law.md, equation (1), has the following explicit error bound, with \(L=\lceil N^{3/4}\rceil\):
\[
 C\big[r^2\beta^2+mr^3|\beta|^3+q^{m-1}
       +m r^4\beta^4 L+m\beta^2 r^2 N^{-1/8}+\beta^2r^2 L\big].            \tag{12}
\]
It compares the actual complete conditional operator \(\mathcal M^{(r)}_{h,m}\) to \(e^{-m\beta^2\bar G_{N,r}}D^m\rho_r(W_{Jh})\). Although its critical theorem was stated for \(N\beta^2\) bounded to describe one application, direct inspection of its proof shows (12) in fact only requires \(r|\beta|\le b_0\) (Taylor and fixed Q gap) and \(\beta^2r^2L\le1\) (one noncommuting block bound). The entire memory sum error is absolute step-by-step, chronological products and positive exponential comparisons are contractions, and the homogenization error is telescoped against contractions. **There is no exponential \(e^{Cm\beta^2}\) loss hidden in that proof**, so (12) is usable when the total kinetic time \(m\beta^2\) grows, subject to the same explicit error budget. The term \(m\beta^2r^2N^{-1/8}\) already records the block-average error at longer kinetic time.

Both \(D^m\) and the true deck-closing \(\rho_r(W_{Jh})\) are unitary and fix Haar on both sides. The positive selfadjoint generator annihilates Haar, and its orthogonal complement is reducing. Therefore the distance of the comparison from Haar in operator norm is **exactly** \(e^{-m\beta^2\lambda_{N,r}}\) at every m,h. This is in contrast to an unsupported assertion that the full generator is a scalar on all copies.

If \(X_N=N\beta^2=O(1)\), \(r=o(N^{1/16})\), (12) tends to zero by the earlier degree-dependent proof, and (1) gives \(\lambda_{N,r}\to\lambda_*\). Multiplying by the bounded \(m\beta^2\) justifies (2) uniformly. If (3) holds put \(Y_N=X_N r^2\). At \(aN\le m\le AN\) with positive fixed a, the six terms of (12) are respectively bounded by constants times
\[
      Y_N/N,\quad Y_N^{3/2}/\sqrt N,\quad q^{aN-1},
      \quad Y_N^2 N^{-1/4},\quad Y_N N^{-1/8},
      \quad Y_N N^{-1/4}.
\]
All tend to zero when \(Y_N=o(N^{1/8})\). This implies \(r|\beta|=\sqrt{Y_N/N}\to0\) and \(\beta^2r^2L=O(Y_NN^{-1/4})\to0\), so the prerequisites of the analytic estimate are met. Moreover \(r^2 N^{-1/6}=Y_N N^{-1/6}/X_N\to0\), as \(X_N\to\infty\), so (1) gives eventual uniform spectral gap at least \(\lambda_*/2>0\). The comparison's distance \(e^{-m\beta^2\lambda_{N,r}}\le e^{-a X_N\lambda_*/2}\) therefore tends to zero. This proves genuine growing-degree weak Haar in the specified Heisenberg range, as claimed. For the example \(\beta=N^{-a_0}\) and \(r=N^\gamma\), the condition in (3) is \(1-2a_0+2\gamma<1/8\), i.e. \(\gamma<a_0-7/16\), and \(a_0<1/2\) ensures \(X_N\to\infty\).

The dimension \(d_r=N^{2r}\) grows, so operator norm \(o(1)\) alone does not establish a small ordinary trace norm or a small relative error in a matching individual Haar matrix coefficient (which could be of order \(N^{-r-|\pi|}\)). These quantitative gaps are not removed by calling the degree-\(r\) moment a design in a different norm. The actual conjugacy/gauge/endpoint conventions are fixed throughout; the result does not determine the separately pinned compatible characteristic.

## 6. Source and verification boundary

Pinned native inputs: the complete effective-channel derivation critical-window-effective-channel.md and its degree-tracked extension growing-degree-critical-effective-law.md; exact conductor-one minimum and two-copy value critical-two-copy-norm-profile.md; [TRACE-1609](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_coherent_magnetic_deck_factor_finite_floor.md) for the actual score table, bare period and variance; the audited F8 and long-orbit finite restricted-energy estimates for complete bare-orbit mixed Weyl norms. The general representation Casimir normalization is also cross-referenced to Lemoine–Maïda, arXiv:2511.08288v2 Table 1, but its formula and nontrivial balanced lower bound were directly derived here. There is no priority claim for the standard Lie classification or the elementary pair-projector overlap.

Finite verification targets: exact/integer tests of the highest-weight prefix-sum lower bound and minimum value for small balanced weights, explicit small-N vectorized Bell projections on shared slots (including multiple unused spectator slots), comparison of the full finite Weyl Casimir with the exact two-side swap/zero-pair identity (6), and its finite nonzero spectrum. A narrowly scoped Lean kernel may formalize the arithmetic implication in (8), rather than claim that the full representation-theoretic theorem or native analytic gap is Lean-proved when only the arithmetic is checked. Independent complete proof audits and final-SHA merge checks remain necessary.
