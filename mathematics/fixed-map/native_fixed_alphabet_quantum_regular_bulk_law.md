# Actual fixed-alphabet quantum bulk and the regular representation of the classical observation group

**Registry:** BGS-TRACE-2010. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** This is a fixed-alphabet quantum *spectral measure* theorem for the literal observations, not a norm gap on every exceptional vector. The exact balanced moment identification at fixed matching cosets applies to every admissible fixed odd \(K\ge3\), before any assumption of a classical gap. For sufficiently large fixed \(K\), the actual bulk gap is uniform over all cosets and affine labels, even if the cosets drift. No freeness or group presentation is assumed. The law concerns the actual observations of [TRACE-2001](native_fixed_residual_alphabet_discrete_group_barriers_and_conditional_gap_criterion.md), not the single deterministic unmarked word.

## 1. Statement

Fix \(K\) and odd \(N\to\infty\) with \(K\mid N\). For \(j=0,1,2\), let \(V_{j,N}\) be the actual one-body observation generators: \(Z^{N/K}\) and its one/two chronological conjugates, including the intervening prescribed one-body translations. Let \(\xi_N\in[0,1/K]^2\) be their exact low physical coset offsets. In fixed order use the same maps as the fixed-symbol Egorov convention, and denote the corresponding time-\(1/K\) classical maps by \(g_j(\xi_N)\). Equivalently one can use the opposite group throughout, consistently under pullbacks. These are real-analytic volume-preserving maps of the connected two-torus. Let \(\Gamma_\xi=\langle g_0(\xi),g_1(\xi),g_2(\xi)\rangle\) be the countable image *as actual maps*, including any relations; a word is an identity only if its actual map is the identity. Write \(\lambda_\xi\) for the left regular representation, \(\tau_\Gamma(A)=\langle \delta_e,A\delta_e\rangle\).

For fixed \(p,q\ge0\), \(p+q\ge1\), put \(d_N=N^{p+q}\), \(R_{p,q}(V)=V^{\otimes p}\otimes\bar V^{\otimes q}\). For each \(c=(c_0,c_1,c_2)\bmod K\) define the chronological observation projections in one comparison frame and their positive average:
\[
 \begin{aligned}Q_{j,N}&=K^{-1}\sum_{a=0}^{K-1}e_K(-c_ja)R_{p,q}(V_{j,N}^{a}),\\
 T_N&=\tfrac13(Q_{0,N}+Q_{1,N}+Q_{2,N}),\qquad
 S_N=Q_{2,N}Q_{1,N}Q_{0,N}.\end{aligned}
\]
Thus \(S_N\) has the true two-step survival singular values (moving back the deterministic chronological unitaries leaves singular values unchanged). Define the group-side \(Q_{j,\Gamma},T_\Gamma,S_\Gamma\) by the same formulas with \(\lambda_\xi(g_j(\xi))\) in place of \(R_{p,q}(V_{j,N})\). When \(c=0\) the group average is \(\lambda_\xi(\mu_\xi)\), for \(\mu_\xi=(3K)^{-1}\sum_{j,a}\delta_{g_j(\xi)^a}\). All the group and finite-dimensional cyclic averages are orthogonal projections.

**A. Exact joint law at matching fixed cosets (in particular zero cosets).** Suppose \(\xi_N=\xi\) exactly on the dimension sequence. In every fixed balanced degree \(p=q=r\ge1\), for each fixed noncommutative star polynomial \(P\),
\[
 \lim_{N\to\infty}d_N^{-1}\operatorname{Tr}
       P\bigl(R_{r,r}(V_{0,N}),R_{r,r}(V_{1,N}),R_{r,r}(V_{2,N})\bigr)
   =\tau_\Gamma P\bigl(\lambda_\xi(g_0),\lambda_\xi(g_1),\lambda_\xi(g_2)\bigr).
 \tag{1}
\]
In particular the empirical measures of \(T_N\) and \(S_N^*S_N\) converge weakly to their group-side spectral measures for \(\delta_e\), including arbitrary fixed affine characters. Compact support follows since these positive operators are contractions. The limiting right side need not be the law of a free product; it is the actual group image.

**B. Unconditional bulk gap at any sufficiently large fixed alphabet.** There are \(K_0<\infty\) and \(\rho<1\) depending only on the literal map such that, for every fixed \(K\ge K_0\), every fixed \((p,q)\) as above, and all \(\theta>\rho\),
\[
 \lim_{\substack{N\to\infty\\ K\mid N}}\
   \sup_{\xi_N,c}
   \frac{\operatorname{rank}\mathbf1_{[\theta,1]}(T_N)}{d_N}
 =\lim_{\substack{N\to\infty\\ K\mid N}}\
   \sup_{\xi_N,c}
   \frac{\operatorname{rank}\mathbf1_{[\theta,1]}(S_N^*S_N)}{d_N}
 =0.                                                               \tag{2}
\]
The suprema are over the exact admissible offsets and all residues at the stated dimension; for \(\theta>1\) the counts vanish trivially. For the survival product its initial phase range has exact dimension \(d_N/K\), so the vanishing also holds relative to the starting range for *fixed* \(K\). No rate or statement uniform under \(K=K_N\to\infty\) is asserted in (2). The bound includes all frequencies and unbalanced degrees. It does not exclude a sparse subspace, even one containing exact exceptional states. The bounded-dimensional physical permutations survive at zero balanced residues.

