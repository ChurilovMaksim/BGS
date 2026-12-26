# Hard-avoiding invariant joinings and their realization by asymptotically commuting unitaries

**Registry:** BGS-TRACE-1442.

# Hard-avoiding invariant area joinings and their unitary realization {#sec:native-hard-avoiding-joining-realization}

Exact one-body area marginals and qualitative near-invariance do not by themselves eliminate the hard exterior. We prove this in two steps. First, the literal classical map admits an invariant self-joining of physical area supported on a fixed full diagonal-avoidance trap. Second, every invariant area self-joining is attainable as a coherent-state limit of actual finite unitaries with vanishing normalized Hilbert--Schmidt commutator with the literal quantum map. The realization does not impose a rate of vanishing and does not identify these unitaries with powers of the map.

## A hard-avoiding joining of the actual classical dynamics

Let $F$ be the literal mixing area-preserving map and $m_0$ normalized physical area on the torus. A self-joining is a probability measure on the product torus invariant under $F\times F$ whose two marginals are $m_0$. We use the genuine sufficiently fine two-sided Markov coding $\pi:\Sigma_A\to\mathbb T^2$, with $\pi\sigma=F\pi$, and its stationary Gibbs probability $\mu$ for the negative geometric unstable potential at pressure zero, so $\pi_*\mu=m_0$. The actual geometric and Gibbs estimates used in the earlier two-encounter bound give a fixed small $\rho>0$, a uniform $C_B>0$, and $$m_0(B_L(x,\rho))\le C_B e^{-S_L\phi(x)}
                       \le C_B5^{-L},
 \label{eq:joining-native-bowen-ball}$$ where $B_L(x,\rho)$ denotes the closed physical Bowen ball at forward dates $0,\ldots,L-1$ and $\phi\ge \log5$ is the adapted unstable log multiplier. A sufficiently fine genuine Markov partition may be chosen with diameter $\delta<\rho/10$. Each projected symbol belongs to the corresponding closed rectangle. No uniqueness of coding on partition boundaries is needed.

#### Claim.

There exists a fixed $r_*>0$ and a self-joining $J$ satisfying $$J\{(x,y):d(F^j x,F^j y)\ge r_*
                  \text{ for every }j\in\mathbb Z\}=1.
 \label{eq:joining-hard-full-trap}$$ In particular, no universal statement asserting the impossibility of invariant full-area-marginal joinings outside every sufficiently small fixed diagonal hole can hold for the actual physical map.

### Uniform conditional block domination

For any admissible finite history $u$ of positive Gibbs cylinder mass, any word $w$, and a fixed $C_G\ge1$, $$\frac{\mu([uw])}{\mu([u])}\le C_G\mu([w]).
 \label{eq:joining-conditional-Gibbs}$$ This bound is uniform in both word lengths and all histories. For inadmissible concatenations the numerator is zero. Otherwise choose a common two-sided extension of the concatenated word and apply the upper Gibbs cylinder inequality to $[uw]$ and the lower inequalities to $[u]$ and $[w]$, using the shifted extension for the last word. The potential sum splits exactly at the joining date; the product of the three fixed Gibbs constants gives $C_G$. The empty history is immediate. Thus the sequential construction below does not incur any growing constant by conditioning on longer finite histories.

### Matching words with robust separation

