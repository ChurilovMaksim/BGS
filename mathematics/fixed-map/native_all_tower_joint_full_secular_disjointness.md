# Full independent symmetric secular monodromy across all native 41-primary dimensions

**Registry:** BGS-TRACE-2050. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** The same unmodified zero-character \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), and every finite set of distinct \(N=41^n\), \(n\ge1\). This is an exact joint secular field theorem, including consecutive tower levels. It strengthens the alternating-group argument by removing all common sign-field ambiguity. It is not algebraic independence of the symmetric canonical scalar energies, uniform statistical independence on a Heisenberg window, or a proof of the unpowered native CUE criterion.

## Theorem

For any finite increasing list \(1\le n_1<\cdots<n_j\) let \(N_d=41^{n_d}\), and take a rationally independent, denominator-cleared basis \(b=(b_l)\) of the real algebraic span of all scaled kick eigenvalues \(N_d a_{N_d,r}\). Put
\[
  K=\overline{\mathbb Q}(e^{i\tau b_1},\ldots,e^{i\tau b_R}).
\]
Then the actual secular splitting fields \(L_d\) of each physical \(U_{N_d}\) over the **same** \(K\) are collectively linearly disjoint. In their faithful root permutation actions,
\[
   \boxed{\quad \operatorname{Gal}(L_1\cdots L_j/K)
            =\prod_{d=1}^j S_{N_d}.\quad}                              \tag{1}
\]
This holds even for consecutive levels; the exponent basis is shared and the analytic continuation that separates one level moves the other matrices' parameters in this same torus, not in auxiliary independent tori.

