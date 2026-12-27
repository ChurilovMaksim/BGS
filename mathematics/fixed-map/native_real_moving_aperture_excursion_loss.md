# Geometrically weighted first exit and a logarithmic padded gate for every real moving one-copy Weyl aperture

**Registry:** BGS-TRACE-1700.

**Independent analytic research draft, 27 December 2026. Revised after a second-route first-exit improvement.** The input is the genuine literal one-copy hard aperture and coherent comparison in [TRACE-1613 at the reviewed unmerged head](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md), §§1–3, itself using TRACE-1317,1551,1426,522. The result is a chronological operator-norm estimate on the actual pinned quantum propagation. No finite-dimensional design assumption, randomized transfer or timeless commutant estimate on the two-copy high sector is made.

## 1. Operator, rates, and scope

Let $N=41^n\to\infty$ and $\tau=10^{-80}$, and write $Q=\operatorname{Ad} U_N$ for the physical pinned adjoint on $\operatorname{End}\mathbb C^N$ in normalized Hilbert--Schmidt norm. Set
\[
 T=\begin{pmatrix}3&2\\4&3\end{pmatrix},\qquad \lambda=3+2\sqrt2,\qquad
 J(x,y)=(-y,x),\qquad L=JTJ^{-1},\qquad
 G=\{v: |v_1\pm v_2/\sqrt2|\le2048\tau N\}.
\]
For **every real** center $c\in\mathbb R^2/N\mathbb Z^2$, put $P_c$ equal to the exact orthogonal projection onto ordinary integer Weyl labels $d\in(\mathbb Z/N)^2$ admitting a representative in $c+G$. This uses an ordinary discrete membership test, not a fictional fractional Weyl shift. With $c_t=T^tc$, $y_t=Jc_t/N$, define
\[
 \mathcal T_m(c)=P_{c_m}QP_{c_{m-1}}\cdots P_{c_1}QP_c .
\]
Choose a sufficiently small fixed $\epsilon_0>0$ as below. Set $M=2\lceil A\log N\rceil$ and let $\mathcal P_m(y)$ be the largest number of pairwise edge-disjoint, fully contained length-$M$ windows in $[0,m]$ whose midpoint is an informative date $\|y_t\|\ge\epsilon_0$. Let $V_m(y)=\#\{0\le t<m:\|L^t y\|\ge\epsilon_0\}$.

