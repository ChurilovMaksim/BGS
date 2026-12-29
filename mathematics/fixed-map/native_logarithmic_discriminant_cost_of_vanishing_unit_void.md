# The sharp physical logarithmic cost of a positive Heisenberg band when the unit void vanishes

At the literal fixed map $U_N=e^{iN10^{-80}A_N}M_N$, $N=41^n$, or for any $N$-label circular spectrum, write $u_i$ for the unfolded cyclic coordinates of circumference $N$, $g_i=u_{i+1}-u_i$, $H=N^{-1}\sum_i(1-g_i)_+=\Pr(C_1=0)$. For a fixed continuous nonnegative compactly supported weight $w$ in $(0,\infty)\setminus\mathbb Z$ with $I_w=\int w>0$ put $V_w=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2$. The full physical discriminant deficit is $D=N\log N-\log|\operatorname{Disc}\det(zI-U)|$, set to $+\infty$ at multiplicities. Only the original common shift enters $H$.

**Theorem.** On every sequence for which $H\to0$ and $\liminf V_w>0$,
$$
                  \liminf\frac{D}{N V_w\log(1/H)}\ \ge\ \frac1{I_w}.                 \tag{1}
$$
In particular $D=O(N)$ and a strictly positive lower limit of this actual single band force $\liminf H>0$, without weak local convergence or any uniform integrability of counts. In the critical regime $H=O(N^{-1/2})$, $\liminf V_w>0$, the bound reads $\liminf D/(N V_w\log N)\ge 1/(2I_w)$. For the canonical literal target $V_N\to8/3=I_w$, this costs at least $(1/2-o(1))N\log N$. No physical upper bound of that scale is assumed. The coefficient in (1) is sharp both at the critical scale and throughout the intermediate regimes below.

**Paying for all clock pairs, not a chosen dense window.** It suffices first to prove the assertion for smooth $w$ with compact support separated from the integer carriers. The exact gap-field split in the sharp unit-void single-cluster theorem writes $C_1-1$ as disjoint holes with negative sign and all positive gap-shortfall intervals. Keep the labels $T=\{i:g_i<\delta\}$, $b=|T|\le NH/(1-\delta)$, for $0<\delta<1/2$. The remaining signed interval field has squared unnormalized $L^2(dx)$ norm at most $CNH/\delta$, by bounded overlap of the $g_i\ge\delta$ shortfall intervals. On the given support the unit-box multiplier has bounded inverse. Thus the norm of the omitted trace vector is at most $C_w\sqrt{H/\delta}$. Choose $\delta=\sqrt H$ eventually. If $H=0$ the spectrum is the exact clock and $V_w=0$, so this does not happen eventually under the hypothesis. It is crucial **not** to replace each retained gap by a unit point with a worst-case error $O(\delta NH/\sqrt N)$.

The *squared* band norm of the retained field is exactly
$$
 E_T=\frac1N\sum_{i,j\in T}K_{g_i,g_j,N}(a_i-a_j),\qquad
 a_i=(u_i+u_{i+1})/2,
$$
where $K_{h,g,N}(y)=N^{-1}\sum_m w(m/N)F_h(m/N)F_g(m/N)e^{2\pi imy/N}$ and $F_h(t)=\sin(\pi t(1-h))/\sin(\pi t)$. The real multipliers and the phase are those obtained by dividing the positive-interval Fourier transform by the physical unit-box transform. Uniformly for $0\le h,g\le\delta$, the kernel has absolute value at most $I_w+O_w(\delta)+o_N(1)$. Two integrations by parts in the Fourier integral and periodization give, uniformly in $h,g$, the bound $C_w/(1+\operatorname{dist}(y,N\mathbb Z)^2)$: the compact symbols $wF_hF_g$ have uniformly bounded $L^1$ norms through derivative order two. Thus $|\sqrt{V_w}-\sqrt{E_T}|\le C_wH^{1/4}$, without a restriction on the size of $H\sqrt N$.

We may assume the spectrum simple. For a distinct pair from $T$, use the shorter spatial arc between its left endpoints $u_i,u_j$, of length $v\le N/2$, and write $s$ for the number of ordered gaps on that arc; resolve a tie consistently for the unordered pair. The two opposite entries in the TRACE-795 exact identity
$$
 D=\sum_{i=1}^N\sum_{s=1}^{N-1} B_{f_N}(x_{i,s}\mid s),\quad
 x_{i,s}=u_{i+s}-u_i,\quad f_N(x)=-\log(2\sin(\pi x/N))
$$
are equal by reflection and nonnegative. Their common value is at least $v/s-1-\log(v/s)$ since $f_N''(x)\ge1/x^2$. For any fixed label, each $s$ is represented by at most two other labels classified this way (one clockwise and one counterclockwise). The midpoint distance differs from $v$ by at most $\delta$. All estimates below count **ordered** pairs; no factor two is lost.

Put $L=\log(1/H)\to\infty$ and $S=\max(2,\lceil1/(HL^2)\rceil)$, so $\log S/L\to1$. Diagonals and all $s<S$ cost $O_w(bS/N)=o(1)$ in $E_T$. For $s\ge S$ with $v\ge s^{3/4}$ the total absolute cost is at most
$$
                C_w(b/N)\sum_{s\ge S}s^{-3/2}=o(1).
$$
For the remaining pairs $v<s^{3/4}$, choose a fixed $R>1$ sufficiently large. If $v\le R$ their Bregman entry is at least $\log S-\log R-1=(1-o(1))L$. If $R<v<s^{3/4}$ it is at least $(\log S)/4-1$, while the absolute kernel is at most $C_w/(1+(R-1)^2)$. Take $R$ so large this last bound is $< I_w/8$. The total of all retained contributions consequently satisfies
$$
                   E_T\le o(1)+(I_w+o(1))\,D/(NL).                                 \tag{2}
