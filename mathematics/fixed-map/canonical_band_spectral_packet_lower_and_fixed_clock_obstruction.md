# Full canonical spectral packet lower criterion and low-Pell information obstruction

**Registry:** BGS-TRACE-1440.

# Full canonical energy detects isolated microscopic spectral packets

We use the unchanged canonical weight $$w(t)=16(1-4|t-3/2|)_+^2,\qquad
 V_N=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}U_N^m|^2.$$ The following deterministic theorem applies to every unitary spectrum, in particular the original literal pinned map, without any change of coupling or any average. It controls the complete unmarked energy, rather than a selected signed sector. It does not assert that the actual map has the packet geometry in the hypotheses.

Write $x_j=N\theta_j\pmod N$, with eigenvalues $e^{2\pi i\theta_j}$, and let $d_N$ denote the geodesic distance on $\mathbb R/N\mathbb Z$. Define $$G_N(u)=N^{-1}\sum_{m\ge1} w(m/N)e^{2\pi imu/N},
 \qquad W_N=G_N(0),\qquad
 C_N=N^{-1}\sum_{q=0}^{N-1}n_q^2 ,$$ where $n_q$ counts eigenphases in the half-open unit cell $[q,q+1)$. All multiplicities are retained. The weight gives $W_N=8/3+O(N^{-1})$.

::: theorem
There is an absolute constant $C$ such that the following holds for $N$ sufficiently large. Take centers $y_i$ with $d_N(y_i,y_h)\ge L$ for $i\ne h$, $L\ge4$. Let $k_i$ count all points in $d_N(x_j,y_i)\le\delta$, where $0<\delta<1/10$. Assume that no eigenphase outside this packet has distance $<L/2$ from its center. Put $S_N=N^{-1}\sum_i k_i^2$. Then $$\boxed{\quad
 V_N\ \ge\
 \frac{\bigl[W_N(1-C\delta^2)\sqrt{S_N}
                -C L^{-3/2}\sqrt{C_N}\bigr]_+^2}
      {W_N+C L^{-2}} .
 \quad}                                                   \tag{1}$$ Without the exterior-void assumption an exact weaker certificate holds: $$V_N\ge \frac{1}{N(W_N+C L^{-2})}
       \sum_i\left[W_N(1-C\delta^2)k_i
       - C\sum_{j:d_N(x_j,y_i)>\delta}
                 (1+d_N(x_j,y_i)^2)^{-1}\right]_+^2 .        \tag{2}$$ If every spectral point lies in one of the disjoint packets, then, without any other hypothesis on their masses, $$V_N=\left[W_N+O(\delta^2+L^{-2})\right]S_N.                 \tag{3}$$ Thus, along any subsequence with $L_N\to\infty$ and $\delta_N\to0$, if $S_N$ is at least a fixed positive fraction of divergent $C_N$, then $V_N\to\infty$. If instead $\liminf S_N>1$ and $C_N=o(L_N^3)$, the full canonical energy has strict lower limit greater than $8/3$. Full coverage by such separated narrow packets forces divergence, since the center count is at most $N/L_N$ and consequently $S_N\ge L_N$ (for at least two centers; a single center gives $S_N=N$).
:::

::: proof
*Proof.* An elementary discrete Fourier estimate is $$|G_N(u)|\le C(1+d_N(u,0)^2)^{-1},\qquad
 \Re G_N(u)\ge W_N(1-Cd_N(u,0)^2).
                                                               \tag{4}$$ For the first estimate extend $w$ by zero, set $a_m=w(m/N)$ for all integers, and use summation by parts twice. The piecewise quadratic compactly supported weight has derivative of bounded variation, hence $$\sum_m|a_{m+2}-2a_{m+1}+a_m|
 \le 2N^{-1}\|D^2w\|_{\rm TV}.$$ Indeed the second difference is convolution of $D^2w$ with a triangular hat of height $1/N$ and support length $2/N$; the sum of translated absolute hats is at most $2/N$. Multiplying the Fourier sum by $(1-e^{2\pi iu/N})^2$ gives the bound $CN^{-2}/|1-e^{2\pi iu/N}|^2\le C/d_N(u,0)^2$, while the direct sum gives $|G_N|\le W_N$. The second estimate follows from $1-\cos v\le v^2/2$, $|m/N|\le 7/4$ on the support, and periodicity. This also proves $W_N=8/3+O(N^{-1})$ by the usual Lipschitz Riemann estimate.