## 2. A Hilbert–Schmidt test detects every nonrelation word

Fix a word \(w\) in the generators and inverses and take any subsequence with \(\xi_N\to\xi\). Write \(C_N=w(V_{0,N},V_{1,N},V_{2,N})\), \(F_N=w(g_0(\xi_N),g_1(\xi_N),g_2(\xi_N))\), \(F=w(g_0(\xi),g_1(\xi),g_2(\xi))\), with consistent Egorov order convention. For the ordinary native one-body Weyl quantization \(A_N(a)\), normalized Hilbert--Schmidt norm and \(\tau_N=N^{-1}\operatorname{Tr}\), the actual fixed-time sine/Duhamel estimate of [TRACE-1932 §2, (8)–(10)](native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md) gives, for fixed smooth \(a\),
\[
 \bigl\| C_N A_N(a) C_N^* - A_N(a\circ F_N)\bigr\|_{2,N}
       \le C_{w,a}N^{-2}.                                           \tag{3}
\]
The \(O(N^{-1})\) quadrature term of continuous-group comparison is **absent**: every letter is its actual individual finite shift, with the preceding coset factors unaltered. Kick times and word length are fixed, Sobolev norms stay bounded uniformly on the compact parameter set, and the extra Weyl aliases in the cited estimate cost \(O(N^{-s})\) at any fixed smooth test by choosing \(s\) sufficiently large. Fixed finite products telescope in normalized HS because every unitary conjugation is an isometry. The exact word maps converge with inverses in \(C^\infty\).

For any further convergent subsequence of the coefficient functionals \(\eta_N(a)=\tau_N(A_N(a)C_N)\) on a countable dense trigonometric family, its limit \(\eta\) is represented by an \(L^2(M,m)\) density of norm at most one. Indeed \(|\eta_N(a)|\le\|A_N(a)\|_{2,N}\to\|a\|_2\) in the sense that the upper bound converges by Fourier orthogonality and alias tails. The functional extends to all smooth tests by this same bound and density. For fixed smooth \(a,b\), cyclic traciality, (3), and ordinary symbol multiplication give
\[
 \eta\bigl(a(b-b\circ F)\bigr)=0.                                  \tag{4}
\]
To see this directly, move \(A_N(b)\) from the left to the right of \(A_N(a)C_N\), insert \(C_N^*C_N=I\), and apply (3). Products of fixed smooth Weyl symbols differ from quantization of their ordinary product by \(o(1)\) in normalized HS (indeed also in operator norm for fixed smooth symbols): first take finite Fourier polynomials and their explicit Weyl scalar tending to one, then use the absolutely summable smooth Fourier tails. Replacement of \(F_N\) by \(F\) here requires only convergence, not a rate. Testing (4) with torus coordinate characters \(b\) proves the density is supported on \(\mathrm{Fix}(F)\).

If the analytic \(F\ne\mathrm{id}\), this fixed set has zero area. Some coordinate difference \(1-\cos(2\pi(F_k(x)-x_k))\) is a nonzero analytic function, and its zero set contains \(\mathrm{Fix}(F)\). At every zero a derivative of finite order in some direction is nonzero (otherwise its Taylor series is zero and connected analytic continuation gives identically zero); shrink a chart so this directional derivative never vanishes. Each parallel segment in the chart has only finitely many zeros by repeated Rolle, so Fubini and a countable cover prove the null-set assertion. It follows \(\eta=0\), in particular
\[
 F\ne\mathrm{id} \quad\Longrightarrow\quad \tau_N(C_N)\longrightarrow0. \tag{5}
\]
This is a fixed-word statement, not a trace estimate uniform in word length.

## 3. Classical relators have unit-modulus trace at matching cosets

If \(F=\mathrm{id}\) and \(\xi_N=\xi\) exactly, then \(F_N=\mathrm{id}\). By (3), the two primitive Weyl matrices \(X,Z\) have normalized HS commutators with \(C_N\) of size \(O_w(N^{-2})\). Write \(C_N=\sum_{\ell\bmod N} b_\ell W_\ell\) in the orthonormal one-body Weyls. Conjugation by each primitive Weyl is the corresponding coordinate character; thus
\[
 \begin{aligned}\|[X,C_N]\|_{2,N}^2+\|[Z,C_N]\|_{2,N}^2
  &=\sum_\ell4\bigl(\sin^2(\pi\ell_1/N)+\sin^2(\pi\ell_2/N)\bigr)|b_\ell|^2\\
  &\ge 4\sin^2(\pi/N)\bigl(1-|\tau_N(C_N)|^2\bigr).\end{aligned}\tag{6}
\]
The last step uses \(\sum |b_\ell|^2=1\) by unitarity, and \(b_0=\tau_N(C_N)\). The left side is \(O_w(N^{-4})\), so \(1-|\tau_N(C_N)|^2=O_w(N^{-2})\). An unspecified scalar relation phase may survive; no one-body tracial word identity is claimed. In balanced degree its phase cancels exactly, since for every word,
\[
 d_N^{-1}\operatorname{Tr} R_{p,q}(C_N)
   =(\tau_N C_N)^p\,\overline{(\tau_N C_N)}^{\,q}.
\]
Combining (5) with (6) at \(p=q\) makes the limiting word trace precisely \(\mathbf1_{\{w(g)=e\}}\), the normalized trace word of the regular group representation. This proves (1) by linearity and includes all inverse letters and star polynomials. Weak convergence of the two compactly supported spectral measures follows from polynomial approximation on \([0,1]\).