**Theorem.** There exist fixed $A,c,C>0$ (depending on the literal map and threshold, not on $c_t,m,n$) such that at sufficiently large $N$ each single such window loses at least $c/\log N$ in squared operator norm. In particular
\[
 \|\mathcal T_m(c_0)\|
 \le\exp\!\left[-\frac{c\,\mathcal P_m(y_0)}{2\log N}\right]
 \le C\exp\!\left[-\frac{c'V_m(y_0)}{(\log N)^2}\right].                   \tag{I}
\]
If $y_0\ne0$ and $Nq\,y_0=0$ on the torus for an integer $q\ge1$, the uniform stronger-in-the-sparse-case clock bound is
\[
 \boxed{\quad\|\mathcal T_m(c_0)\|
   \le C\exp\!\left[-\frac{c''m}{\log(2Nq)\log N}\right].\quad}              \tag{II}
\]
In particular every nonzero congruence center has a half-norm block of $C(\log N)^2$ dates, rather than the $C(\log N)^3(1+\log\log N)^3$ upper block of TRACE-1613 (8). When $c_0=0$, the scalar line is always preserved; it is not included in the nonzero claim. For arbitrary real centers with $V_m\ge\eta m$, (I) gives exponent $-c'\eta m/(\log N)^2$ without any rationality.

## 2. Weighted first exit: no iterated-log cost in the defect budget

Let $r_4>0$ and $b$ be the cutoff from TRACE-1317/1613: $b$ is smooth real, vanishes on a fixed enlarged small ball, and is one outside the larger ball of radius $r_4$. This radius ensures unique centered lifts at successive small dates. For fixed $l$ and every torus point $v$, every integer $J_0\ge1$ satisfies
\[
 |e(l\cdot v)-1|^2
 \le C_l\!\left[\lambda^{-2J_0}+
       \sum_{|j|\le J_0}\lambda^{-2|j|} b(L^jv)^2\right].                   \tag{1}
\]
Indeed, if an exit outside the $r_4$-ball occurs in this symmetric interval, take the smallest absolute exit time $s$. For $s\ge2$ all centered lifts at dates $|j|\le s-1$ are small and track $L$ on the real cover without jumps. Stable propagation from the negative end and unstable propagation from the positive end give $\|v\|\le C\lambda^{-(s-1)}$. At a first exit $b^2=1$, so $\lambda^{-2s}$ is present on the right, and $s=0,1$ are absorbed by the same uniform constant. If there is no exit, the two endpoints give $\|v\|\le C\lambda^{-J_0}$. Boundary ties can count as exits where the smooth cutoff equals one.

Fix $J_0=\lceil C_J\log\log(3N)\rceil$ with $C_J$ sufficiently large. The actual translated coherent comparisons of TRACE-1613 §2 work for arbitrary real $c_t$: on $d\in c_t+G$ the *ordinary* cutoff tested at $Jd/N-y_t$ equals one exactly, while every Fourier term of the smooth translated cutoff acquires only a unit phase. The actual support separation and Hölder/Fourier bounds there are uniform under these translations, and the transported phase uses $y_{t+j}=L^j y_t$. In the notation of that source let $\mathcal A_N$ be positive coherent quantization, let $u_h$ be the structural displacement, and let $B_{t,j}=Q^{-j}B(y_{t+j})Q^j$ be the transported selfadjoint cutoff. Its §2 comparison, or the uniform mildly growing symbol and square comparison in TRACE-1317, gives
\[
 \|B_{t,j}^2-\mathcal A_N(b(L^j(u_h-y_t))^2)\|\le C N^{-\gamma},
 \quad |j|\le J_0,\qquad \|B(y_t)P_{c_t}\|\le C N^{-\gamma}
                                                                            \tag{2}
\]
after possibly reducing $\gamma>0$. The fixed-parameter constants depend on $C_J$, not on $j,t,c_t$ or any torus denominator. This only uses propagation for $O(\log\log N)$ dates in the symbol comparison; the trajectory window below may be longer.

For a fixed actual unitary holonomy conjugation $R_l=\operatorname{Ad} W_l(0)$ with its source estimate $R_l=\mathcal A_N(e(l\cdot u_h))+O(N^{-\gamma})$, and $\alpha=e(l\cdot y_t)$,
\[
 (R_l-\alpha I)^*(R_l-\alpha I)=2I-\bar\alpha R_l-\alpha R_l^* .
\]
Thus the squared defect differs in quadratic form from $\mathcal A_N(|e(l\cdot(u_h-y_t))-1|^2)$ by $O(N^{-\gamma})$ times squared norm; the quantization is unital in this normalized coherent frame. Positivity transfers (1) to operator order. In (2) the errors are multiplied by $\lambda^{-2|j|}$ **before** summing; their total is $O(N^{-\gamma})$, not multiplied by $J_0$, since the weights are summable.

Consider a window of $M$ genuine steps centered at an informative $t$. For normalized $F_0$ in the starting aperture put $F_{i+1}=P_{c_{i+1}}QF_i$, $e_i=QF_i-F_{i+1}$ and $\delta=\sum_i\|e_i\|_2^2=1-\|F_M\|_2^2$. Write $D_i=\sum_{l\in\mathcal L}\|(R_l-e(l\cdot y_i))F_i\|_2^2$, $\mathcal L=\{(7,0),(0,1),(1,0)\}$, and $\eta=\lambda^{-2J_0}+N^{-\gamma}$. At any interior date (at least $J_0$ dates from either end) (1),(2) imply
\[
 D_i\le C\eta+C\sum_{|s|\le J_0}\lambda^{-2|s|}|s|
                      \sum_{\text{between }i,\,i+s}\|e_j\|_2^2 .
\]
Indeed $\|Q^s F_i-F_{i+s}\|_2^2\le |s|\sum_{\rm between}\|e_j\|_2^2$ even for negative lags, while the actual cutoff on $F_{i+s}$ costs $O(N^{-\gamma})$. Summability of $\sum_s\lambda^{-2|s|}|s|$ gives the first of
\[
 D_t\le C(\eta+\delta),\qquad
 \sum_{J_0\le i\le M-J_0}D_i\le C(M\eta+\delta).                            \tag{3}
\]
For the second, each error is charged at most $|s|$ times at fixed lag and $\sum_s\lambda^{-2|s|}s^2<\infty$. This weighted summation, rather than a merely shorter smoothing time, removes the full $(1+\log\log N)^3$ loss.

## 3. Padded norm gate

Put $Y_j=|F_j|-\operatorname{tr}_N|F_j|I$. The matrix absolute-value inequality in TRACE-1613 yields $\|QY_j-Y_{j+1}\|_2^2\le 2\|e_j\|_2^2$; the unphased anchor defects are bounded by twice their phased counterparts on $F_j$. Apply the phase-uniform joint gap $c/\log N$ of TRACE-1551 to the time Fourier transform of $f(j/M)Y_j$, with $f$ smooth, supported in the middle half and one on the middle third. Parseval and (3) give
\[
 \frac1M\sum_{M/3\le j\le 2M/3}\|Y_j\|_2^2
      \le C(\log N)^2\{\eta+\delta/M+M^{-2}\}.                              \tag{4}
\]
The transport residual contributes $O(\delta)$ to the squared sum; the change of taper contributes $\sum_j O(M^{-2})\|Y_j\|_2^2=O(1/M)$ **before** division by $M$. Also $|\|Y_j\|_2-\|Y_t\|_2|\le\sqrt{2M\delta}$, by summing norm transport differences.

Whenever $\|F_M\|_2>1/2$, the native trace/polar test in TRACE-1613 §3 at informative $t$ gives $\|Y_t\|_2^2+D_t\ge c_*>0$: if $Y_t$ is small, $F_t$ is close to a sufficiently large scalar multiple of its unitary polar extension; the unitary trace test at one of the basis holonomies with $|\operatorname{tr}_N W_l|\ge b_*>0$ then forces its phased defect. These constants depend on the fixed threshold and the native system, not the fractional center or denominator. Choose $C_J$ large enough that $(\log N)^2\eta=o(1)$, then $A$ sufficiently large to bound the $O(A^{-2})$ taper contribution, and then $c_0$ sufficiently small. If $\delta\le\delta_0=c_0/\log N$, (3),(4) and the norm variation make $\|Y_t\|_2^2+D_t<c_*$, a contradiction: the terms $\delta(\log N)^2/M$ and $M\delta$ are $O(c_0/A)$ and $O(Ac_0)$ respectively. If $\|F_M\|_2\le1/2$ loss is already at least $3/4$. Thus every padded informative window has operator norm at most $\sqrt{1-\delta_0}$.

Disjoint padded windows give the first (I) by submultiplicativity; all intermediate products are contractions. For the second, discard at most $O(M)$ informative dates near the trajectory endpoints, then greedily select disjoint length-$M$ windows. Each chosen midpoint eliminates at most $2M+1$ possible midpoints. The endpoint loss costs only a bounded factor. This is a gate on *all* incoming vectors, not only vectors assumed to be unitary matrices.

## 4. Rational superwindows and applications

For any $y\ne0$ of denominator dividing $Nq$, every interval of $2K+1$ dates contains an informative date when $K=\lceil C_1\log(2Nq)\rceil$. Otherwise all centered lifts lie in the $\epsilon_0$-ball: successive lifts obey the linear $L$ without an integer jump (choose the fixed threshold with $(\|L\|+1)\epsilon_0<1/2$ in compatible norm). The middle norm is then $O(\lambda^{-K})<1/(Nq)$ for $C_1$ sufficiently large, contradicting nonzero torsion spacing. Since $L\in\mathrm{SL}_2(\mathbb Z)$ all iterates remain nonzero. Partition into disjoint superwindows of $W=2K+2M+3=O(\log(2Nq))$ edges, discarding the last incomplete one. In the central $2K+1$ dates of each there is an informative date with full $M$-step padding inside that superwindow. Hence $\mathcal P_m\ge\lfloor m/W\rfloor$. Apply the first (I), with a uniform bounded factor to remove the floor, giving (II). Merely substituting the sparse density estimate into the second of (I) would lose an unnecessary factor $\log N$.

For every nonzero $N$-torsion template in the cyclic signed-shadow theorem, (II) replaces that theorem's upper block $T_N$ by $T'_N=\lceil C(\log N)^2\rceil$. Consequently its same signed removal holds with the shorter shadow length $H=\lceil20(M_D+2)T'_N\log(2N)\rceil=O_D((\log N)^3)$: its disjoint trimmed subintervals are still much longer than their $O(\log N)$ overlap allowance, $q\log N/N=O_D(1/T'_N)\to0$ for the number of entrances, and the cutoff/alias and trace budgets are unchanged. This **enlarges the proved signed selector**. It does not assert absolute cancellation on arbitrary subfamilies. For nonuniform tracks, (I) permits charging each chosen interval by its actual count of disjoint padded informative dates. No contraction independent of that count or a comparison to a randomly chosen center is used.

**Prior scalar result/nonduplication.** The December 4 [main-branch unmarked winding theorem](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_logarithmic_blank_winding_suppression_2026-12-04.md) already gives $|\widehat F(a)|\le C_\tau e^{-c_\tau m/\log(2N)}$ for every nonzero physical winding on $N<m<2N$ and $\widehat F(0)=1+O(e^{-c_\tau m})$. Even inside a fixed deck, TRACE-522's identity $F_h(x)=F(Nx)$ shows the deck coefficient at $k$ is a phased sum over $Na=\pm k$ (under the output's character-group identifications), at most $N^2$ terms. For $k\ne0$ none is trivial. Thus the arithmetic sum of unmarked deck Fourier magnitudes below order $Q$ is already $\le C_\tau N^2(Q+1)^3 e^{-c_\tau m/\log(2N)}$, not an independently new scalar theorem. Conversely such signed scalar estimates do not imply norm loss for every incoming vector on a short true moving hard aperture. TRACE-1258 concerns open-plane dispersion, TRACE-1268 uses local two-copy trapped-center projectors on a positive-measure relation, TRACE-1426 estimates coherent two-point mass, TRACE-1317 treats zero-centered traceless survival and TRACE-1613's global nonzero moving-center upper block is $O((\log N)^3(1+\log\log N)^3)$. None of these formulations is the pointwise padded real-center operator bound or the log-squared nonzero track block above. No high-tensor gap, conditional fourth law, unfiltered pinned form factor, or $8/3$ canonical limit is inferred.