Work in the finite Euclidean complex space indexed by the positive clocks in the support. Put $$a(m)=N^{-1}\sqrt{w(m/N)}\operatorname{Tr}U_N^m,\qquad
 b_i(m)=N^{-1/2}\sqrt{w(m/N)}e^{2\pi imy_i/N}.$$ Then $\|a\|^2=V_N$. The Gram matrix of the $b_i$'s has diagonal $W_N$ and entries $G_N(y_h-y_i)$, up to conjugation according to the inner-product convention. Every row's absolute off-diagonal sum is $O(L^{-2})$, by (4): around any center, annuli of length $L$ in either circular direction contain at most a fixed number of other centers. Schur's bound now gives $$\sum_i|\langle a,b_i\rangle|^2
 \le (W_N+CL^{-2})V_N .$$ Exactly $$\sqrt N\langle a,b_i\rangle=\sum_jG_N(x_j-y_i)$$ using the inner product linear in the first argument. Its real part is at least $W_N(1-C\delta^2)k_i-C T_i$, where $T_i$ is the background sum in (2). Taking positive parts and summing proves (2). This is a collective lower bound on the original signed interference: no term of the original pair expansion has been declared nonnegative individually.

Under the exterior-void assumption, unit cells containing background points have $d_N(y_i,[q,q+1))\ge L/2-1$. Their contribution to $T_i$ is bounded by $\sum_q A_{iq}n_q$ with $$A_{iq}=\frac{\mathbf1_{\{d_N(y_i,[q,q+1))\ge L/2-1\}}}
                  {1+d_N(y_i,[q,q+1))^2}.$$ The row sums of $A$ are $O(L^{-1})$ by summing the inverse-square tail of unit cells, and column sums are $O(L^{-2})$ by $L$-separation of centers and minimum distance at least $L/2-1\ge L/4$. The Schur inequality $\|A\|_{\ell^2\to\ell^2}\le[(\sup_i\sum_q A_{iq})(\sup_q\sum_i A_{iq})]^{1/2}$ gives $$\bigl(\sum_i T_i^2\bigr)^{1/2}\le C L^{-3/2}\sqrt{NC_N}.$$ For nonnegative vectors $u,v$, $\|(u-v)_+\|_2\ge[\|u\|_2-\|v\|_2]_+$, since pointwise $u\le(u-v)_++v$. Inserting this into (2) proves (1).

For full coverage use the exact pair expansion $$V_N=N^{-1}\sum_{j,h}G_N(x_j-x_h).$$ Pairs within a packet have distance at most $2\delta$. Their sum differs from $W_N\sum_i k_i^2$ in real part by $O(\delta^2\sum_i k_i^2)$, by symmetry of the ordered pairs and (4). For pairs from distinct packets, distance is at least $d_N(y_i,y_h)-2\delta$, so their total absolute contribution is at most $C\sum_{i\ne h} k_i k_h/(1+d_N(y_i,y_h)^2)$, bounded by $CL^{-2}\sum_i k_i^2$ again by Schur. Dividing by $N$ gives (3). The asymptotic consequences follow directly. ◻
:::

#### Precise scientific scope.

This is an explicit spectral witness for complete physical nonuniversality if isolated narrow packets dominate microscopic crowding. It requires an actual lower-bound geometry observable, not just a resolvent or selected finite signed channel. The existing literal map estimates do not yet establish isolated packets along an infinite subsequence, and the theorem does not infer any actual asymptotic sign. In particular large $C_N$ alone is insufficient. This result sharpens the distinction between isolated crowded packets and broad overlapping coherent mass: the latter is the remaining possible mechanism for cancellation when the canonical band stays bounded and crowding diverges. The prior anchored-variance criterion BGS-TRACE-796 is an upper estimate, and the near-Planck phase stability theorem makes no such lower claim. No novelty priority assertion is made.