$$
This controls every high clock in the fixed band including all cross terms. Since $\liminf V_w>0$, taking roots and reversing the previous triangle estimate gives (1), even when $V_w$ is unbounded. For continuous $w$ use nonnegative smooth majorants with the same separation from integers and integrals arbitrarily close to $I_w$; pointwise domination of the *whole positive band* gives (1) with that limiting integral. The critical specialization follows since $L\ge(\log N)/2-O(1)$.

**Sharp on all intermediate power scales, including slowly vanishing voids.** For any integers $k\to\infty$, $k=o(\sqrt N)$, put $B=\lfloor N/k^2\rfloor$. On a unit clock choose $B$ blocks of $k$ consecutive sites with starts $\lfloor jN/B\rfloor$, $0\le j<B$. Compress each block linearly about its original barycenter to diameter $\ell=1/\log k$, with $k$ distinct equally spaced sites; leave everything else unchanged. Then
$$
 H=B(k-1-\ell)/N\sim 1/k,\qquad V_w\to I_w,\qquad
                         D\sim N\log k .                                               \tag{3}
$$
These are nonnative examples in every odd dimension if desired. All tiny gaps are the internal gaps $\rho=\ell/(k-1)$, which are $<\sqrt H$. In each same-block pair the midpoint separation is $\le\ell$ and its kernel tends uniformly to $I_w$. For smooth $w$ the contribution of the other blocks is $O_w((Bk^2/N)(B/N)^2)=o(1)$: the $r$th nearest block clockwise/counterclockwise is at spatial distance $\gg rN/B$ for $1\le r\le B/2$. The omitted interval field has norm $o(1)$. Smooth minorants and majorants, both separated from the integers, give the same band limit for every allowed continuous weight.

For precision about the complete discriminant, each internal pair with forward index separation $s<k$ has $x_{i,s}=\rho s$. Its Bregman entry is $\log(1/\rho)+\rho-1+O(k^2/N^2)$ uniformly, from the sine and cotangent expansions. Reversal supplies the identical opposite entry. All internal pairs therefore contribute $Bk(k-1)(\log(k/\ell)+O(1))$. All other changed pairs together cost $O(Bk^2)$: use the shorter *ordinal* distance $1\le r\le N/2$ and reflection. At $r\le2k$ there are $O(B\min(r,k))$ non-internal affected pairs per $r$ crossing a block edge, each having $x\asymp k$ and Bregman cost $O(1+k/r)$; distinct blocks cannot meet at such ranks eventually. At $r>2k$ there are $O(Bk)$ affected pairs per $r$, $|x-r|\le k$, and the curvature along the segment between $x$ and $r$ is $O(1/r^2)$, giving $O(k^2/r^2)$ per pair. All untouched pairs cost zero. Since $Bk^2/N\to1$, $\log(k/\ell)/\log k\to1$, this proves (3). Neither exact periodic degeneracy nor randomization is used.

**Sharp at the critical scale with the true short complex traces.** Alternatively use the exact-prefix construction of the sharp unit-void single-cluster theorem, with one $k=\lfloor a\sqrt N\rfloor$ block for fixed $a>0$, choosing its new equally spaced sites of unfolded diameter $\ell=1/\log k$. It preserves exactly the literal determinant and all initial complex traces through $J=\lfloor c\log N\rfloor$ for sufficiently small fixed $c>0$, and can preserve all the native qualitative polynomial nonvanishings over a prescribed countable coefficient field. It is a nonnative comparison, not a physical perturbation argument. The starting simple comparison has gaps $1+O(E/N)$ with $E=o(\sqrt N)$. Before the exact moment repair all pairs with both endpoints untouched now cost $O(E^2)$ in total, by $|x-r|\le O(E/N)r$ for shorter ordinal ranks and the same curvature control. Near affected cross pairs still have $x\asymp k$ since the starting gaps are uniformly $1+o(1)$; for $r>2k$, each moved endpoint changes by at most $(1+o(1))k/2$, and the total cost is $O(k^2+E^2)$ by the preceding sums. Internal pairs have exactly the compressed spacing as before. The restoring circle diffeomorphism has derivative $1+O(J^3k^3/N^3)$. A circle diffeomorphism with derivative within $\eta<1/4$ of one changes every log chord by $O(\eta)$: use the shorter original arc $x\le N/2$, its new length differs by at most $\eta x$, and $\sin(\pi x/N)\ge2x/N$. Thus the entire restoration changes $D$ by $O(N^2J^3k^3/N^3)=o(N)$. The final arbitrarily small regular perturbation preserving the exact coefficients can keep $D$ within one more unit by continuity at this simple spectrum. Consequently, simultaneously,
$$
 \sqrt N H\to a,\qquad V_w\to a^2 I_w,\qquad
                    D/(N\log N)\to a^2/2.                                             \tag{4}
$$
The determinant lower bound from actual FM-011 is $|\operatorname{Disc}U_N|\ge\exp(-\mathcal B_N)$, hence $D\le N\log N+\mathcal B_N$, far too large to use here. TRACE-795 already gives the exact Bregman identity, its per-gap lower bound and a bound on the number of any prescribed rank-large compressed pairs, as well as $V_N\le1152D/N$. The Clark/Krylov all-clock energy identity TRACE-1563/1564 does not yet bound the physical remaining positive energy. The new assertion is the sharp simultaneous *logarithmic strengthening* (1) selected by vanishing true unit void for a whole signed band, and the matching realizations including (4). In particular there is no claimed native $D=o(N\log N)$, $D=O(N)$, positive limiting void, or solution of BGS.