For any fixed labeling of the physical eigenvalues \(\lambda_{d,r}\) and all integer arrays \(u_{d,r}\), with \(m_{d,c}=\#\{r:u_{d,r}=c\}\), one consequently has
\[
\begin{split}
 \prod_{d,r}\lambda_{d,r}^{u_{d,r}}\in\overline{\mathbb Q}^{\times}
 &\quad\Longleftrightarrow\quad
      \text{\(u_d\) is constant for every \(d\)},\\
 \left[K\left(\prod_{d,r}\lambda_{d,r}^{u_{d,r}}\right):K\right]
    &=\prod_d\frac{N_d!}{\prod_c m_{d,c}!}.
\end{split}\tag{2}
\]
There are no exceptions for large-support charges or for charge patterns with all different entries (where the individual multinomial is \(N_d!\)).

## 1. More private isolated walls than all earlier pair directions combined

Use the exact base branches \(\beta=16,\gamma=22\) of [TRACE-1743](native-full-symmetric-wall.md), §§2--3. Its arithmetic establishes, for **every** pair of tile indices \(b,c\in\{0,\ldots,41^{n-1}-1\}\), that the corresponding actual nonzero generator frequency difference
\[
      D_{b,c}=a_{\beta,b}-a_{\gamma,c}
\]
has a unique rational direction within its dimension \(41^n\): no other unordered native eigenvalue pair has difference rationally proportional to \(D_{b,c}\). In particular all \(41^{2(n-1)}\) directions of these pairs are mutually distinct, and each generates a wall on which exactly one pair ties if all other pair directions are excluded. This conclusion is precisely the universality in both tile indices of TRACE-1743 §3, not just its existence of one wall in §4.

In the common denominator-cleared rational basis of the theorem, each scaled kick frequency is represented by an integer covector \(\nu_{d,r}\) with \(N_d a_{N_d,r}=\nu_{d,r}\cdot b\). Real parallelism between two nonzero integer-vector differences is rational parallelism (divide at a nonzero coordinate); conversely a rational relation between the corresponding real algebraic numbers is a relation between these vectors by independence of \(b\). Multiplying all frequencies within any level by its integer dimension does not alter its directions. Thus the distinctness and the uniqueness in each selected highest-level pair persist literally in the common torus.

For highest exponent \(n\), the total number of unordered eigenvalue pairs in *all* lower tower dimensions is at most
\[
   \sum_{m=1}^{n-1}\binom{41^m}{2}
   <\frac{1681}{3360}\,41^{2(n-1)}
   <41^{2(n-1)}\qquad (n\ge2).                                       \tag{3}
\]
Indeed replace each summand by \(41^{2m}/2\) and sum the finite geometric series. When \(n=1\) there is no lower dimension. The number of all lower pair directions is no larger than this pair count. Therefore at least one of the \(41^{2(n-1)}\) highest-dimension private directions is absent from **every** lower-level pair, even if all lower levels are included. Repeated lower directions only improve this count. We can choose one weight wall perpendicular to this selected direction and to no other pair direction as an identical wall; as a rational hyperplane it has a generic rational weight vector lying on none of the finitely many other pair hyperplanes. There are at least two frequency dimensions by the no-collinear-triples input of TRACE-1743. The finitely many proper hyperplanes cannot cover the selected rational wall.

Consequently, on the selected generic wall exactly two highest-level weights tie, while every other highest-level weight and every lower-level weight *within its own matrix* is separated. No comparison of eigenvalue scales **between** different matrices is needed.

## 2. One local loop acts as a transposition only in the highest dimension

Use the common multivariable Laurent torus \(X\) for the actual scaled frequencies, and the same large toric scale and transverse complex coordinate as in [TRACE-1743 §4](native-full-symmetric-wall.md) and its cited TRACE-826 §5.2. The chosen highest-level wall has one genuine tied pair. Nonzero principal and mixed minors from [FM-008](frozen_algebraic_spectral_simplicity.md), the actual two-root discriminant and the existing simple-wall scale separation show that a small loop in a fixed neighborhood of a nonzero limiting branchpoint, for sufficiently large finite toric scale, exchanges exactly those two branches and fixes all other branches in that matrix. The nonzero limiting branchpoint and its simple pair discriminant are precisely the simple-wall statement of TRACE-1743. Finite integer power maps used for denominator clearing do not alter such small local loops at nonzero transverse coordinates.

At the same wall and large scale, all weights within every lower-level matrix are distinct. To see directly that following the same loop has trivial monodromy in each lower matrix, order its integral scale weights \(s_1>\cdots>s_M\), and write its row multipliers as \(T^{s_r}Y^{t_r}\) for the fixed toric coordinates, with \(T\to+\infty\). Constant transverse coordinates can be absorbed into the algebraic coefficients; the transverse powers \(Y^{t_r}\) are nonzero and holomorphic on the closed small disk around the nonzero highest-level limiting branchpoint. In the lower matrix, the \(k\)-th elementary coefficient has leading term the product of those first \(k\) row multipliers times the nonzero leading principal minor \(b_k\). All other terms are lower by a strictly positive scale power; both this expansion and its errors are uniform on the disk. Its roots are separated there, respectively of sizes
\[
  \frac{b_k}{b_{k-1}} T^{s_k}Y^{t_k}(1+o(1)),\quad k=1,\ldots,M,
                                                                         \tag{4}
\]
where \(b_0=1\). For completeness the estimate follows by scaling the secular variable by \(T^{s_k}Y^{t_k}\): the two terms from the \(k-1\) and \(k\) leading elementary coefficients dominate, and after the common monomial factor their nonzero simple limiting zero is \(b_k/b_{k-1}\). Rouché on a small fixed circle about that zero gives one root uniformly; the \(M\) scales are separated. This gives one analytic single-valued branch per scale throughout the disk (or equivalently one simple root in each continuously varying disjoint normalized disk). The disk avoids zero in \(Y\) and all its leading factors are nonvanishing. Since only finitely many lower levels are included, the toric scale can be made large enough for these statements simultaneously and for the highest tied-pair local loop. None of the lower-level roots is exchanged. Thus on the **joint** symbolic secular roots we have produced an element that is a single transposition in the highest dimension and the identity in every lower dimension.

The conversion from this joint symbolic monodromy to the actual evaluated Galois field is exact. The coefficients on the joint torus are Laurent polynomials over \(\overline{\mathbb Q}\); continuation of the joint roots preserves all their algebraic rational relations and hence yields permutations in the Galois group of their compositum over \(\overline{\mathbb Q}(X_1,\ldots,X_R)\). Equivalently geometric monodromy is a subgroup of that arithmetic permutation group. The evaluation \(X_l=e^{i\tau b_l}\) is a base-field isomorphism onto \(K\): the \(b_l\) are rationally independent real algebraic numbers and \(\tau\) is algebraic nonzero, so distinct Laurent monomials evaluate to exponentials of distinct algebraic exponents, whose linear combination with algebraic coefficients cannot vanish by Lindemann--Weierstrass. An isomorphism of base fields extends to their splitting fields, so the joint permutation group is transported, up to labeling each matrix's roots, to the actual physical group over \(K\). In particular the single transposition above fixes **all** the physical roots at lower levels in this common evaluation. We also inherit from TRACE-1743 the full symmetric projection to every individual factor over the same \(K\): apply the one-level theorem at scalar \(N_d\tau\), with the enlarged joint basis \(b_l/N_d\).

## 3. Induction: the normal closure of a private transposition gives its entire factor

Let \(G\le\prod_{d=1}^j S_{N_d}\) be the actual joint group. Restriction to every factor is onto by the preceding one-level theorem. Its highest pure transposition \(t=(1,\ldots,1,(a\ b))\) exists by §2. For every permutation \(s\in S_{N_j}\) there is \(g\in G\) whose highest component is \(s\). Then \(gtg^{-1}\in G\) remains the identity in every lower component and is \(s(a\ b)s^{-1}\) in the highest. All transpositions of \(S_{N_j}\) arise in this way, and they generate that group. Thus
\(\{1\}^{j-1}\times S_{N_j}\subseteq G\).

The projection to the first \(j-1\) factors is the joint Galois group of their splitting fields over the same \(K\), by restriction from a finite Galois compositum. The smaller tuple in this induction may retain the frequencies of all omitted levels in its common basis as auxiliary directions. The geometric uniqueness proof and common specialization above apply with exactly that retained enlarged frequency field; no removal of a phase direction or passage to a smaller base field is required. Induct starting with the empty tuple. Its smaller joint group is the full direct product, and multiplying any lift by an element of the pure highest factor corrects that coordinate arbitrarily. This proves (1). The field degree equality \([L_1\cdots L_j:K]=\prod_d[L_d:K]\) for finite extensions is collective linear disjointness. No independent sign-field hypothesis, comparison of square classes, or classification of finite simple groups is needed.

To obtain (2), any mixed algebraic charge relation is fixed by the pure factor transpositions. Dividing by the original relation and using the single-level [TRACE-1005](native_projective_phase_independence.md) says that the charge difference under each such transposition is constant. Its sum is zero, so it vanishes. All transpositions force every coordinate in that block equal. Conversely the determinant of every centered native \(U_{N_d}\) is algebraic, proving the first assertion. Two permutations of a fixed array of charge patterns yield distinct algebraic products unless the patterns coincide: their quotient equal to 1 would force only blockwise constant differences; their totals are unchanged, so these constants vanish. Thus the orbit under (1) has exactly the product of multinomial counts. The degree of a splitting-field element is its orbit size, proving the second assertion.

Moreover the pure-factor disjointness conclusion applies to all intermediate fields separately generated by any of the secular labels: their compositum degree over \(K\) equals the product of individual degrees. This follows either from collective linear disjointness or from the index of the product of their individual stabilizers. It is a statement of algebraic fields **over the common exponential frequency field**, not an assertion that the spectral symmetric polynomials from different dimensions are algebraically independent over the constants.

The common-clock consequence of joint exact projective independence is convergence, at each fixed finite tuple and as the clock averaging interval length goes to infinity, to the product Haar projective phase torus law: a nonzero blockwise zero-total integer character is not 1 by (2), and its mean over an arbitrary translated interval of \(R\) integers has modulus \(\le2/(R|1-\chi|)\). Trigonometric approximation gives joint convergence uniformly over the start at fixed dimensions. In particular late *powers* after uniform-origin lifting have Poisson, not CUE, local statistics if dimensions then tend to infinity. Neither this infinite-clock limit nor exact field disjointness gives estimates of the denominators at a Heisenberg-size window, or of fixed-pin all-order signed discrepancies at the original unpowered \(U_N\). They cannot settle the actual \(-4/3\) signed complement.