## Bounded-width packets: analytic observation without an internal spacing hypothesis

The narrowness hypothesis can be removed at the cost of an explicitly positive width-dependent constant. This is relevant to the remaining coherent cancellation: large microscopic crowding in genuinely bounded-width isolated packets cannot be concealed by any arrangement of the internal phases.

::: lemma
For $D\ge0$, there is $c_D\ge e^{-C(1+D)}>0$ such that, whenever $N\ge e^{C(1+D)}$, every probability measure $\mu$ supported on $[-D,D]$ satisfies $$\frac1N\sum_{m\ge1}w(m/N)
        \left|\int e^{2\pi i(m/N)x}\,d\mu(x)\right|^2
       \ge c_D.                                           \tag{5}$$ The bound is uniform in the number, locations and weights of the atoms.
:::

::: proof
*Proof.* Put $F(t)=\int e^{2\pi itx}\,d\mu(x)$, so $F(0)=1$ and $\sup_{\mathbb R}|F^{(j)}|\le(2\pi D)^j$. On $I=[a,b]=[11/8,13/8]$, the actual weight is at least four. Let $n=\max(2,\lceil4e\,2\pi Db\rceil)$, and use $n$ equally spaced nodes $t_j=a+j(b-a)/(n-1)$ for $0\le j<n$. Lagrange interpolation at zero has error of magnitude at most $(2\pi Db)^n/n!\le4^{-n}$, including for complex $F$: the divided-difference integral remainder has norm bounded by $\sup|F^{(n)}|/n!$ on $[0,b]$, times the product of the $n$ distances from zero. The sum of the absolute Lagrange cardinal coefficients there has bound $$\sum_j|\ell_j(0)|
 \le \left(\frac{b(n-1)}{b-a}\right)^{n-1}
       \frac{2^{n-1}}{(n-1)!}
 \le K^{n-1},\quad K=\frac{2e b}{b-a}.$$ Hence at least one node has $|F(t_j)|\ge A_D=\tfrac12 K^{-(n-1)}$. The derivative bound guarantees $|F|\ge A_D/2$ on a one-sided interval of length $\ell_D=\min(1/8,A_D/[4\pi(D+1)])$ within $I$ adjoining that node (choose the side toward the longer remaining segment). If $N\ell_D\ge2$, at least $N\ell_D/2$ grid points lie on that interval. Multiplying their squared values by $w\ge4$ proves (5) with $c_D=A_D^2\ell_D/2$. Both $c_D^{-1}$ and $2/\ell_D$ have at most exponential growth in $1+D$, giving the claimed forms. ◻
:::

::: theorem
Keep the center hypotheses above, now with packet radius $D\le L/4$, $N\ge e^{C(1+D)}$. All $k_i\ge1$ points within each packet are included and all outside points remain at distance at least $L/2$ from its center. There is no restriction on the internal point configuration. Then $$\boxed{\quad V_N\ \ge\
 \frac{[\sqrt{c_D S_N}
          - C c_D^{-1/2} L^{-3/2}\sqrt{C_N}]_+^2}
      {1+C c_D^{-1}L^{-2}} .\quad}                           \tag{6}$$ If every spectral point belongs to one of these packets, then $$(c_D-CL^{-2})S_N\le V_N\le(W_N+CL^{-2})S_N.                \tag{7}$$ In particular, for any fixed $D<\infty$ and $L_N\to\infty$, if such isolated packets carry a fixed positive fraction of divergent microscopic crowding $C_N$, the true unmarked canonical energy diverges. Thus crowding divergence with bounded canonical energy cannot be explained by isolated bounded-width clusters, regardless of their internal coherent phase cancellation. The width-dependent statements also apply to growing $D$ with the displayed conditions, for example whenever $D=o(\log N)$ and the required relative tail bounds and divergence are met. No existence of such packet collections for the physical map is asserted.