## 5. Stronger all-center traceless survival bound and the exact exceptional scalar

There is a useful further improvement over (II). Let $P_{\rm sc}$ be the exact normalized Hilbert--Schmidt projection onto $\mathbb C I$. For **every** $c_0\in\mathbb R^2/N\mathbb Z^2$ and every $m\ge1$,
\[
 \boxed{\quad \mathcal T_m(c_0)=s_m(c_0)P_{\rm sc}+E_m(c_0),\qquad
 s_m(c_0)=\prod_{j=0}^m{\bf1}_{\,0\in c_j+G\bmod N},\quad
 E_m(c_0)=P_{\rm sc}^\perp E_m(c_0)P_{\rm sc}^\perp,\quad
 \|E_m(c_0)\|\le C e^{-c m/(\log N)^2}.\quad}                              \tag{III}
\]
In particular a single date whose aperture excludes the literal scalar suffices to obtain this denominator-independent rate for the **whole** product. Every $P_{c_j}$ commutes exactly with $P_{\rm sc}$ (the latter is the single ordinary zero Weyl coordinate); $Q$ fixes the identity and preserves the traceless subspace. This proves the splitting and the scalar coefficient independently of the estimate.

To prove the estimate, divide time into superwindows of $3M$ edges. On one such window start with a normalized **traceless** input; all its compressed forward snapshots remain traceless. If the central interval of $M$ dates contains an informative date, an entire required length-$M$ padded window fits inside the $3M$ superwindow. Section 3 gives its loss $c/\log N$; if the full superwindow had even smaller loss, the norm before that subwindow would be at least $1/2$, so an absolute lower bound of $c/(4\log N)$ on total squared loss suffices. Equivalently use operator submultiplication directly. If there is no informative date on the central interval, its centered lifts track $L$ without jumps there. Two-ended propagation bounds the centers in its middle half by $C\lambda^{-M/4+O(1)}$. Unlike the informative case, one can use the actual snapshots $F_i$ themselves, since they are traceless and their anchor defects there can be **unphased**: for fixed $l$,
\[
  \|(R_l-I)F_i\|_2^2
  \le 2\|(R_l-e(l\cdot y_i))F_i\|_2^2+C_l\lambda^{-M/2}.
\]
Apply the same time-Fourier joint gap now to a smooth taper of $F_i$ supported in that middle half and identically one on the middle third. Formula (3) and $\|QF_i-F_{i+1}\|^2=\|e_i\|^2$ give
\[
  \frac1M\sum_{\rm middle\ third}\|F_i\|_2^2
     \le C(\log N)^2(\eta+\delta/M+M^{-2}+\lambda^{-M/2}),
\]
where $\delta$ is the total loss of the full $3M$ window; using $3M$ instead of $M$ in the first factor of the sum bound only changes $C$. If the window ended with norm $>1/2$, every snapshot has norm $>1/2$ and the left side is bounded below by a uniform positive constant. The same choice of large $A$ followed by small $c_0$ contradicts $\delta\le c_0/\log N$. If the endpoint is smaller, constant loss is immediate. Thus every $3M$ window contracts on the traceless subspace in squared norm by at least $c'/\log N$; iterating proves (III). In this argument the alternative “no informative date” is used only on the central $M$ dates. The $O(\log\log N)$-comparison lags fit well inside the full window.

