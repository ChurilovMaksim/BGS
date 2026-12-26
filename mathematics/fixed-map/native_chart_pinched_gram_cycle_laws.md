# Pinched Gram chart-cycle laws and fixed perfect-matching sign dominance for the literal connector

**Registry:** BGS-TRACE-1495.

## Proper-cell cycle sums for the corrected chart kernel {#bgs-1495-pinched-chart-proper-cell-cycle-sums-for-the-corrected-chart-kernel}

The local corrected connector is generally a nonunitary Hilbert--Schmidt operator. We analyze its actual two Gram operators, their coordinate pinchings, and the complete properly colored two- and three-cycle sums. The weighted nonbacktracking factorization is used only with the correct pinched Gram; no identification with a global unitary or with a once-counted physical target-pair class is assumed.

#### 1. Actual connector singular moments through order three {#bgs-1495-pinched-chart-actual-connector-singular-moments-through-order-three}

Use precisely the actual corrected connector on fixed chart intervals $I,J$ from the balanced connector factorization theorem: $$F_N(u,s)=\sqrt{N q(u,s)}\,e^{T_{b_\infty}(u,s)/N}
                           e^{-2\pi i\varepsilon NQ(u,s)},
 \quad Q(u,s)=\int_0^u\int_0^s q(v,t)\,dt\,dv .$$ Here $q$ is uniformly positive $C^\alpha$, $\alpha=3/4$, $T_{b_\infty}$ is bounded purely imaginary, and $\varepsilon=\pm1$ is the original sign. Let $C_N=F_N^*F_N,\ X_N=F_NF_N^*$ and $D_N=N A,\ A=\int_{I\times J}q>0$. Then $$\operatorname{Tr}C_N=D_N,\quad
  \operatorname{Tr}C_N^2=D_N+o(N),\quad
  \operatorname{Tr}C_N^3=D_N+o(N).                             \tag{1}$$ All traces unnormalized; both Gram operators have identical nonzero spectrum.

First omit only the bounded feedback in a comparison kernel $F_N^0$; it is restored below. Its left Gram $X_N^0$ satisfies $$N^{-1}|X_N^0(u,v)|\le C(1+N|u-v|)^{-\alpha}.                 \tag{2}$$ Indeed for $u\ne v$, set $y=\phi_{uv}(s)=[Q(u,s)-Q(v,s)]/(u-v)$, with $\phi'_{uv}(s)=\int_0^1q(v+t(u-v),s)dt$. This derivative is uniformly positive and $C^\alpha$. The amplitude $\sqrt{q(u,s)q(v,s)}/\phi'_{uv}(s)$, expressed in the new variable by the uniformly Lipschitz inverse, is uniformly $C^\alpha$ on a bounded interval. Its extension by zero has $L^1$ translation modulus at most $C|h|^\alpha$ (the two endpoints cost $O(|h|)$). The elementary Fourier translation bound, choosing a shift with opposite Fourier phase, gives decay $C(1+N|u-v|)^{-\alpha}$. The diagonal uses the trivial bound.

For fixed u in the interval interior and real w, as $N\to\infty$, $$N^{-1}X_N^0(u,u+w/N)\longrightarrow
 g_u(w)=\int_J q(u,s)e^{2\pi i\varepsilon w\,\partial_uQ(u,s)}ds
       =\int_{J_u}e^{2\pi i\varepsilon w y}\,dy ,$$ where $J_u=[\partial_uQ(u,s_-),\partial_uQ(u,s_+)]$ is an interval of length $A(u)=\int_Jq(u,s)ds$, because $\partial_s\partial_u Q=q>0$. The convergence uses uniform continuity of q and the fundamental theorem of calculus for the first partial derivative of Q. In the 2-cycle trace, rescale $v=u+w/N$ and divide by N. Bound (2) squared is integrable since $2\alpha>1$, so dominated convergence and Plancherel give $\int_I\int_{\mathbb R}|g_u(w)|^2dwdu=A$.

