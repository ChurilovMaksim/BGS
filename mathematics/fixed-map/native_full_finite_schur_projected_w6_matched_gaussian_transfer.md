# Full finite Schur-projected W6 matching equals the complete CUE interior-ratio reference

**Literal scope.** Use the actual original zero-character fixed-strength native quantum map, $\tau=10^{-80}$, on the odd dimensions admitted by the exact W6 primitive formulas (in particular the full $41^n$ tower). There is no physical auxiliary randomization or change of the map. Fix one interior radius pair $b>a>0$ and any finite list of real shifts $s_1,\ldots,s_l$, repeating a shift to encode a positive integer moment. Put $A_i=e^{-(b+a)/N}e(s_i/N)$ and $C_i=e^{-(b-a)/N}e(s_i/N)$. Use the actual full primitive monodromies $T_{\gamma,N}$ and their determinant germ of TRACE-1208, and the natural **finite Schur length projection** $P_N$ of the earlier projected reference `exact_multi_probe_finite_schur_projection_and_sine_positive_ratio_reference.md` (source SHA-256 `4a9125775f80733587d512cd62fcae175b0b067570ddb6f3ae9b342200fb18b8`). This projection retains exactly $\lambda$ with $\ell(\lambda)\le N$; it is not a degree cutoff or an assumption of separate primitive equality in physical center averaging.

For formal independent primitive markers $\xi_\gamma$ define at each fixed degree
\[
 P_m^{\rm prim}(\boldsymbol\xi)=\sum_{d\mid m}\sum_{\gamma:d_\gamma=d}d\operatorname{Tr}T_{\gamma,N}^{m/d}\xi_\gamma^{m/d} ,
 \qquad f_N(p)=\sum_{\ell(\lambda)\le N}s_\lambda(A-C) s_\lambda(p).          \tag{1}
\]
Here $A-C$ means the virtual alphabet with power sums $\sum(A_i^m-C_i^m)$, and $p$ denotes formal power variables. For every homogeneous degree the expansion at $\boldsymbol\xi=\boldsymbol1$ is exactly the corresponding coefficient of the physical determinant ratio, since $P_m^{\rm prim}(\boldsymbol1)=p_m(U_N)$ and $s_\lambda(U_N)=0$ for $\ell(\lambda)>N$. At each degree define the matched sum as the diagonal in the full primitive multiplicity vector of the coefficient of $f_N(P^{\rm prim})$. This is equivalently its $L^2$ norm under formal independent Haar primitive markers, used *only* to select a specified analytic part of the expansion. Distinct homogeneous degrees are orthogonal under the common marker rotation $\xi_\gamma\mapsto e(d_\gamma t)\xi_\gamma$. The complete Schur-projected matched contribution is the sum of these nonnegative norms (times $e^{-2al}$).

**Theorem.** This entire projected matched series is convergent on the specified two interior radii and, for every fixed list of shifts including coincidences,
\[
 \boxed{\quad e^{-2al}\,\mathbb E_{\boldsymbol\xi}|f_N(P^{\rm prim}(\boldsymbol\xi))|^2
       =e^{-2al}\sum_{\ell(\lambda)\le N}|s_\lambda(A-C)|^2+o(1).\quad}       \tag{2}
\]
The random function on the left is defined by the convergent $L^2$ sum of its homogeneous components, not by an uncontrolled pointwise Euler product or a near-unit analytic continuation across diverging marker sums. The right side is the **complete finite CUE** moment of the original positive two-interior-radius determinant-ratio test by Schur orthogonality, and tends to the explicit finite-rank Sine₂ reference of the preceding projected reference theorem. This establishes the full finite projected matched step for an entire positive full-law hierarchy, not just one numerator pair or one low order. It does **not** make the actual center average equal to the independent marker average. The aggregated exact projected unmatched remainder is still the actual total physical common-origin moment minus the left side of (2); proving that it tends to zero (for all probe lists) remains a genuinely separate, open task. The original signed canonical pair target and BGS weak Sine₂ are not solved. In particular no independent phases were inserted into the physical observable. No priority claim for classical Hall-boson or fermionic identities is made; their quantitative use here is the new part.