We can and do choose $\epsilon_0=1/100$ in standard sup norm (or an equivalent small fixed unit with the stated margins): it permits the no-wrap arguments, works for the trace test on basis frequencies, and is much larger than the fixed scalar-admitting radius $O(2048\tau)$. Thus for nonzero $Nq$-torsion the proof of §4 kills $s_m$ after $C\log(2Nq)$ dates; thereafter (III) gives the full $C e^{-c m/(\log N)^2}$ independently of $q$. If $T^m c_0=c_0\bmod N$ is a **nonzero returned real center**, then $s_m=0$ at once for any $m$, however large its conductor: otherwise repeating the $m$-period orbit would keep $y_j$ in the tiny scalar-admitting neighborhood for all integer dates, contradicting hyperbolic expansivity (arbitrarily long small centered segments force the middle to be zero). There is no exceptional nonzero periodic center.

**Explicit generalization of the signed shadow application.** Fix finite $A>0$. In the primary signed-shadow theorem one may replace the nonzero quantum $N$-grid templates by the entire $L$-invariant library of nonzero rational templates of additive order at most $N^A$, using $H=C_{A,D}(\log N)^3$ for the same inverse-power signed error. Here the reference group does not need to be the quantum grid: its cardinality is at most $\sum_{q\le N^A}q^2=O(N^{3A})$ and its minimal distinct spacing is at least $N^{-2A}$. The start/reference entrance and exact-exception count are still polynomial, while an overlap of $C_A\log N$ dates identifies two templates. Each individual error mask is restricted to the physical winding group using the ambient grid of denominator $\Delta_m q_b$ for *that template's own* order $q_b\le N^A$. The resulting masks on the same $D_m$ may be multiplied there, without taking a gigantic least common multiple of every possible denominator.