:::

::: proof
*Proof.* For each nonempty packet $P_i$, define its averaged band vector $$\widetilde b_i(m)=\frac{\sqrt{w(m/N)}}{\sqrt N\,k_i}
                   \sum_{j\in P_i}e^{2\pi imx_j/N},
 \qquad e_i=\widetilde b_i/\|\widetilde b_i\|.$$ Its norm squared is at least $c_D$ by (5), applied to the packet offsets in the lift around $y_i$; the common center phase is unimodular. The upper bound is $W_N$. For distinct centers every cross-packet distance is at least $d_N(y_i,y_h)-2D\ge d_N(y_i,y_h)/2$. Thus (4) gives $$|\langle e_i,e_h\rangle|
 \le Cc_D^{-1}(1+d_N(y_i,y_h)^2)^{-1}.$$ The normalized $e_i$'s have a Gram norm at most $1+C c_D^{-1}L^{-2}$. For $a$ in the preceding proof, the contribution of its own packet to $\sqrt N\langle a,e_i\rangle$ is $k_i\|\widetilde b_i\|\ge k_i\sqrt{c_D}$, real and positive. Each exterior spectral point $j\notin P_i$ has center distance at least $L/2$ and thus distance to every packet point at least half that center distance. The accumulated exterior part has modulus at most $C c_D^{-1/2} T_i$, where $T_i$ is the same positive inverse-square exterior envelope. Its aggregate Euclidean norm is at most $C c_D^{-1/2}L^{-3/2}\sqrt{NC_N}$ by the preceding rectangular Schur estimate. The Gram Bessel bound, positive-part inequality, and division by $N$ give (6). When packets cover the spectrum, directly decompose the full pair expansion. Each within-packet energy is between $c_D k_i^2$ and $W_N k_i^2$; the exterior cross-packet sum is $O(L^{-2}\sum_i k_i^2)$ by (4) and Schur, proving (7). ◻
:::

## A nonnative full-band obstruction to inference from strong first Pell returns and fixed-clock traces

This appendix is an exact counterexample to a spectral inference only; it is deliberately not a quantization of the fixed Hamiltonian kick. It differs from a comparator preserving the complete folded spectrum: here the low folded returns are very large but the *entire* canonical band has exceptionally small energy. It even permits prescribing all fixed-clock scalar traces by sparse modifications. The registered physical input used for comparison is only the verified TRACE-832 first return $\Re(\bar\omega\,\operatorname{tr}_N U_N^T)>.96415$ at $N=41^{33}$, $T=5N/41$. We do not infer a physical value for any further return.

Put $R=N/41$ for $N=41^n$, and $a=\pi/24$. Form a 41-phase list on the unit circle: for every $s=0,\ldots,4$, include eight radian phases $(2\pi s+u)/5$, where $u=a,-a$ each occur three times and $u=3a,-3a$ each once. Include one extra phase zero. Take all $R$-th roots of these 41 eigenvalues, counting multiplicities. This comprises exactly $N$ points; denote the resulting unitary spectrum by $U_N^{\mathrm{cmp}}$. The exact geometric sum of the $R$-th roots makes every trace vanish unless $m=lR$, and then $$\operatorname{tr}_N (U_N^{\mathrm{cmp}})^{lR}
   =\begin{cases}
          1/41,&5\nmid l,\\
          (1+40h_k)/41,&l=5k,
     \end{cases}
 \qquad h_k=(3\cos(ka)+\cos(3ka))/4 .                       \tag{8}$$ The first three folded returns $m=kT$, $k=1,2,3$, therefore are respectively in the intervals $$.9751<q_T<.9753,\qquad
 .9035<q_{2T}<.9038,\qquad
 .7936<q_{3T}<.7939 .                                      \tag{9}$$ For completeness these bounds follow by inserting $\cos(2a)=(\sqrt6+\sqrt2)/4$, $\cos a=\sqrt{(1+\cos(2a))/2}$, $\cos(3a)=\sqrt{(1+1/\sqrt2)/2}$, $\sin(3a)=\sqrt{(1-1/\sqrt2)/2}$, and $\cos(6a)=1/\sqrt2,\ \cos(9a)=\sin(3a)$. Bounds $.99144<\cos a<.99145$, $.92387<\cos(3a)<.92389$, $.38268<\sin(3a)<.38269$, $.96592<\cos(2a)<.96594$, and $.70710<1/\sqrt2<.70712$ are verified by squaring positive rational intervals (for the nested square roots, first bracket $\sqrt2$ and $\sqrt6$ within $10^{-8}$). Substitution into (8) proves (9).