In the 3-cycle trace use $v=u+w_1/N,\ t=u+w_2/N$ and divide by N. The integrand tends to $g_u(w_1)g_u(w_2-w_1)g_u(-w_2)$. Extend it by zero when a rescaled point is outside I. An integrable dominating product is $$C G(w_1)G(w_2-w_1)G(w_2),\qquad G(w)=(1+|w|)^{-\alpha}.$$ Indeed $G\in L^{3/2}$ because $\alpha>2/3$, Young gives $G*G\in L^3$, and Hölder bounds the double integral by $\|G\|_{3/2}\|G*G\|_3$. For each u, evaluate the limiting double integral by Fourier convolution: $g_u*g_u=g_u$ because the corresponding compact interval indicator squares to itself. This equality follows directly by Plancherel on the $L^2$ interval indicator and the reflected translated Fourier function. Hence the double integral is $\int |g_u|^2=A(u)$. This proves the second and third moment statements for $F_N^0$.

Restoring the exact imaginary feedback costs $\|F_N-F_N^0\|_2=O(N^{-1/2})$; since each HS norm is $O(\sqrt N)$, $\|C_N-C_N^0\|_1=O(1)$, and likewise on the left. The Schur bound from (2) is $\|C_N^0\|=\|X_N^0\|\le C N^{1-\alpha}$; the actual norm obeys the same bound after the O(1) perturbation. Telescoping the jth powers in trace norm gives an $O(N^{(j-1)(1-\alpha)})=o(N)$ trace error for j=2,3. The first moment is exactly D_N by the unit feedback modulus. Thus (1) holds with the actual connector.

#### 2. Gram near-projections and pinching on mesoscopic coordinate partitions {#bgs-1495-pinched-chart-gram-near-projections-and-pinching-on-mesoscopic-coordinate-partitions}

It follows from (1) that $$\operatorname{Tr}C_N(C_N-I)^2=o(N)$$ and the same for $X_N$. If $X$ denotes either Gram matrix, let $E=\mathbf1_{[1/2,\infty)}(X)$. Then $$\|X-E\|_p=o(N^{1/p}),\qquad p=1,2,3 .                       \tag{3}$$ For $0\le\lambda<1/2$, $\lambda^p\le \lambda\le4\lambda(\lambda-1)^2$. For $\lambda\ge1/2$, the p=2,3 differences $|\lambda-1|^p$ are bounded by a fixed multiple of $\lambda(\lambda-1)^2$. For p=1, use $\operatorname{rank}E\le2\operatorname{Tr}X=O(N)$ and Cauchy--Schwarz with the p=2 bound. These give (3), including $\operatorname{rank}E=D_N+o(N)$.

Partition I and J into consecutive intervals, with numbers of cells $A_N=o(N)$ and $B_N=o(N)$. Write $\mathcal E_u(X)=\sum_a P_a X P_a,\ \mathcal E_s(C)=\sum_b Q_b C Q_b$ for the corresponding orthogonal pinchings. Here uppercase $Q_b$ is a cell projection, not the connector phase primitive $Q(u,s)$. Then $$\|X_N-\mathcal E_u(X_N)\|_p=o(N^{1/p}),\quad
 \|C_N-\mathcal E_s(C_N)\|_p=o(N^{1/p}),
 \qquad p=1,2,3.                                             \tag{4}$$ Proof for left Gram: the squared HS mass crossing interval boundaries for the uncorrected kernel, by (2), is at most $$C N^2\int_0^{|I|}(1+Nd)^{-2\alpha}\min(1,A_N d)\,dd
 \le C N(A_N/N)^{2\alpha-1}=o(N).$$ For fixed displacement d, the measure of u whose coordinate pair lies in different cells is bounded by the number of crossed boundary collars times d, and by the fixed total interval length. The integral inequality follows by splitting $w=Nd$ at $N/A_N$. The O(1) trace-norm perturbation to the actual connector Gram costs $o(N)$ squared HS mass by triangle inequality. The right Gram argument interchanges u,s and uses the same mixed-phase decay. Thus both pinching errors are o($\sqrt N$) in HS.