In particular, at zero cosets and for \(c=0\), every fixed positive moment of the **actual balanced quantum average** converges to the *actual* classical discrete return probability \(\mu_\xi^{*t}(e)\). Approximate relators for drifting cosets need not satisfy the \(O_w(N^{-2})\) commutator estimate with \(F_N=\mathrm{id}\); for those only the following upper bound is claimed.

## 4. Group spectral radius and uniform density comparison

The [native stable classical gap](native_finite_alphabet_stable_classical_pair_gap.md) implies
\[
 \|\lambda_\xi(\mu_\xi)\|\le\rho<1                                 \tag{7}
\]
uniformly for sufficiently large \(K\) and allowed \(\xi\). Here is a direct proof requiring no outside representation theorem. The unweighted one-point centered Koopman average has norm at most \(\rho=1-\gamma\) by embedding a centered function of the first factor in the two-point Haar space. For any finitely supported vector \(\varphi\) on \(\Gamma_\xi\), take the finite union \(E\) of its support and all images under the generators appearing in \(\mu_\xi\). Distinct group elements of \(E\) have distinct values at a common generic torus point by the analytic null fixed-set fact of §2 (apply it to every quotient). Choose a small open ball whose distinct images under \(E\) are disjoint. Choose an \(L^2\)-normalized mean-zero function supported in the ball; its translates by \(E\) are mutually orthonormal. Substituting these translates for the \(\delta_g\) gives the same squared norm and Rayleigh quotient as the original regular vector. Use the inverse-pullback action to make left translation agree; this does not change the unweighted symmetric average. The centered Koopman bound proves (7) by density; the unweighted operator is positive. Consequently \(0\le\mu_\xi^{*t}(e)\le\rho^t\) for every \(t\ge1\).

For any drifting sequence take a subsequence so \(\xi_N\to\xi\); the discrete residues can likewise be taken constant. The expansion of \(d_N^{-1}\operatorname{Tr} T_N^t\) at each fixed \(t\) has only \((3K)^t\) terms (with multiplicities). Each has scalar coefficient of magnitude \((3K)^{-t}\), and normalized trace magnitude \(|\tau_N C_N|^{p+q}\). By (5) every nonidentity word for \(\Gamma_\xi\) vanishes. Every remaining term has magnitude at most \((3K)^{-t}\), regardless of any relation phase, so
\[
 0\le\limsup_N d_N^{-1}\operatorname{Tr} T_N^t
      \le\mu_\xi^{*t}(e)\le\rho^t.                                  \tag{8}
\]
If necessary choose the subsequence realizing the limsup before extracting its limiting offsets. Markov's inequality gives normalized rank at \([\theta,1]\) bounded in limsup by \((\rho/\theta)^t\); only now take \(t\to\infty\). The subsequence argument proves uniformity in the displayed finite-dimensional choices, not a word-length or rate estimate. This proves the \(T_N\) part of (2).

For a unit vector \(x\in\mathrm{ran}\,Q_{0,N}\), write \(\ell_1=\|(I-Q_{1,N})x\|\), \(\ell_2=\|(I-Q_{2,N})Q_{1,N}x\|\). Orthogonality gives \(L=1-\|S_Nx\|^2=\ell_1^2+\ell_2^2\). The defect of \(Q_{2,N}\) on \(x\) is at most \(\ell_1+\ell_2\); hence
\[
 1-\langle x,T_N x\rangle\le\bigl(\ell_1^2+(\ell_1+\ell_2)^2\bigr)/3\le L.
\]
Every positive-threshold spectral subspace of \(S_N^*S_N\) lies in \(\mathrm{ran}\,Q_{0,N}\); the last inequality holds for all its vectors. The min–max principle thus bounds its rank at \([\theta,1]\) by that of \(T_N\) at the same threshold, proving (2).

**Counterexample boundary.** Empirical spectral convergence is not strong convergence. An abstract unitary model can be enlarged by one trivial orthogonal summand; this changes all fixed normalized star moments by \(O(1/d_N)\) and retains a unit norm-one survivor at zero residues. This is a counterexample to the *inference* from bulk moments to full norm, not a counterexample to the literal irreducible Weyl model. No conclusion about individual high-Weyl class-charge balance, pairwise conditional laws, or deterministic BGS follows from (1)–(2).