Despite (9), the canonical band of this comparator has $$V_N^{\rm cmp}<.066
 \qquad\text{for every }N=41^n.                             \tag{10}$$ Indeed the only contributing clocks are $m=lR$ for integers $52\le l\le71$. The exceptional multiples of five therein correspond to $k=11,12,13,14$; the exact identities are $$h_{11}=\sin^3a,\quad h_{12}=0,\quad h_{13}=-\sin^3a,
 \quad h_{14}=(5\sqrt2-3\sqrt6)/16.$$ The cubic identity is just $\sin(3a)=3\sin a-4\sin^3a$. Here $0<h_{11}<.0025$ since $0<\sin a<a<.132$; and $-.025<h_{14}<0$ from the displayed square roots. Hence only $l=55$ has absolute trace exceeding $1/41$, and that value is $<1.1/41$. Directly from the weight, $$\sum_{l=52}^{71}w(l/41)=
   \frac{32}{1681}\sum_{j=0}^{9}(3+4j)^2
   =\frac{183360}{1681},\qquad w(55/41)=\frac{3600}{1681}.$$ Consequently $$V_N^{\rm cmp}
  \le \frac{183360+.21\cdot3600}{41^4}
  =\frac{184116}{2825761}<.066,$$ with no omitted high clock (in particular $l=70$ is included). The exact value is independent of $n$; the diagnostic decimal is $0.064172382\ldots$. This proves that even a stronger first Pell return than the registered physical lower bound, combined with substantial second and third folded returns, does not imply full canonical high-band excess. It does not disprove BGS for the actual physical map.

The construction can moreover reproduce any bounded list of prescribed fixed-clock *unnormalized* traces exactly by changing only a bounded number of spectral labels, without affecting (10) asymptotically or the limits in (9). Here is an explicit proof, avoiding assumptions on the inverse moment problem. Fix $K$ and $B<\infty$, and target arbitrary $z_1,\ldots,z_K\in\mathbb C$ with $\|(z_m)_{m=1}^K\|_2\le B$. For large $N$ the unmodified first $K$ traces vanish, since $R>K$. Take $M=2K+1$, roots $\omega_s=e^{2\pi is/M}$, and $M$ disjoint sets of $r$ distinct spectral labels from the $R$-th roots of the extra phase zero, one set within $o(1)$ of each $\omega_s$. Such choices exist for every fixed $r,K$ as $R\to\infty$. Rotate all labels within set $s$ by radian increment $\delta_s$, with $\delta$ in the real hyperplane $H=\{\sum_s\delta_s=0\}$. Write $c_{s,m}$ for the sum of the original $m$-th powers in set $s$. The first-$K$ trace increments divided by $r$ are the map $$F_N(\delta)_m=\sum_s(c_{s,m}/r)(e^{im\delta_s}-1),
 \qquad 1\le m\le K.$$ Its derivative tends uniformly on every fixed compact parameter ball to that of the same formula with $c_{s,m}/r$ replaced by $\omega_s^m$. At zero the limit derivative is the real-linear map $$L:H\to\mathbb C^K,\qquad
 L(\delta)_m=im\sum_s\omega_s^m\delta_s.$$ It is an isomorphism: zero positive Fourier coefficients $1,\ldots,K$ of real $\delta$ imply the corresponding negative coefficients vanish, and the constant coefficient vanishes on $H$, leaving the full discrete Fourier transform zero. Both real dimensions are $2K$.