For trace norm and S3, first apply (3): $\|E-\mathcal E(E)\|_2=o(\sqrt N)$, since pinching is an orthogonal HS projection. With $P=\mathcal E(E)$, a positive contraction of trace $\operatorname{rank}E$, the exact relation is $\operatorname{Tr}(P-P^2)=\|E-P\|_2^2=o(N)$. Round each diagonal block by $E'=\mathbf1_{[1/2,1]}(P)$. The scalar bound $|\lambda-\mathbf1_{[1/2,1]}(\lambda)|^p\le2\lambda(1-\lambda)$ for $p=1,2,3$ gives $\|P-E'\|_p=o(N^{1/p})$. Both E and E' have rank O(N), so $\|E-E'\|_1\le\sqrt{\operatorname{rank}(E-E')}\|E-E'\|_2=o(N)$. Their bounded op norm and HS bound also give S3 error $o(N^{1/3})$. Thus $\|E-P\|_p=o(N^{1/p})$ for these p. Applying (3), the triangle inequality and Schatten pinching contraction yields (4).

#### 3. Exact 2-cycle with all independent proper cell labels, at the true critical partition sizes {#bgs-1495-pinched-chart-exact-2-cycle-with-all-independent-proper-cell-labels-at-the-true-critical-partition-sizes}

Define $F_{ab}=P_a F_N Q_b$, $\rho_N=\max_{ab}\|F_{ab}\|$. Let $Z_\ell(F_N)$ denote exactly the properly colored global alternating cell cycle sum defined in the weighted nonbacktracking cycle-sum definition; this finite sum of trace-class products is meaningful for HS connectors. There is a simple exact inclusion-exclusion in degree two, with no global unitary assumption: $$Z_2=
  \operatorname{Tr}C_N^2
  -\operatorname{Tr}[\mathcal E_u(X_N)]^2
  -\operatorname{Tr}[\mathcal E_s(C_N)]^2
  +\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^2.               \tag{5}$$ These four terms respectively allow all labels, force equal u labels, force equal s labels, and force both equalities. This is directly the trace expansion of the four-edge cycle; no approximate determinant is involved. By (1),(4) and the orthogonal HS pinching identity, if both numbers of cells are o(N), $$Z_2=-D_N+\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^2+o(N),
 \qquad 0\le\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^2
               \le\rho_N^2 D_N.                             \tag{6}$$

Suppose the maximum cell lengths $a_N,b_N\to0$ satisfy $N a_N b_N\le M_*$ for a fixed finite constant. The exact local Fourier scaling proved in the common-cell Fourier scaling lemma, applies uniformly to each such block: after scaling and removing the separated phases, its HS distance from the truncated Fourier operator of parameter $c_{ab}=N|I_a||J_b|q(u_a,s_b)$ tends uniformly to zero. This uses the positive bounded Hölder density and the bounded entire feedback, with $c_{ab}$ in a compact interval. Those Fourier operators have strictly subunit op norm for bounded c, uniformly by compactness, since a nonzero compact-supported input cannot also have compact-supported Fourier transform. Consequently eventually $\rho_N\le\rho_*<1$. Under these hypotheses (6) gives an actual strict sign: $$-D_N+o(N)\le Z_2\le-(1-\rho_*^2)D_N+o(N).$$ For instance uniform partitions of both axes at widths proportional to $N^{-1/2}$ meet all hypotheses. This is the full signed proper-cell integral, summed over all independent chart cell labels, not one selected fixed coloring. If $N a_N b_N\to0$, then already the block HS norm shows $\rho_N\to0$, and $Z_2=-D_N+o(N)$.

#### 4. Exact 3-cycle sign when the block norm is small, using the pinched vertex determinant {#bgs-1495-pinched-chart-exact-3-cycle-sign-when-the-block-norm-is-small-using-the-pinched-vertex-determinant}

Use the edge/vertex operators S,T,J,B from the preceding finite weighted nonbacktracking identity, initially after arbitrary finite-rank compression of each individual cell respecting the partition. The exact finite determinant identity still holds: $$\det(I-zB)=\det(I+zJ)\det(I-zT(I+zJ)^{-1}S).$$ The important corrected identity is $$\mathcal A=TS=\begin{pmatrix}0&F_N\\F_N^*&0\end{pmatrix},\qquad
 \mathcal D=TJS=\operatorname{diag}
                  (\mathcal E_u(X_N),\mathcal E_s(C_N)).$$ It is the **pinched** Gram, not $\mathcal A^2$. Equation (4) proves their difference is $o(N^{1/3})$ in S3 for the partitions here. Write $E_j=T J^j S,\ j\ge2$.

Assume $\rho_N\to0$, e.g. both cell widths $\asymp N^{-a}$, $1/2<a<1$. The following Schatten estimates follow from the exact block formulas and (1),(4): $$\begin{array}{ll}
 \|\mathcal A\|_6=O(N^{1/6}),&
 \|\mathcal D\|_3=O(N^{1/3}),\\
 \|E_2\|_2^2=2\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^3
                                    \le2\rho_N^4 D_N,&\\
 \|E_3\|_{3/2}\le\rho_N^2\|\mathcal D\|_{3/2}
                                  =O(\rho_N^2 N^{2/3}),&\\
 \|E_4\|_1\le2\rho_N^3 D_N,\quad
       \|E_4\|_2^2\le2\rho_N^8 D_N,&\\
 \|E_5\|_1\le2\rho_N^4 D_N.&
\end{array}                                                    \tag{7}$$ The even terms are off-diagonal blocks $F_{ab}(F_{ab}^*F_{ab})^{j/2}$ and adjoints; trace norms sum by triangle inequality and HS norms square by orthogonal block coordinates. The odd terms are positive diagonal sums of block Gram powers, hence $E_3\le\rho_N^2\mathcal D$; since $\operatorname{Tr}\mathcal D=O(N)$, $\operatorname{Tr}\mathcal D^3=O(N)$, interpolation gives its S$3/2$ bound. Interpolate trace and HS bounds for $E_4$ to obtain $\|E_4\|_{6/5}=o(N^{5/6})$. All $E_j$ with $2\le j\le5$ therefore obey $\|E_j\|_{6/(j+1)}=o(N^{(j+1)/6})$.

The coefficient of z\^6 of the vertex log determinant is a fixed finite sum of traces of products of coefficients of $$I-z\mathcal A+z^2\mathcal D-z^3 E_2+z^4 E_3-z^5 E_4+z^6 E_5.$$ Every such product has coefficient degrees summing to exactly 6. Noncommutative Hölder with exponents $6/j$ for each factor of degree j controls its trace by the product of those Schatten norms. By (4),(7), all terms containing an $E_j$ are o(N). Also replacing any degree-two $\mathcal D$ by $\mathcal A^2$ changes the trace by o(N). Thus only for this **fixed coefficient**, the leading vertex log agrees to o(N) with the log of $I-z\mathcal A+z^2\mathcal A^2$. That template has determinant $\det(I+z^2C_N+z^4C_N^2)$ by its singular-value 2x2 decomposition; its z\^6 log coefficient is $-2\operatorname{Tr}C_N^3/3$, from $(1-x)(1+x+x^2)=1-x^3$. The edge log coefficient z\^6 is bounded by $\frac13\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^3=o(N)$. The exact trace-walk identity gives the combined log coefficient $-Z_3/3$. We conclude $$Z_3=2D_N+o(N).                       \tag{8}$$ Unlike the withdrawn argument, no determinant estimate with an unpinched Gram at all radii is claimed. We only replaced it in a degree-six coefficient under the proven Schatten3 approximation (4). All finite compression coefficient identities pass to the actual infinite-dimensional HS operator cycle sums at fixed N: respect the finite cell partition in the increasing finite-rank approximations, take HS convergence of F, and use trace-ideal continuity of the finite products. This avoids any infinite ordinary determinant of a merely HS operator.

The same estimates yield $Z_3=2D_N+O(\rho_N^2 N)+o(N)$ if $\rho_N\le1$ without tending to zero (track the powers in (7)). Thus it remains positive for a sufficiently small fixed upper bound on the critical block norms. The universal sign in (8) as stated is only for $\rho_N\to0$.

#### 5. Scope {#bgs-1495-pinched-chart-scope}

These are exact global properly-colored **chart integrals**, not the earlier single-cell or fixed-color selection. They pay all cell-label entropy for fixed cycle length two and three, retain the actual nonlinear physical area phase and unit corrected feedback, and exhibit precise nonzero signed compensation (negative 2-cycle, positive 3-cycle). The k-source graph product has normalization $N^{-k}$ relative to these rescaled connector products. However arbitrary independent chart interval labels do not imply the earlier exact $d_i-1$ seam recovery: predecessor/successor distances may range from cell width to chart diameter, leading to different matching extensions. Thus these signs are not established for a once-counted complete physical primitive pair family. The original signed canonical and full positive Abel limits remain open. No changed coupling, phase model, or global exact unitarity of $F_N$ was assumed.

## Fixed higher cycle bounds and top perfect-matching sign in the actual chart kernel {#bgs-native-higher-chart-fixed-higher-cycle-bounds-and-top-perfect-matching-sign-in-the-actual-chart-kernel}

Continuation of the pinched-Gram chart theorem. This concerns the full properly colored chart integral with independent cell labels; physical global target cut recovery is not inferred.

#### 1. Uniform cell-count-free bound at each fixed longer cycle {#bgs-native-higher-chart-uniform-cell-count-free-bound-at-each-fixed-longer-cycle}

Let $F=F_N=\sqrt N K_N$ be the actual connector on fixed chart intervals, $C=F^*F$, $D=\operatorname{Tr}C\asymp N$. Keep the actual coordinate interval partitions, and assume the maximum block norm $\rho=\max_{ab}\|P_a F Q_b\|\le1$ eventually (this holds for the bounded critical area cells with a strict margin, from the audited local Fourier block limit). Denote by $Z_\ell$ the exact complete proper-label cycle sum.

The audited chart moment theorem gives $\operatorname{Tr}C,\operatorname{Tr}C^2,\operatorname{Tr}C^3=O(N)$, and $\|C\|=O(N^{1/4})$ from its fractional TT\* bound. By interpolation and the op-norm bound, for each fixed $p\ge1$, $$\operatorname{Tr}C^p\le C_p N^{\max(1,(p+1)/4)}.             \tag{1}$$ For $1\le p\le3$, the log-convex interpolation of the p=1,3 moments gives O(N). For p\>3, multiply the third moment by $\|C\|^{p-3}$.

**Claim.** For every fixed $\ell\ge3$, $$|Z_\ell|\le C_\ell N^{(\ell+1)/4}.          \tag{2}$$ There is no dependence on the number of cell labels in the constant. This uses the exact *pinched* degree expansion, with no global unitary or unpinched-Gram substitution.

Use the finite block edge operators of the unitary theorem, whose nonbacktracking/Sylvester identity is algebraically valid for finite rectangular F as well. Compress each cell to finite rank and then take the HS limit at fixed N and partition, as in the audited chart proof. The actual vertex terms are $$\mathcal A=TS=\begin{pmatrix}0&F\\F^*&0\end{pmatrix},\qquad
  \mathcal D=TJS=\operatorname{diag}
           (\mathcal E_u(FF^*),\mathcal E_s(F^*F)),
  \qquad E_j=TJ^jS\ (j\ge2).$$ The pinching is essential. The formal vertex matrix has degree-1 coefficient $-\mathcal A$, degree-2 coefficient $\mathcal D$, and subsequent degree-$j+1$ coefficients of alternating sign $E_j$.

For every coefficient of weight $w\le2\ell$, assign its Schatten exponent $p=2\ell/w$. Its pth Schatten norm power is $O_\ell(N^{(\ell+1)/4})$, as follows.

-   Weight 1: $\|\mathcal A\|_{2\ell}^{2\ell}=2\operatorname{Tr}C^\ell$ and (1).

-   Weight 2: $\|\mathcal D\|_\ell^\ell\le2\operatorname{Tr}C^\ell$ by Schatten pinching contraction.

-   Even $j=2n\ge2$, weight $w=j+1\ge3$: $E_j$ is the conjugate off-diagonal block operator with blocks $F_{ab}(F_{ab}^*F_{ab})^{n}$. As in the exact Bass proof, $\|E_j\|_1\le2\rho^{2n-1}D$, $\|E_j\|_2^2\le2\rho^{4n}D$, and $\|E_j\|\le\|F\|^2\rho^{2n-1}=O(N^{1/4})$ by row contraction and column square-sum. For $p\le2$, interpolation between the trace and squared HS norms gives $\|E_j\|_p^p=O(N)$. For $p\ge2$, $\|E_j\|_p^p\le\|E_j\|^{p-2}\|E_j\|_2^2\le C N^{1+(p-2)/4}$. Here $p\le2\ell/3\le\ell-1$, so that exponent is at most $(\ell+1)/4$.

-   Odd $j=2n+1\ge3$, weight $w=j+1\ge4$: $E_j$ is the positive diagonal sum of block Gram powers. Exactly $0\le E_j\le\rho^{2n}\mathcal D\le\mathcal D$, hence $\|E_j\|_p^p\le\operatorname{Tr}\mathcal D^p\le2\operatorname{Tr}C^p$. Since $p\le\ell/2$, (1) gives at most $C_\ell N^{(\ell+1)/4}$.

Expand the coefficient of degree $2\ell$ in the formal vertex trace log. Every term is the trace of a product of coefficient operators whose positive integer weights sum to exactly $2\ell$. By generalized Schatten Hölder with the assigned reciprocal exponents adding to 1, every such trace has bound $C_\ell N^{(\ell+1)/4}$. There are finitely many products depending only on $\ell$. The edge log coefficient is bounded by $\ell^{-1}\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^\ell\le D/\ell$ as $\rho\le1$. The exact nonbacktracking closed-walk contraction makes the log coefficient $-Z_\ell/\ell$, proving (2) at finite rank. The fixed-degree identities pass to the actual connector in HS norm with fixed N and its finite partition; the bound on each finite compression follows from (1) for the actual F by ideal norm contraction, and the block bounds remain valid. Thus no infinite ordinary determinant or uniform finite-rank cutoff is required.

#### 2. Aggregate leading perfect-matching sign, all cyclic orders at fixed k divisible by four {#bgs-native-higher-chart-aggregate-leading-perfect-matching-sign-all-cyclic-orders-at-fixed-k-divisible-by-four}

Use the bounded-critical spatial interval partitions of the audited chart repair: both numbers of cell intervals o(N), both maximum widths tending to zero, product $Na_Nb_N$ bounded. The local Fourier operator norm gap gives $\rho\le\rho_*<1$. The exact $\ell=2$ theorem from that repair gives $Z_2=-D+\sum_{ab}\operatorname{Tr}(F_{ab}^*F_{ab})^2+o(N)$; therefore $-Z_2\asymp N$, strictly positive.

Fix $k\ge4$, $4\mid k$, and $\sigma$ the full k-cycle. Sum over every full k-cycle $\tau$ with no common directed edge. For each pair, the bipartite graph of the area integral has alternating relative-permutation cycles $\gamma$ of lengths $|\gamma|\ge2$. Sum independently over all chart cell labels with distinct neighboring labels along both shores. The integral factorizes exactly over these cycles; in normalized connector units its weight is $\prod_\gamma Z_{|\gamma|}$. The original area-kernel normalization is $N^{-k}$ times this weight. These are precisely the unrestricted global proper-cell integrals, not once-counted physical primitive pairs.

Let $c_k$ be the number of admitted $\tau$ having only length-2 relative cycles. It is a fixed strictly positive integer: take $\pi=\sigma^{k/2}$, a fixed-point-free involution, and $\tau=\sigma\pi=\sigma^{1+k/2}$. Since $4\mid k$, $\gcd(k,1+k/2)=1$, so $\tau$ is a k-cycle. It has no common directed edge. (The precise count is supplied by the earlier exact matching theorem, TRACE-1397; positivity alone is sufficient.)

Every such contribution is $Z_2^{k/2}$, positive and of order $N^{k/2}$, because k/2 is even. For any other admitted lower order, at least one relative cycle has length $\ell\ge3$. A length-2 cycle costs $O(N)$; each longer one by (2) costs $O_\ell(N^{(\ell+1)/4})$ rather than $N^{\ell/2}$, gaining $(\ell-1)/4\ge1/2$ in the exponent. As $\sum_\gamma|\gamma|=k$, the entire other term is $O_k(N^{k/2-1/2})$; there are only finitely many such $\tau$ for the chosen fixed k. Consequently $$\sum_{\substack{\tau\ {\rm k-cycle}\\\tau(i)\ne\sigma(i)}}
                \prod_\gamma Z_{|\gamma|}
    =c_k Z_2^{k/2}+O_k(N^{k/2-1/2})
    \asymp N^{k/2}>0 .$$ This says arbitrary independent-cell label entropy and all permitted permutations do not themselves cancel the full critical chart family. It is a stronger fixed-k operator result than the separate 2/3 cycles; no uniform growing-k bound is claimed. Nor is the signed leading chart result transferred to a physical partner sum: the earlier exact seam recovery uses common-scale local clusters, not arbitrary independently chosen cell labels across the chart.

Elementary verifiable parts are finite-degree trace expansion and generalized Schatten Hölder with exponent sum one, plus the relative-permutation construction $\sigma^{k/2}$. No formal proof compilation is claimed.