Put $r=\rho/4$. For a fixed block length $L$, choose any two-sided extension of each admissible $L$-word $w$, and denote its projected physical point by $x_w$. Declare a pair of words $w,v$ forbidden if $$d(F^j x_w,F^j x_v)\le r+2\delta
                        \quad(0\le j<L).
 \label{eq:joining-forbidden-words}$$ This is a symmetric finite relation. For any fixed $w$, the union of cylinders of $v$ forbidden with $w$ projects inside $B_L(x_w,\rho)$. Indeed every physical extension of $v$ stays within $\delta$ of the chosen representative orbit at each block date, so its distance from the orbit of $x_w$ is at most $r+3\delta<\rho$. By [\[eq:joining-native-bowen-ball\]](#eq:joining-native-bowen-ball){reference-type="eqref" reference="eq:joining-native-bowen-ball"} and [\[eq:joining-conditional-Gibbs\]](#eq:joining-conditional-Gibbs){reference-type="eqref" reference="eq:joining-conditional-Gibbs"}, the forbidden set has mass at most $C_G C_B5^{-L}$ under any next-block distribution conditioned on a finite history, for either shore. Choose one fixed integer $L$ with $$C_G C_B5^{-L}<\tfrac12.
 \label{eq:joining-block-choice}$$

Given arbitrary two such conditional block distributions $p,q$, their finite transport can be coupled entirely on the allowed relation. Here is the weighted Hall verification. For a nonempty subset $S$ of rows with $p(S)\le1/2$, the union of its allowed neighbors has $q$-mass greater than $1/2$, by the forbidden bound for any one of its rows. If $p(S)>1/2$, every column has an allowed neighbor in $S$, since its forbidden row mass is less than $1/2$. In that case its allowed-neighbor mass is one. The empty subset is trivial. These are the weighted Hall inequalities $q(N(S))\ge p(S)$; the finite capacitated max-flow/min-cut theorem, with source-row capacities $p(w)$, allowed row-column edges of capacity one, and column-sink capacities $q(v)$, yields a transport of mass one. Zero-probability words cause no difficulty.

For every allowed pair there is a block date at which the representative distance is strictly greater than $r+2\delta$. For *every* pair of two-sided extensions of those words, the distance at that date is strictly greater than $r$ by the two individual rectangle diameter bounds. This is the crucial robust safety property: it is independent of the choice of representatives, past extensions, and any boundary coding ambiguity.

### Exact marginals, stationarization and the full trap

Construct two one-sided sequences jointly in consecutive $L$-blocks. Couple their first blocks by the preceding finite transport. Given their pair of finite histories at a later block boundary, use for each shore its Gibbs next-block law conditioned only on its own history, and apply the same transport. There are only finitely many possible histories at each stage, so there is no measurable selection problem; choose any of the finite transports for each pair of positive-probability histories. The resulting consistent finite cylinder laws define a joint probability on one-sided sequences. By induction each one-sided marginal is exactly the one-sided restriction of $\mu$: its conditional next-block law is the prescribed own-history law for every partner history. All concatenations are admissible, and the allowed-word condition holds almost surely in every nonnegative block, by countable intersection.

Extend each one-sided sequence to a two-sided one by its conditional Gibbs past given its own entire future, independently between the shores conditional on their pair of futures. Regular conditional laws exist on these compact metrizable symbolic spaces. This restores the two exact full Gibbs marginals. No conditional domination on the infinite past was used. All block safety properties are unchanged for every such extension. Push forward by $\pi\times\pi$ to obtain a probability $J_0$ with both marginals exactly $m_0$.

Let $\Lambda_0\ge1$ be a fixed common Lipschitz bound for $F,F^{-1}$ in the physical metric. At each nonnegative date $t$ the block containing $t$ has a date $s$ with separation greater than $r$, and $|s-t|\le L-1$. Thus separation at $t$ is greater than $r\Lambda_0^{-(L-1)}$. Set $$r_*=r\Lambda_0^{-L}>0.
 \label{eq:joining-hard-radius}$$ Average the forward product translates of $J_0$, $$J_T=\frac1T\sum_{q=0}^{T-1}(F\times F)^q_*J_0,$$ and take a weak limit along a subsequence as $T\to\infty$. Compactness supplies a limit $J$; the translate difference telescopes to two probability terms divided by $T$, so $J$ is invariant. Projection preserves both marginals $m_0$. For each fixed integer $K\ge0$, the closed set $$\{(x,y):d(F^j x,F^j y)\ge r_*
                                  \text{ for all } |j|\le K\}$$ has $J_T$-mass at least $1-K/T$ because every translate with $q\ge K$ uses only nonnegative original dates. The closed-set Portmanteau inequality gives $J$-mass one. Intersecting over $K$ proves [\[eq:joining-hard-full-trap\]](#eq:joining-hard-full-trap){reference-type="eqref" reference="eq:joining-hard-full-trap"}. Ergodicity of $m_0$ also allows an ergodic component of $J$ to be chosen with both marginals still $m_0$: the projected invariant component measures average to the ergodic measure, so almost every projected component equals it on both shores. The full trap has mass one on almost every component as well.

The radius [\[eq:joining-hard-radius\]](#eq:joining-hard-radius){reference-type="eqref" reference="eq:joining-hard-radius"} is fixed in terms of actual Gibbs and geometric constants, independently of $N$. It is not asserted numerically larger than every previously chosen aperture radius. The result is consistent with singularity of nonhomoclinic translation graphs and with the positive displacement entropy constraint for invariant area-marginal trapped joinings. Those results exclude certain individual displacement correspondences; the construction above does not use such a fixed graph. Nor does it establish a bounded relative expansion cocycle or an opposing-aspect mirror relation.

## Characterization of attainable invariant joinings

Let $U_N$ be the literal quantum map along $N=41^n$. Use the actual normalized torus Gaussian coherent frame $\{\psi_x\}$ on the $N^{-1}$-mesh and its exact resolution of the identity, and put $$\operatorname{AW}_N(f)=\frac1N\sum_x f(x)
                  |\psi_x\rangle\langle\psi_x|,
 \qquad
 \mu_{V,N}(x,y)=\frac1{N^3}
                  |\langle\psi_y,V_N\psi_x\rangle|^2
 \label{eq:joining-coherent-definition}$$ for an exact unitary $V_N$. Here $\sum_x|\psi_x\rangle\langle\psi_x|=NI$. The first coordinate of a joining is the source and the second is the target. Both marginals of $\mu_{V,N}$ are exactly the uniform physical mesh, and its integral against a product test is $$\int f(x)g(y)\,d\mu_{V,N}
  =\operatorname{tr}_N\!\left(
       \operatorname{AW}_N(g)V_N\operatorname{AW}_N(f)V_N^*
                         \right),
 \label{eq:joining-coherent-product-test}$$ where $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$.

#### Claim.

A probability $J$ on the physical product torus is a weak limit along the literal tower of $\mu_{V,N}$ for exact unitaries $V_N$ satisfying $$\|U_NV_N-V_NU_N\|_{2,N}\longrightarrow0,
 \qquad \|T\|_{2,N}^2=\operatorname{tr}_N(T^*T),
 \label{eq:joining-qualitative-commutator}$$ if and only if $J$ is an invariant self-joining of area. The statement concerns arbitrary exact finite unitaries, not powers of $U_N$, and requires no specified rate in [\[eq:joining-qualitative-commutator\]](#eq:joining-qualitative-commutator){reference-type="eqref" reference="eq:joining-qualitative-commutator"}.

### Necessity

The marginals follow from the frame identity. The product test [\[eq:joining-coherent-product-test\]](#eq:joining-coherent-product-test){reference-type="eqref" reference="eq:joining-coherent-product-test"} changes by at most $2\|f\|_\infty\|g\|_\infty\|[U_N,V_N]\|_{2,N}$ when $V_N$ is replaced by $U_NV_NU_N^*$, by normalized Hilbert--Schmidt Cauchy--Schwarz, unitarity and the contractivity of anti-Wick quantization. Fixed-time actual Egorov in the state orientation of $F$, together with the fixed-symbol Weyl--anti-Wick comparison, identifies the new smooth product test with the test in which both symbols have been composed with the same signed $F$, up to $o(1)$ in operator norm. The weak limit is therefore invariant under $F\times F$. Finite linear combinations of smooth product tests are uniformly dense in the continuous functions on the compact product torus. This proves the necessary condition.

### Finite compact towers

For sufficiency, fix a stage with integer height $H\ge2$, uncovered mass $\epsilon>0$, transport slack $0<\eta<1$, and maximal physical cell diameter $\delta_1>0$. Before taking $N$ large, construct a measurable disjoint $H$-tower with total area greater than $1-\epsilon/2$. Here is an elementary construction. Choose a positive-area measurable set $A$ of area less than $\epsilon/(2H)$. Ergodicity and recurrence imply almost every point visits it in both signed directions. Partition $A$ into first-return sets $A_n$ of return time $n$. Their levels $F^j A_n$, $0\le j<n$, cover almost everywhere and are disjoint modulo null sets by the last-visit decomposition. Cut each return tower into consecutive $H$-level segments, leaving fewer than $H$ levels at its top. Their total leftover area is less than $H m_0(A)<\epsilon/2$. The union of the first levels of the $H$-segments is a base $B$ with the required tower. Remove from $B$ the finitely many inverse images of null pairwise level intersections, so its levels are literally disjoint.

Let $\Lambda\ge1$ be a common Lipschitz bound of the actual signed map. Partition $B$ into finitely many measurable base cells of diameter less than $\delta_1/(4\Lambda^H)$; omit zero-area pieces. By inner regularity choose compact subsets $B_a$, $1\le a\le A_0$, from the cells, of positive areas $b_a=m_0(B_a)$, discarding total base area less than $\epsilon/(2H)$. Their compact level cells $$B_{a,i}=F^iB_a,\quad 0\le i<H,\qquad
     T=\bigcup_{a,i}B_{a,i}$$ are pairwise disjoint, have diameter less than $\delta_1/4$, and $$m_0(T)>1-\epsilon,\qquad
                  \sum_a b_a\le 1/H.
 \label{eq:joining-tower-area}$$ The finite disjoint compact family has positive pairwise separation. Choose pairwise disjoint open neighborhoods $O_{a,i}$ of these compact cells with diameter at most $\delta_1$. Choose a sufficiently small open neighborhood $O_a$ of $B_a$ whose closure is contained in $\bigcap_i F^{-i}(O_{a,i})$. Fix a smooth $0\le\chi_a\le1$, equal to one on $B_a$, supported in $O_a$. For every $(a,i)$, choose a smooth $0\le a_{a,i}\le1$ supported in $O_{a,i}$ and equal to one on the compact set $F^i(\operatorname{supp}\chi_a)$. In particular $$a_{a,i}\circ F^i\ge\chi_a.
 \label{eq:joining-level-mask-domination}$$ All choices in this finite stage remain fixed as $N\to\infty$.

### Simultaneous quantum level subspaces

For the positive contraction $B_{a,N}=\operatorname{AW}_N(\chi_a)$ and every fixed integer $p\ge1$, the fixed-symbol trace moment satisfies $$\operatorname{tr}_N(B_{a,N}^p)\longrightarrow
                 \int\chi_a^p\,dm_0\ge b_a.
 \label{eq:joining-AW-moments}$$ This follows directly from fixed-symbol Weyl--anti-Wick comparison and the finite Weyl product. Indeed the operator norm comparison and a fixed-length telescoping product reduce the assertion to the Weyl trace moment. Approximate the fixed smooth symbol by a finite trigonometric polynomial in absolutely summable Fourier norm; the corresponding operator norm error is bounded by that Fourier norm because the exact Weyl characters are unitary. For that fixed polynomial, each finite ordinary Weyl product phase tends to one and the normalized trace vanishes unless the summed mode is zero modulo $N$; for large $N$ this is precisely equality to zero as an integer vector. The limit is the classical Fourier constant coefficient of the $p$-th power. Approximation proves [\[eq:joining-AW-moments\]](#eq:joining-AW-moments){reference-type="eqref" reference="eq:joining-AW-moments"}. No growing-$p$ trace estimate is assumed.

For fixed $0<\gamma<1$, the contribution to the trace of $B_{a,N}^p$ from eigenvalues below $1-\gamma$ is at most $N(1-\gamma)^p$. Each of the remaining eigenvalues contributes at most one. Its high spectral subspace therefore has dimension at least $N[b_a-(1-\gamma)^p-o(1)]$. For each fixed $\gamma$, choose one fixed $p$ with $(1-\gamma)^p<\eta b_a/8$ for all the finitely many positive $b_a$, and then take $N$ sufficiently large. A diagonal choice of $\gamma=\gamma_N\to0$ along the actual tower now gives high spectral subspaces of ranks at least $\lfloor(1-\eta/2)Nb_a\rfloor$. Choose a subspace $E_{a,N}$ of exactly that rank inside each, so for every unit $v\in E_{a,N}$, $$\langle v,\operatorname{AW}_N(\chi_a)v\rangle
                                \ge1-\gamma_N.
 \label{eq:joining-initial-rank-localization}$$ This uses fixed-$p$ limits at each diagonal stage and supplies no quantitative growing-height estimate.

By [\[eq:joining-level-mask-domination\]](#eq:joining-level-mask-domination){reference-type="eqref" reference="eq:joining-level-mask-domination"}, fixed-time actual Egorov and positivity of anti-Wick quantization, every unit vector in $U_N^i E_{a,N}$ has expectation at least $1-o(1)$ in $A_{a,i,N}=\operatorname{AW}_N(a_{a,i})$. The statement uses the physical state orientation of $U_N$; if written in the inverse state convention, the argument uses $F^{-1}$ throughout, with the same invariant joinings. The disjoint supports of the masks give $A_{a,i,N}+A_{b,j,N}\le I$ for distinct labels. Inserting one positive effect and its complement in the inner product of any two corresponding unit vectors gives $o(1)$ by Cauchy--Schwarz, $A^2\le A$, and $(I-A)^2\le I-A$. As in the preceding hard-compression rank argument, this is an operator-norm bound on the entire off-diagonal Gram block.

Let $\mathcal S_N$ be synthesis of $U_N^i|_{E_{a,N}}$ from the external orthogonal direct sum of copies of those spaces at each level. Its Gram diagonal blocks are identity, and all off-diagonal block norms are $o(1)$. The number of blocks $H A_0$ is fixed at this stage, so block Schur gives $\|\mathcal S_N^*\mathcal S_N-I\|=o(1)$. Polar normalization yields an exact isometry $$\mathcal T_N=\mathcal S_N
                     (\mathcal S_N^*\mathcal S_N)^{-1/2}.$$ Write $T_{a,i}:E_{a,N}\to\mathbb C^N$ for its restrictions to the respective external summands. Their image spaces are exactly pairwise orthogonal, and $$\begin{aligned}
 \|T_{a,i}-U_N^i|_{E_{a,N}}\|&=o(1), \nonumber\\
 \|U_NT_{a,i}-T_{a,i+1}\|&=o(1)\quad(0\le i<H-1).
 \label{eq:joining-quantum-level-shift}
\end{aligned}$$ They retain the uniform $1-o(1)$ expectation in their respective local masks. No error is summed over the rank of any level subspace.

### Integer transport on diagonal routes

For each pair of base labels $a,b$ and each integer offset $d$ with $-H+1\le d\le H-1$, let $$I_d=\{i:0\le i<H,\ 0\le i+d<H\},
       \qquad J_d=I_d+d.$$ They are finite integer intervals. For the given invariant joining $J$, define $$w_{ab,d}=J(B_{a,i}\times B_{b,i+d}),
                         \quad i\in I_d .$$ It is independent of $i$ because simultaneous shifts send one such rectangle exactly to the next along the interval. Disjointness of the target cells and the marginal property give $$\sum_{b,d:i\in I_d}w_{ab,d}\le b_a
                   \quad\text{for each }(a,i),$$ and similarly $\sum_{a,d:k\in J_d}w_{ab,d}\le b_b$ for each target label and level $(b,k)$. Set the integer route rank $$r_{ab,d}=\lfloor(1-\eta)Nw_{ab,d}\rfloor .
 \label{eq:joining-route-ranks}$$ At each source level the sum of the demanded ranks is at most $\lfloor(1-\eta)N b_a\rfloor\le\dim E_{a,N}$, and likewise on the target side.

The same allocated basis colors must persist along an entire route. For a fixed source label $a$, take the multiset of intervals $I_d$ indexed by $(b,d)$ with multiplicity $r_{ab,d}$. Color them with $\dim E_{a,N}$ colors so overlapping intervals receive distinct colors. This follows directly by sorting intervals by increasing left endpoint and assigning each an available color not used by earlier intervals overlapping that endpoint; the total number containing that date does not exceed the maximum load just established. Release a color only after its right endpoint, and treat repeated intervals as separate copies. Use a fixed orthonormal basis of $E_{a,N}$ indexed by these colors. Independently for each target label $b$, apply the same construction to the intervals $J_d$ indexed by $(a,d)$, using an orthonormal basis of $E_{b,N}$. The source and target allocations may differ.

For every route choose a bijection between its allocated source and target colors. For each paired color and each $i\in I_d$, send the source basis vector $T_{a,i}e_{\mathrm{src}}$ to $T_{b,i+d}e_{\mathrm{tgt}}$. The constant route colors and the interval coloring ensure that no source vector and no target vector is used twice, including at interval endpoints. Exact orthogonality of the quantum level spaces makes this map a partial isometry. Complete it arbitrarily to an exact unitary $V_N$ by identifying the orthogonal complements of its domain and range, which have equal dimension.

The number $K_N$ of assigned basis vectors has the exact limiting count $$\begin{aligned}
 \frac{K_N}{N}
   &=\frac1N\sum_{a,b,d}r_{ab,d}|I_d| \nonumber\\
   &\longrightarrow (1-\eta)\sum_{a,b,d}w_{ab,d}|I_d|
            =(1-\eta)J(T\times T)
            \ge (1-\eta)(1-2\epsilon).
 \label{eq:joining-assigned-rank}
\end{aligned}$$ Indeed all the level rectangles partition $T\times T$; the number of route labels is fixed, so integer rounding contributes $o(1)$. The unassigned fraction thus has limsup at most $\eta+2\epsilon$.

### The commutator and the two endpoint counts

For an assigned source vector at a nonterminal route date, [\[eq:joining-quantum-level-shift\]](#eq:joining-quantum-level-shift){reference-type="eqref" reference="eq:joining-quantum-level-shift"} and the persistence of the paired colors imply that the two vectors $V_NU_N T_{a,i}e_{\mathrm{src}}$ and $U_NV_N T_{a,i}e_{\mathrm{src}}$ are both within $o(1)$ of $T_{b,i+d+1}e_{\mathrm{tgt}}$. The errors are uniform over basis colors by the operator-norm shift comparison.

A route terminal vector has either source level $i=H-1$ or target level $i+d=H-1$, or both. Because each used source and target vector is distinct, the total number of terminal domain vectors is at most $$\sum_a\dim E_{a,N}+\sum_b\dim E_{b,N}
                    \le2N\sum_a b_a\le2N/H.$$ Thus both endpoint types are accounted for, independently of the number of routes or their offsets. For unassigned and terminal basis vectors the commutator norm is at most two. Complete the assigned domain vectors to a full orthonormal basis, sum squared commutator norms, and use [\[eq:joining-assigned-rank\]](#eq:joining-assigned-rank){reference-type="eqref" reference="eq:joining-assigned-rank"}. We obtain $$\limsup_N\|[U_N,V_N]\|_{2,N}^2
                        \le4(\eta+2\epsilon+2/H).
 \label{eq:joining-stage-commutator}$$

### Recovery of the target joining

Fix representative points $x_{a,i}\in B_{a,i}$. The coherent analysis map $$v\longmapsto\big(N^{-1/2}
                         \langle\psi_x,v\rangle\big)_x$$ is an isometry, and anti-Wick quantization is its compression of diagonal multiplication by the symbol. For a continuous, possibly complex, test $f$, and a unit vector $v$ in the exact quantum level space for $(a,i)$, this implies $$\begin{aligned}
 &\|(\operatorname{AW}_N(f)-f(x_{a,i}))v\|^2 \nonumber\\
 &\qquad\le\frac1N\sum_x |f(x)-f(x_{a,i})|^2
                                  |\langle\psi_x,v\rangle|^2 \nonumber\\
 &\qquad\le \omega_f(\delta_1)^2
                                +4\|f\|_\infty^2 o(1),
 \label{eq:joining-test-on-level}
\end{aligned}$$ where $\omega_f$ is the uniform modulus of continuity. The last inequality follows from $1-o(1)$ expectation in the local level effect, supported in the diameter-$\delta_1$ neighborhood $O_{a,i}$; coherent mass outside that neighborhood is at most one minus the effect expectation. The estimate is uniform over the entire level subspace, not just chosen basis vectors.

For a source vector $v$ assigned from $(a,i)$ to $(b,k)$, its image $V_Nv$ is exactly the designated target vector. Apply [\[eq:joining-test-on-level\]](#eq:joining-test-on-level){reference-type="eqref" reference="eq:joining-test-on-level"} to the source and target in the normalized trace [\[eq:joining-coherent-product-test\]](#eq:joining-coherent-product-test){reference-type="eqref" reference="eq:joining-coherent-product-test"}, written in the assigned domain basis and its arbitrary completion. Each assigned summand differs from $f(x_{a,i})g(x_{b,k})$ by at most $$\|g\|_\infty\omega_f(\delta_1)
       +\|f\|_\infty\omega_g(\delta_1)+o(1).$$ The unassigned fraction contributes at most $(1-K_N/N)\|f\|_\infty\|g\|_\infty$. The exact route weights [\[eq:joining-route-ranks\]](#eq:joining-route-ranks){reference-type="eqref" reference="eq:joining-route-ranks"}, and continuity on each level rectangle, now compare the representative sum to the integral against $J$. The integer rounding error is $o(1)$; the scale factor $1-\eta$ and the mass outside $T\times T$ cost at most a constant times $(\eta+\epsilon)\|f\|_\infty\|g\|_\infty$. Therefore $$\begin{aligned}
 &\left|\int f(x)g(y)\,d\mu_{V,N}
                   -\int f(x)g(y)\,dJ\right| \nonumber\\
 &\quad\le
 C\big(\|g\|_\infty\omega_f(\delta_1)
        +\|f\|_\infty\omega_g(\delta_1)
        +(\eta+\epsilon)\|f\|_\infty\|g\|_\infty\big)+o(1)
 \label{eq:joining-stage-product-convergence}
\end{aligned}$$ at this fixed stage. This proof uses the exact trace pairing and coherent-frame analysis rather than any assumption of independent Husimi contributions.

Finally select stages $H\to\infty$, $\epsilon\to0$, $\eta\to0$, and $\delta_1\to0$. All the choices of each stage are fixed before $N$ grows. Take strictly increasing integer thresholds $n_l\to\infty$ along the literal tower, so for every $N=41^n$ with $n\ge n_l$ the stage-$l$ ranks, localization errors, and shift operator errors satisfy the construction and tend to zero up to an additional error $1/l$. This is possible by the fixed-stage results; the uniform mask localization supplies [\[eq:joining-stage-product-convergence\]](#eq:joining-stage-product-convergence){reference-type="eqref" reference="eq:joining-stage-product-convergence"} for every fixed continuous product test via its modulus. At $n$ use the most recent stage with $n_l\le n$, completing arbitrarily over finitely many initial dimensions. Equations [\[eq:joining-stage-commutator\]](#eq:joining-stage-commutator){reference-type="eqref" reference="eq:joining-stage-commutator"} and [\[eq:joining-stage-product-convergence\]](#eq:joining-stage-product-convergence){reference-type="eqref" reference="eq:joining-stage-product-convergence"} give the exact unitary sequence along the entire tower, with residual tending to zero and weak convergence to $J$. The latter follows first on continuous product tests and then, by their uniform density and total mass one, on all continuous product-space tests. This proves the claimed characterization.

## Native hard-exterior consequences and scope

Take the actual hard-avoiding joining of [\[eq:joining-hard-full-trap\]](#eq:joining-hard-full-trap){reference-type="eqref" reference="eq:joining-hard-full-trap"}, choose any smaller fixed aperture hole radius $r_1<r_*$, and let $P_N$ be the actual hard doubled difference aperture outside that hole. Choose a smooth fixed function $p$ of physical difference, taking values in $[0,1]$, equal to one for distances at least $r_*$, and supported strictly at distances greater than $r_1$. Its exact Weyl quantization $M_N$ is the commuting chord multiplier satisfying $0\le M_N\le P_N$. To check the convention, $W_\ell\otimes\overline{W_\ell}$ acts by conjugation by $W_\ell$, and on $\operatorname{vec}(W_k)/\sqrt N$ it acts with eigenphase $\exp(\pm2\pi i\Omega(\ell,k)/N)$, the full symplectic character. The signed relabeling of the chord grid and the reflection of the second leg therefore represent the character of the physical difference, not a physical sum. The fixed-symbol doubled Weyl--anti-Wick comparison gives $\|M_N-\operatorname{AW}_{N,2}(p)\|=o(1)$, where the latter is the actual doubled coherent quantization.

Put $v_N=\operatorname{vec}(V_N)/\sqrt N$ for the sequence just constructed. Its doubled coherent probability, with output/input leg ordering and the second reflection included, is exactly $\mu_{V,N}$: the product coherent overlap is $N^{-1/2}\langle\psi_y,V_N\psi_x\rangle$ and the product frame weight is $N^{-2}$. Hence $\langle v_N,\operatorname{AW}_{N,2}(p)v_N\rangle\to1$ by weak convergence to the hard-avoiding joining. Multiplier domination and the fixed-symbol comparison give $$\|(I-P_N)v_N\|\longrightarrow0,\qquad
          \|(Q_N-I)v_N\|
             =\|U_NV_N-V_NU_N\|_{2,N}\longrightarrow0,
 \label{eq:joining-hard-unitary-near-vectors}$$ where $Q_N=U_N\otimes\overline{U_N}$. The vectors have norm one and exact vectorized-unitary marginals. Projection and renormalization inside $\operatorname{ran}P_N$ would preserve qualitative residual convergence, though the projected vector need not remain a vectorized unitary.

This is a genuine obstruction for general unitary-marginal near-vectors of the actual doubled map. It excludes any proposed uniform hard-exterior inverse theorem based solely on a qualitative $o(1)$ residual, exact unitary marginals, fixed-time Egorov and invariant hard classical survival. It does not refute a theorem requiring a much smaller residual, such as $o((\log N)^{-3})$ or a Planck-scale residual. The stage choice above supplies no rate of convergence, and the constructed unitaries are not shown to be actual clock powers, exact centralizers or spectral functions of $U_N$. Neither the full canonical positive Planck Abel trace nor the noiseless BGS limit follows from this construction.

## A joint restriction on simultaneous exact clock powers {#subsec:joining-simultaneous-composition}

The preceding characterization realizes each invariant area joining separately by an asymptotically commuting-with-$U_N$ unitary. It does not imply that different such realizing sequences commute mutually. Exact clock powers have an additional joint restriction when a deterministic graph occurs in a limit.

Suppose along a common subsequence that two sequences of exact unitaries $V_N,W_N$ have coherent couplings $$\mu_{V,N}\longrightarrow(\operatorname{id},R)_*m_0,
             \qquad
             \mu_{W,N}\longrightarrow J ,$$ where $R$ is an invertible measurable area-preserving transformation, defined modulo null sets, and $J$ is any area self-coupling. No regularity of $R$ is required. Then $$\begin{split}
 \mu_{VW,N}&\longrightarrow(\operatorname{id},R)_*J,\\
 \mu_{WV,N}&\longrightarrow(R^{-1},\operatorname{id})_*J .
 \end{split}
 \label{eq:joining-graph-composition}$$ Here the maps on the right are measurable pushforwards; the correct area marginals ensure that their values are independent of null-set representatives.

To prove [\[eq:joining-graph-composition\]](#eq:joining-graph-composition){reference-type="eqref" reference="eq:joining-graph-composition"}, expand the normalized squared Hilbert--Schmidt norm for fixed smooth $f,g$ and use the exact coherent product-test formula [\[eq:joining-coherent-product-test\]](#eq:joining-coherent-product-test){reference-type="eqref" reference="eq:joining-coherent-product-test"}. The diagonal squared norms tend to the corresponding area integrals by the fixed-symbol Weyl--anti-Wick comparison and trace product limit. The cross term tends to $\int f(x)\overline{g(Rx)}\,dm_0(x)$. Consequently $$\lim_N\|V_N\operatorname{AW}_N(f)V_N^*
                   -\operatorname{AW}_N(g)\|_{2,N}^2
             =\|f\circ R^{-1}-g\|_{L^2(m_0)}^2.
 \label{eq:joining-graph-HS-transfer}$$ The coherent coupling of $V_N^*$ is exactly the swap of that of $V_N$, giving the same formula with $R$ and $R^{-1}$ interchanged.

For the first product in [\[eq:joining-graph-composition\]](#eq:joining-graph-composition){reference-type="eqref" reference="eq:joining-graph-composition"}, fix smooth $f,g$, and choose a smooth $g_\varepsilon$ approximating $g\circ R$ in $L^2(m_0)$ to error at most $\varepsilon$. Write its coherent product trace, by cyclicity, as $$\operatorname{tr}_N\!\left(
     V_N^*\operatorname{AW}_N(g)V_N\,
     W_N\operatorname{AW}_N(f)W_N^*\right).$$ By [\[eq:joining-graph-HS-transfer\]](#eq:joining-graph-HS-transfer){reference-type="eqref" reference="eq:joining-graph-HS-transfer"} for $V_N^*$, replacing the first factor by $\operatorname{AW}_N(g_\varepsilon)$ costs at most $(\varepsilon+o(1))\|f\|_\infty$, by Hilbert--Schmidt Cauchy--Schwarz, anti-Wick contractivity and unitarity. The resulting trace tends to $\int f(x)g_\varepsilon(y)\,dJ$. Replacing this proxy by $g\circ R$ costs at most $\|f\|_\infty\varepsilon$, since the second marginal of $J$ is $m_0$. Letting $\varepsilon\to0$ proves the first product formula. For the second product choose a smooth proxy approximating $f\circ R^{-1}$ in the same way, inserting it in place of $V_N\operatorname{AW}_N(f)V_N^*$ in the trace for $W_NV_N$. This yields $\int f(R^{-1}x)g(y)\,dJ$. Uniform density of the smooth product tests proves [\[eq:joining-graph-composition\]](#eq:joining-graph-composition){reference-type="eqref" reference="eq:joining-graph-composition"}. The argument never samples a discontinuous measurable transformation on the finite quantum mesh.

If additionally $\|V_NW_N-W_NV_N\|_{2,N}\to0$, the two product coherent limits must coincide: for any fixed product test the difference of the trace couplings is bounded by twice the normalized Hilbert--Schmidt difference times $\|f\|_\infty\|g\|_\infty$, by telescoping the unitary factors. Applying $R$ to the first coordinate of their equality gives $$(R,R)_*J=J .
 \label{eq:joining-simultaneous-invariance}$$ In particular this holds for simultaneous powers of the literal $U_N$, which commute exactly. If $J=(\operatorname{id},S)_*m_0$ is another deterministic graph, [\[eq:joining-simultaneous-invariance\]](#eq:joining-simultaneous-invariance){reference-type="eqref" reference="eq:joining-simultaneous-invariance"} implies $RS=SR$ modulo $m_0$; equivalently the two graph compositions are those of $RS$ and $SR$. Every additional deterministic graph limit of actual powers therefore constrains all other simultaneous clock joinings by its simultaneous action on both shores. This is an extra restriction beyond separate dynamical invariance whenever additional graph limits are available. No existence of such additional nontrivial graph limits, no statement about limits on different subsequences, and no estimate of the diffuse non-graph component or full Abel trace is inferred.