Choose a fixed small ball of radius $\eta>0$ in $H$ on which $\|L^{-1}(DF_N-L)\|\le1/2$ for all sufficiently large $N$; $\eta$ depends only on $K$, from continuity of the limit derivative. The map $\delta\mapsto\delta+L^{-1}(z/r-F_N(\delta))$ is a contraction mapping this ball into itself if $\|L^{-1}z/r\|\le\eta/2$, since $F_N(0)=0$. Choose $r\ge2\|L^{-1}\|B/\eta$. A solution exists by the contraction theorem and makes every target trace exact. This modifies at most $Mr=O_{K,B}(1)$ labels; it even preserves the determinant because $\sum_s r\delta_s=0$.

Changing $J$ labels modifies each normalized trace by at most $2J/N$, at every integer clock. Thus the change in the canonical weighted Euclidean trace vector has norm at most $C J/\sqrt N$. For bounded $J$ the original bounded $V_N^{\rm cmp}$ has unchanged limit, and each folded moment in (9) changes by $O(J/N)$. The same argument works with $J=o(\sqrt N)$. Since the actual original-map trace at every fixed time has a uniform bound (TRACE-113), a diagonal choice $K_N\to\infty$ sufficiently slowly with $M r=o(\sqrt N)$ makes the modified comparator match the exact actual first $K_N$ traces, while retaining its very small canonical energy and strong folded returns. This does not claim exact simultaneous equality of the full folded spectrum with the native one. Finally, if simple spectra or generic projective phases are desired instead of exact finite trace matching, arbitrarily small individual phase perturbations (at most $N^{-3}$ radians), with a common rotation if prescribed determinant is needed, change every fixed-clock unnormalized trace by $o(1)$, all folded normalized traces by $O(N^{-2})$ for the stated orders, and the canonical energy by $o(1)$. The exceptional polynomial relations on a prescribed determinant torus are a countable union of zero sets of nonzero Laurent trigonometric polynomials and can also be avoided in this perturbation. Hence simplicity and fixed-clock asymptotics, even jointly with (9), do not remove the demonstrated inference obstruction.

If the determinant is required to coincide with that of the literal map and the first return is to be compared after the physical bare scalar $\omega$, first rotate the whole comparison list by a common radian angle $\gamma$ making its determinant equal. The $N$ choices for $\gamma$ differ by integer multiples of $2\pi/N$, and the corresponding $T$-th return phases differ by multiples of $2\pi T/N=2\pi\cdot5/41$. Their 41 distinct values allow a choice within $\pi/41$ of $\omega$. Equation (9) then gives $\Re(\bar\omega q_T)>.9751\cos(\pi/41)>.972>.96415$, while the canonical energy remains identical. All fixed-clock initial traces still vanish and the group-rotation construction above preserves this determinant.

For comparison, choose $L=41^j\mid R$ with both $L\to\infty$ and $R/L\to\infty$. In the unmodified low-energy list, the eight folded offsets $u$ occur at every center $2\pi c/T$, $0\le c<T$; an additional zero offset occurs at $c=5k$. Replace each $c$ by $5L\lfloor c/(5L)\rfloor$, retaining the exact $u$ in the phase $(2\pi c+u)/T$. This produces another nonnative list with exactly the same complete folded multiset under the $T$-th power, since only integer multiples of $2\pi/T$ were added or subtracted. Both lists have exactly zero unnormalized traces throughout $1\le m<R/L$, by the repeated uniform coarse centers (the original has zero up to $R$). The new packets have $41L$ labels each, fixed unfolded radius at most $41/80$, and mutual separation $41L$. Their $S_N$ is $41L$, and (7) forces $V_N\to\infty$. Thus even exact equality of the whole folded spectrum and a growing range of exact low-clock traces need not determine the full canonical high band for general spectra. This is a comparison-pair refinement only: the earlier actual-folded lift barrier preserves the physical folded spectrum and short trace bounds, whereas the explicit pair here is wholly nonnative.