At retained dates the common physical center $r_t=NJb_t$ is now real modulo $N$ and still obeys $r_{t+1}=A_{\rm cat} r_t\bmod N$. Local offsets $p=d-r_t$ in $G$ can be fractional. Their successive difference $p'-A_{\rm cat}p$ is nevertheless an **integer**, congruent modulo $N$ to the true innovation $v$; bounded by the same strict chart margin, it is exactly $v$. The telescoping factors $e(p'\cdot s_t)e(-p\cdot s_{t-1})$ make sense for any real offsets on the chosen chart and still multiply to the original $e(v\cdot s_t)$. This uses the same fixed ordinary physical Weyl representatives, not fractional Weyls. The comparison with $\mathcal T_h(r_t)$ is thus valid. Each retained block of length at least $H/3$ contains a site outside the scalar aperture: a nonzero rational reference of order $q_b$ cannot stay near zero for more than $C\log(2q_b)$ consecutive dates, as in §4 applied directly to $b_t$. Therefore (III) supplies the full norm bound in each block. Alternatively work from the outset on the invariant traceless End subspace; the scalar trace contributes only at the trivial Fourier mode, which is not in this selector by comparison to the zero reference over a long shadow. The raw cutoff error and all undoing-of-gauge operations are unchanged. In the signed inclusion–exclusion series choose $M_D$ larger by a constant depending on $A$ to absorb $O((mN^{3A})^q)$ prescribed $q$-tuples; the rest of the original proof is identical. This application makes no estimate on the arbitrary unselected pinned complement or the two-copy high sector.