## 1. Exact native first-lap, repeat and variance inputs

Use the reviewed TRACE-1208 §1–2 trace-class primitive bounds and exact geometric-diagonal ramp after removing imprimitive roots, as in the actual W6 positive-ratio companion:
\[
 |\operatorname{Tr} T_{\gamma,N}^n|\le C\Lambda_\gamma^{-n/2}e^{Cnd_\gamma/N^2},\quad
 \Lambda_\gamma\ge5^{d_\gamma},\quad \sum_{\gamma:d}d\Lambda_\gamma^{-1}\le C,
\]
\[
 \sum_{\gamma:d}|\operatorname{Tr}T_{\gamma,N}|^2
   =1/d+O(\vartheta^d/d+N^{-2}e^{Cd/N^2}+N^{-1}d b_0^d),\quad\vartheta,b_0<1.   \tag{3}
\]
Constants in the prefactor are not raised to the repetition power. Let $x_m=P_m^{\rm prim}/\sqrt m=X_m+Y_m$, where $X_m=\sqrt m\sum_{\gamma:m}\operatorname{Tr}T_{\gamma,N}\xi_\gamma$ consists of first laps, and $Y_m$ is the normalized sum over all proper divisor repeats. The $X_m$ are independent circularly symmetric complex variables. Put $\sigma_m^2=\mathbb E|X_m|^2$. By (3), for some uniform $c,C,C'>0$,
\[
 \sigma_m^2=1+O(e^{-cm}+mN^{-2}e^{Cm/N^2}),\qquad
 \sigma_m^2\le (1+Ce^{-cm})e^{C'm/N^2}.                                    \tag{4}
\]
For the second inequality absorb $1+C x e^{Cx}\le e^{C''x}$, $x=m/N^2$, and the exponentially small term into the indicated product. Distinct primitives within the repeat sum $Y_m$ are independent even though the same primitive can occur at other clocks; its powers of Haar phases stay Haar. Its variance is bounded by
\[
 \frac1m\sum_{d\mid m,d<m}d^2\sum_{\gamma:d}|\operatorname{Tr}T_{\gamma,N}^{m/d}|^2
      \le C5^{-m/2}e^{Cm/N^2}\le C e^{-c m}.                              \tag{5}
\]
Indeed factor $\Lambda_\gamma^{-1}$ and gain $5^{-(m-d)}$ in the remaining powers since $d\le m/2$: sum $d5^{-(m-d)}$ over that range and divide by $m$. Every sum of independent Haar circle variables with deterministic complex coefficients is subGaussian in both real directions, with variance proxy a fixed multiple of the sum of squared coefficients. For example $\mathbb E e^{t\Re(c\xi)}=\sum_{k\ge0}(t|c|/2)^{2k}/(k!)^2\le e^{t^2|c|^2/4}$, and then use Chernoff and both coordinate tails. Hence (5) gives for all $p\ge1$
\[
                             \|Y_m\|_p\le C\sqrt p\,e^{-cm}.               \tag{6}
\]
No joint independence of $Y_m$ across clocks, or from the $X_m$, is asserted.

For a single $X_m=\sum_j c_j\xi_j$ with $\sigma^2=\sum|c_j|^2>0$, expansion and marker orthogonality give exactly
\[
 \frac{\mathbb E|X_m|^{2k}}{k!\sigma^{2k}}=\mathbb E_{\boldsymbol n}\frac1{\prod_j n_j!}\le1,
\]
where $\boldsymbol n$ has multinomial law of $k$ draws from weights $|c_j|^2/\sigma^2$. The ratio is at least the no-collision probability, hence at least $1-\binom{k}{2}\max_j|c_j|^2/\sigma^2$. The formula is elementary counting of monomials. If $\sigma=0$, the upper bound $\mathbb E|X_m|^{2k}\le k!\sigma^{2k}$ still holds, including $k=0$. On $C_0\log N\le m\le N^{3/2}$ the variance (4) is near one, and each first-lap coefficient satisfies $|c_j|^2\le C m5^{-m}e^{Cm/N^2}$. Consequently for a power monomial with occupation numbers $k_m$ supported in that range and $\sum m k_m\le N^{3/2}$, its matched second moment divided by the unit-variance complex Gaussian second moment tends to one **uniformly** over all such monomials, by (4), collision estimate and independence. Explicitly the total variance-log error is $O(N^{3/2}e^{-cC_0\log N}+N^{-1/2})$, and the collision sum is $O(N^3\sum_{m\ge C_0\log N} m e^{-c m})$. Choose a sufficiently large fixed $C_0$. This proof does not assert Gaussianity of the low first laps.

## 2. Source Hall norm, exact annihilation bounds on bounded Frobenius rank

Use the standard characteristic-zero Hall Hilbert space of symmetric functions, with Schur basis orthonormal, and normalized power coordinates $x_m=p_m/\sqrt m$. The monomials $x^{\boldsymbol k}/\sqrt{\prod k_m!}$ form the other orthonormal basis: this follows from the Cauchy reproducing identity $\sum_\lambda s_\lambda(p)\overline{s_\lambda(q)}=\exp(\sum p_m\overline{q_m}/m)$. Thus the annihilator $a_m=\partial_{x_m}=p_m^\perp/\sqrt m$ removes one occupation with coefficient $\sqrt{k_m}$. In the Schur basis, $\sqrt m\,a_m$ removes a rim hook of size $m$ with sign (when several possibilities exist sum them). For self-contained justification, multiplication by $p_m$ in a finite-variable Schur alternant is the sum over determinants in which exactly one row exponent is raised by $m$ (expand the determinant and multiply by the sum of eigenvalue variables to their $m$th power). Reorder exponents, producing a sign or zero on collision; adjoint in the Hall basis gives the reverse move. Equivalently with the Maya occupied integers $\lambda_i-i$ relative to the filled vacuum $-1,-2,\ldots$, the annihilator moves one occupied site $x$ to an unoccupied site $x-m$, with coefficient of modulus one before division by $\sqrt m$. Only finitely many moves possible for each finite partition. Removal never increases the Young diagram or its Frobenius rank.

Let $\mathscr H_l$ be the subspace generated by partitions with Durfee (Frobenius) rank at most $l$. A diagram of rank $d\le l$ has $d$ nonnegative particles and $d$ vacancies among the negative sites relative to the vacuum. Split the allowed downward moves into those remaining on one side of zero and those crossing from a nonnegative particle $p\ge0$ to a negative vacant site $-q-1$. For fixed $m$, the within-side moves have at most $2l$ outgoing and $2l$ incoming placements in the subspace: either move one nonnegative particle or move one negative vacancy. Thus their signed matrix before division has norm at most $2l$ by the row/column sum bound. For a fixed pair $(p,q)$, the cross move $V_{pq}$ is a signed partial permutation from diagrams with that particle and vacancy to diagrams with both removed. Its squared output norm equals the squared input mass of those diagrams. At clock $m$ the crossing part is $(1/\sqrt m)\sum_{p+q+1=m} V_{pq}$; there are exactly $m$ such pairs, so Cauchy–Schwarz bounds its squared norm on $u$ by $\sum_{p+q+1=m}\|V_{pq}u\|^2$. Summing over $m$ gives at most $l^2\|u\|^2$, since a diagram has only $d^2$ particle-vacancy pairs. Together,
\[
 \|a_m u\|\le C_l\|u\|,\qquad
 \sum_{m\le L}\|a_m u\|^2\le C_l\log(2L)\|u\|^2\quad(u\in\mathscr H_l).       \tag{7}
\]
This argument is valid first on finite Schur sums; it extends by the displayed bounds to the subspace, which is invariant under every annihilator. The crossing estimate uses no fermionic sign simplification or independence.

Write $v=\sum_\lambda s_\lambda(A-C)s_\lambda(p)$, before projection, and $f_N=P_N v$. The virtual hook matrix of the earlier finite reference has rank at most $l$, so $v\in\mathscr H_l$ and $f_N$ likewise. The exact Cauchy norm
\[
 \|v\|^2=\exp\Big(\sum_{m\ge1}|\sum_i(A_i^m-C_i^m)|^2/m\Big)=O_{a,b,l,s}(1)
                                                                            \tag{8}
\]
comes from $|\sum(A_i^m-C_i^m)|\le C(m/N)e^{-(b-a)m/N}$. The coherent identity $a_m v=(\sum_i(A_i^m-C_i^m))/\sqrt m\,v$ follows by differentiating its Cauchy exponential.

## 3. Projected low-clock annihilation and exponential low occupation tilt

The delicate projection issue is removed by a uniform bound on the leg-index boundary of the source state. Recall its hook kernel $K_{pq}$ from the finite reference generating function $(H(u)E(v)-1)/(u+v)$. It satisfies uniformly, including repeated source shifts,
\[
               |K_{pq}|\le C N^{-1} e^{-c'(p+q)/N},\quad p,q\ge0.            \tag{9}
\]
To see this without singular partial fractions, telescope $H(u)E(v)-1=\prod_{i=1}^l H_i(u)E_i(v)-1$ into single factors minus one times earlier products. Its single-source hook quotient is $(A_i-C_i)/[(1-A_i u)(1+C_i v)]$, whose coefficient obeys (9). The coefficients of $H_i$ and $E_i$ have weighted $\ell^1$ norm uniformly bounded at weight $e^{c'j/N}$ for any fixed $0<c'<b-a$: each constant is one and each positive index coefficient has absolute bound $C N^{-1}e^{-(b-a)(j-1)/N}$. Convolving the weighted single quotient with finitely many such factors proves (9). It gives $\sum_p|K_{pq}|^2\le C/N$ for every $q$.

In the source Schur probability $|s_\lambda(A-C)|^2/\|v\|^2$, the leg set in Frobenius coordinates has the positive determinantal $L$-ensemble with $L=K^*K$: summing the squared minors over all arm sets gives its principal minors by Cauchy–Binet, normalized by $\det(I+L)=\|v\|^2$. A specific leg $q$ has occupation probability $[L(I+L)^{-1}]_{qq}\le L_{qq}$, by differentiating the finite principal-minor normalization with a column weight and then monotone limit (bounded trace). Thus the mass of source diagrams of length in $[N+1,N+m]$ is $O(m/N)$: their furthest leg index lies in $[N,N+m-1]$, so use the occupation union bound and (9). Multiplying by the uniformly bounded norm (8), the squared Hilbert norm of this piece is $O(m/N)$.

For $m<N$, the compressed crossing operator $P_N a_m(1-P_N)$ has norm at most $\sqrt{l/m}$ on its relevant source length window, and vanishes on all other lengths. In fact to move from length $>N$ to length $\le N$, all holes below $-N$ must be filled while no new hole there is created; one downward move can fill only one, so for a given longer diagram at most the unique furthest vacancy can be used, fixing the bead position $m$ above it. For a target diagram of length $\le N$, an inverse move crossing the cutoff must target a vacancy in the negative interval $[-N,-N+m-1]$ (since $m<N$), with its source $m$ below. There are at most $l$ negative vacancies; each fixes at most one preimage. This gives column count one, row count $l$ for the signed unit entries and hence the indicated norm bound using row/column sums. Length can drop by at most $m$, giving the boundary window exactly. Also $P_N a_m P_N=a_m P_N$ because removal cannot increase length. Combining with coherence and (8)–(9) proves for $m$ up to any fixed multiple of $\log N$,
\[
 \|a_m f_N\|\le \|P_Na_mv\|+\|P_Na_m(1-P_N)v\|
        \le C\sqrt m/N+C/\sqrt N,
 \qquad\sum_{m\le L}\|a_m f_N\|^2=O(L/N+L^2/N^2).                        \tag{10}
\]
This is the actual finite-projected source estimate, not the unprojected coherent derivative alone. All bounds persist for any cutoff on total degree: the degree projection commutes with $P_N$, preserves Frobenius-rank support, and annihilation lowers degree by exactly its clock.

We record a useful factorial weighted norm identity. For any polynomial $g$ in normalized variables $x_m$ of degree support $m\le D$ and coefficients $c_{\boldsymbol k}$ in the orthonormal monomial basis, and any $z_m\ge1$,
\[
 \sum_{\boldsymbol k}\prod_m z_m^{k_m}|c_{\boldsymbol k}|^2
 =\sum_{\boldsymbol r}\frac{\prod_m(z_m-1)^{r_m}}{\prod_m r_m!}\|a^{\boldsymbol r}g\|^2 .              \tag{11}
\]
The normalized monomial derivatives give the falling factorials; the binomial theorem in each occupation proves the equality. For $g\in\mathscr H_l$ use (7) iteratively in the nonnegative sum, since annihilation preserves rank. If $z_m-1\le C$ and $z_m=1$ for $m>D$, the right side is bounded by $(2D)^{C_l C}\|g\|^2$, with constants enlarged when convenient. If $z_m-1\le Ce^{-cm}$, summing the individual uniform bound in (7) instead gives $C_l'\|g\|^2$ uniformly in $D$. For any fixed $\theta>0$ take $z_m=e^\theta$ for $m\le L=C_0\log N$ and one elsewhere. For $g=f_N$ or its total-degree cutoff, (10) supplies the first annihilation factor. Iterating (7) for subsequent factors in (11), the strictly positive derivative orders sum to
\[
 O(L/N+L^2/N^2)\,(2L)^{C_{l,\theta}}=o(1).                                \tag{12}
\]
Thus in the projected source the squared Hall mass of the nonempty low-occupation sector is negligible even after **any fixed exponential occupation tilt**. This is stronger than an unweighted low derivative estimate and precludes losing projected error to a fixed low-clock amplification factor. Equations (7),(11) also hold for completed source vectors by monotone approximation if the weighted norm is finite; the subsequent proof uses finite degree polynomials and the radial tail separately.

## 4. First-lap Gaussian Hall comparison for the exact projected source

Let $D=\lfloor N^{3/2}\rfloor$ and let $g$ be $f_N$ truncated to weighted total degree $\sum m k_m\le D$. In normalized power coordinates it is a finite polynomial in $x_m$, with Schur-rank support at most $l$. Independent circular first laps $X_m$ make its monomial square integral diagonal. A monomial with normalized coefficients is multiplied in its squared norm by $\prod_m \mathbb E|X_m|^{2k_m}/k_m!$. For the sector $k_m=0$ at all $m\le L=C_0\log N$, §1 proves this factor tends to one uniformly over its degrees. For the complementary sector the moment upper bound and (4) give
\[
 \prod_m\frac{\mathbb E|X_m|^{2k_m}}{k_m!}
  \le e^{C D/N^2}\prod_m(1+C e^{-cm})^{k_m}
  \le C' (1+C)^{\sum_{m\le L}k_m}.                                        \tag{13}
\]
The last step uses $\sum_{m>L}k_m e^{-cm}\le D e^{-c L}$, small for sufficiently large fixed $C_0$. Equation (12) kills the entire right weighted low-nonempty contribution. Its ordinary Hall norm is negligible as well. Hence, with no low-clock Gaussian assumption,
\[
                             \|g(X)\|_2^2=\|g\|_{\rm Hall}^2+o(1).         \tag{14}
\]
We next control the actual imprimitive repeat addition, which is correlated with $X$; an $L^2$ bound on the repeats alone would not justify dropping them.

## 5. Correlated repeats and the analytic Hall degree tail

We first establish evaluation bounds for an **arbitrary** finite polynomial $u\in\mathscr H_l$ of total degree at most $D'$ (possibly a derivative of our source). From monomial diagonal comparison (13) before its last step, and (11) with decaying $z_m-1$, we obtain
\[
                   \|u(X)\|_2\le C_l e^{CD'/N^2}\|u\|_{\rm Hall}.          \tag{15}
\]
For $L^4$, apply that monomial moment upper bound to $u^2$. If $u=\sum c_{\boldsymbol k}x^{\boldsymbol k}/\sqrt{\boldsymbol k!}$, then the coefficient of the square in the normalized monomial basis is $\sum_{\boldsymbol k\le\boldsymbol j}c_{\boldsymbol k}c_{\boldsymbol j-\boldsymbol k}\sqrt{\binom{\boldsymbol j}{\boldsymbol k}}$. Cauchy–Schwarz and $\sum_{\boldsymbol k\le\boldsymbol j}\binom{\boldsymbol j}{\boldsymbol k}=2^{|\boldsymbol j|}$ bound its squared magnitude by $2^{|\boldsymbol j|}\sum_{\boldsymbol k\le\boldsymbol j}|c_{\boldsymbol k}|^2|c_{\boldsymbol j-\boldsymbol k}|^2$. Thus the fourth moment of $u(X)$ is bounded by the square of the weighted coefficient norm with weights $2(1+Ce^{-cm})$ per occupation, times $e^{CD'/N^2}$. The factorial identity (11) and rank annihilation bound (7) prove
\[
                \|u(X)\|_4\le C_l (2+D')^{C_l} e^{CD'/N^2}\|u\|_{\rm Hall}.  \tag{16}
\]
The source $u^2$ itself need not have rank at most $l$; (7) was applied to the weighted coefficient norm of $u$ only, after the convolution Cauchy bound. By ordinary interpolation between probability-space $L^2,L^4$, for every $2<q_0<4$ the power exponent in (16) can be replaced by $\eta C_l$ where $\eta=2-4/q_0$ tends to zero as $q_0\downarrow2$. These inequalities require no independence of repeat variables.

Take $q_0$ sufficiently near two that $(2+D)^{\eta C_l}=O(N^{1/4})$ for $D=N^{3/2}$. Let $p_0$ be fixed by $1/2=1/p_0+1/q_0$. Taylor's polynomial identity in the correlated random repeat vector gives
\[
 g(X+Y)-g(X)=\sum_{\boldsymbol r\ne0}\frac{Y^{\boldsymbol r}}{\boldsymbol r!}(a^{\boldsymbol r}g)(X).
\]
Hölder, the preceding interpolation estimate and (6) imply that the $L^2$ norm of the term with $k=|\boldsymbol r|\ge1$ is bounded by
\[
 C(2+D)^{\eta C_l}e^{CD/N^2}\frac{(C\sqrt{p_0 k})^k}{\boldsymbol r!}
            \prod_m e^{-cm r_m}\,\|a^{\boldsymbol r}g\|_{\rm Hall}.        \tag{17}
\]
Here the repeat monomial bound follows by generalized Hölder with exponents $k/r_m$, so even correlations among all repeats and first laps are fully covered. Every derivative remains in the bounded Frobenius-rank subspace and has degree at most $D$. If at least one index lies in $m\le L$, commute that derivative first and use (10), then (7) for the rest: $\|a^{\boldsymbol r}g\|\le C_l^k O(N^{-1/2})$ for $L=C_0\log N$. If no low derivative occurs, the norm is at most $C_l^k\|g\|=O(C_l^k)$ but all repeat factors have $m>L$. For the sum over all multi-indices at fixed $k$, the multinomial identity is $\sum_{|\boldsymbol r|=k}\prod y_m^{r_m}/\boldsymbol r!=(\sum_m y_m)^k/k!$. With $y_m=e^{-cm}$, $S=\sum_m y_m<\infty$, the resulting scalar series $\sum_{k\ge1}(C\sqrt{k})^k S^k/k!$ converges. If all $m>L$, replace $S$ by $S_L=O(e^{-cL})$, and the series is $O(e^{-cL})$ (for $S_L\le1$, extract a factor $S_L$). Therefore summing (17) gives
\[
 \|g(X+Y)-g(X)\|_2\le C N^{1/4}\big(N^{-1/2}+e^{-cL}\big)=o(1)             \tag{18}
\]
for the same sufficiently large fixed $C_0$ in $L=C_0\log N$. This is a joint estimate of the full repeat Taylor series on the complete projected source. It does not discard just the repeat count, nor assume the repeats are independent of first laps.

It remains to justify the infinite-degree matched expansion: the earlier close-offset germ bound alone is insufficient here. For an arbitrary bounded-rank polynomial $u$ of degree at most $D'$ apply the same Taylor/Hölder argument with, for example, $q_0=p_0=4$ and the unrestricted bound $\|a^{\boldsymbol r}u\|\le C_l^{|\boldsymbol r|}\|u\|$. Together with (15)–(16) and the convergent scalar series this yields
\[
                    \|u(X+Y)\|_2\le C_l (2+D')^{C_l} e^{CD'/N^2}\|u\|.      \tag{19}
\]
Choose a fixed $0<\delta<b-a$. Scaling every source $A_i,C_i$ radially by $e^{\delta/N}$ stays interior and multiplies each Schur coefficient of degree $h$ by $e^{\delta h/N}$. The unprojected source norm (8) remains uniformly bounded at these slightly larger radii, since the same microscopic power-difference estimate holds with $b-a-\delta>0$. Orthogonal length and degree projections are contractions. For the dyadic block of $f_N$ with $D'<h\le2D'$ this proves the Hall norm bound $C e^{-\delta D'/N}$. Apply (19) with upper degree $2D'$; for large $N$ its exponential term is dominated by $e^{\delta D'/(2N)}$. Summing over $D'=2^jD$, $j\ge0$, proves
\[
 \sum_{j\ge0}\|[,2^jD<h\le2^{j+1}D\,]f_N(X+Y)\|_2=o(1),                 \tag{20}
\]
since $D/N\asymp\sqrt N$ and the exponential decay dominates any fixed polynomial factor, uniformly over dyadic blocks. This simultaneously gives existence of the full $L^2$ marker function via its graded coefficients and an $o(1)$ remainder beyond our polynomial cutoff. The same radial estimate gives $\|f_N-g\|_{\rm Hall}=o(1)$. Combining (14),(18),(20) with bounded source norms proves
\[
                   \|f_N(X+Y)\|_2^2=\|f_N\|_{\rm Hall}^2+o(1),
\]
which is (2), after noting $\|f_N\|_{\rm Hall}^2=\sum_{\ell(\lambda)\le N}|s_\lambda(A-C)|^2$. Every degree/grouping in this argument is finite before invoking the explicit $L^2$ convergence (20), so no arbitrary interchange of divergent primitive sums at the physical radius is used.

## 6. What this achieves and what remains

The earlier W6 primitive ratio theorem evaluated its **unprojected** matched rational kernel and warned that the close-offset germ control could not automatically pass through a finite numerator/Schur cutoff. Equation (2) supplies a different full finite constraint, namely the exact Schur length projection from the finite matrix, and proves its matched evaluation for every fixed multishift interior ratio test. The proof controls precisely the low-clock power components created by the projection, the complete first-lap diagonal norm, correlated repetitions, and the infinite total-degree tail. It avoids either estimating a far-off-offset contour by the close-offset bound or assuming the primitive product is absolutely convergent at a near-unit physical argument.

The full physical observable is still the sum of all projected primitive-marker coefficients with markers one, followed by the common-origin degree square. The **projected matched** term is its diagonal coefficient contribution, the rest its exact signed complement. Convergence of actual total ratio moments to the Sine₂ reference is thus now equivalent to vanishing of the complete aggregated projected unmatched terms, for the countable positive fixed-pair criterion. Their sum over degrees is well-defined as the difference of the convergent positive total-degree Taylor norms (unitary analyticity) and the convergent matched norms (20). This is a substantially sharper reduction of the missing native mechanism, not an estimate of that mechanism. The earlier theorem that the *unprojected* matched positive moments can exceed the physical cap and force large negative compensation remains valid: the two matching definitions differ after physical length projection. No ERA approximation or independent marker model is identified with the actual spectrum.

**Attribution and finite checks.** The Hall Cauchy identity, hook alternant and its adjoint, finite Frobenius leg ensemble and Schur orthogonality are classical; the earlier finite Schur reference gives the source hook matrix and leg projection. The only native asymptotic inputs to the projected matching calculation are the independently reviewed exact W6 trace/ramp bounds (3) and their elementary marker moment consequences. The finite and Lean companions certify bounded rank/leg transitions, occupation tilting, multinomial and algebraic inequalities, not the full infinite-degree asymptotic, native orbit estimates, or BGS universality.
