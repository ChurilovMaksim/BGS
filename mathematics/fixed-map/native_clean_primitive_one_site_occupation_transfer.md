# A single unread raw position transfers exponentially large equal-occupation interference into unequal occupations inside the surviving primitive pin

At the literal native odd-dimensional $U=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, let $a_0N\le m\le b_0N$. The physical rooted cyclic pairs have weight $f(x)\overline{f(y)}$, $d=y-x$, $r=(6I-S-S^{-1})d$. There are disjoint once-counted classes $\mathcal E,\mathcal D$ of true nonrotations in the surviving primitive summand, with nonzero all-clean, liftable exact force and zero total force (centered integer representatives). At a deterministically specified date $i$ the observed record $\mathcal O=(d,x_{j\ne i})$ is the **same** for the two classes, so both full difference words and all but one physical label of *both* words are observed. On each eligible record there is exactly one $\mathcal E$ completion, with equal occupation histograms; **all** its other completions are in $\mathcal D$ and have unequal histograms. They differ from that template by a single common-site edit. Denote the signed pushforwards by $M_E,M_D$. For constants $c_1,c_2>0$ depending only on the fixed native inputs and time band,
\[
 \|M_E+M_D\|_{\ell^1}\le e^{-c_1N},\qquad
     M_E(\mathrm{all})\ge e^{c_2 m},\qquad
 M_D(\mathrm{all})=-M_E(\mathrm{all})+O(e^{-c_1N}).                 \tag{1}
\]
The two totals are real. In particular every test of the complete recorded data of modulus at most one satisfies the absolute error in (1). The growing signed masses and exponential compensation persist in the canonical nonnegative window in the sense of opposite exponentially large subtotals with exponentially small sum. No phase of a whole word is inspected; the only phase tests in (1) are those of separated individual two-context exchanges. A separate purely geometric version below uses **no phase tests at all**, has only two nonzero dates of $d$, every template has individually nonnegative weight, and the total of each sign is bounded above and below by positive constants per clock, before the canonical $N^{-2}$ normalization. These are actual physical-coordinate paths at the unmodified pin, not a phase-averaged or marked model.

## 1. Geometric moderate badge with a literal native lower bound

Set $\delta=10^{-75}$, $t=8\cdot10^{-78}=800\tau$, $B=7/\delta$ (an integer), $\gamma=t/6$. Put ordinary site representatives in the $B$ bins $\lfloor Ba/N\rfloor$. Designate two physically separated dates $i,j$ and demand that their *two endpoint contexts coincide*: for their centers $a,b$ the respective three-site segments must be $(u,a,v),(u,b,v)$. Require $a,b$ in the same bin, $|a-b|\ge\gamma N$; interchange these centers between the two paths. This swap has individual weight from the four incident edges exactly
\[
 q_a(u,v)q_b(u,v),\qquad q_a(u,v)=P_{ua}P_{av},\quad P_{xy}=|U_{xy}|^2,
\]
because the two paths traverse the same four directed edges including multiplicity. There is no presumed exchange symmetry of $U$. The unseen site's force satisfies $tN\le |r_i|_N=6|a-b|<6\delta N/7$, with no wrap.

The sharper one-step native flatness $\max P\le5/N$, not merely a large unspecified constant, follows from the exact periodization in *fixed_power_plane_comb_flatness*, §3: for one step $b=4$, four images have plane modulus at most $|C_h|\,\|B_h\|_\infty$, $|C_h|=\sqrt N/2$. The real phase has modulus one and the quotient prefactor is $1/N$. Equation (25) of *research_continuation_2026_10_20/exact_amplitude* gives $\|B_h-1\|_\infty<6\cdot10^{-72}$ at the literal time, hence $N\max P\le4(1+6\cdot10^{-72})^2<5$. No cancellation between the four branches is used.

Each $q_a$ is a probability vector on the $N^2$ endpoint pairs by double stochasticity, with maximum at most $25/N^2$. For a bin of size $n_C$,
\[
 \sum_{a,b\in C}\langle q_a,q_b\rangle
   =\Big\|\sum_{a\in C}q_a\Big\|_2^2\ge n_C^2/N^2 .
\]
Removing the near pairs $|a-b|<\gamma N$ from all bins costs at most $25(2\gamma+1/N)$: there are at most $N(2\gamma N+1)$ ordered near pairs and each overlap costs at most $25/N^2$. Since $\sum_C n_C^2\ge N^2/B$ and $50\gamma B=7/15<1/2$, the independent-flat-bridge integrated badge mass satisfies eventually
\[
 \frac{1}{2BN^2}\le L_N:=
 \frac1{N^2}\sum_{\substack{a,b\text{ same bin}\\|a-b|\ge\gamma N}}
                    \langle q_a,q_b\rangle\le\frac{25}{N^2}.        \tag{2}
\]
Here the outside $N^{-2}$ is precisely the cost of the two flat stochastic bridges, not already included in the overlap bound. All constants, including the narrow comparison interval, are dimension independent.

## 2. Positive exponential amplification with the badge retained

Choose $G\ge10$ fixed (as large as specified below). Use $2(k+1)$ dates $3+\ell(G+2)$, $0\le\ell<2(k+1)$, $k+1=\lfloor m/(8(G+2))\rfloor$. They lie in an arc of span $<m/3$, all intervening gaps after removing the incident edges are at least $G$, including the seam. Designate the first two as the compulsory badge with unread site the first date. Match the other $2k$ consecutively. At each remaining pair allow either identity or the matched same-bin exchange of *native_primitive_local_swap_phase_compensation* §§1–3, using its own finer bins of width at most $\delta N/100$. Briefly, for two contexts with centers $c,e$ the exchange has factors
\[
 K_{uv}^{ce}=U_{u,c}\overline {U_{u,e}}\,U_{c,v}\overline{U_{e,v}},
 \qquad K^{ce}_{uv}\overline {K^{ce}_{u'v'}}.
\]
Only distinct same-bin $c,e$ with two nonzero phases lying in the same member of the conjugation-invariant partition into open eighth-circle arcs and their endpoint singletons are allowed. The identity branch has unrestricted centers. The integrated matched exchange with two flat bridges has mass $T_N\in[t_0,1]$ for a fixed $t_0>0$ as established there, and for **each fixed choice of endpoints** its sum over centers is real nonnegative by pairing $(c,e)$ with $(e,c)$. The badge's conditional center sum is itself nonnegative even before pairing. Every arbitrary subset of swaps gives at most one physical pair per $x$ and nonidentity swaps are read from $d$. No multiplicity from alternative decompositions is introduced.

Summing common unselected vertices on bridges gives exactly $P^{g_\ell}$; FM021 and the native entrywise bound yield $P^g=N^{-1}(1+E)$ entrywise with $|E|\le\epsilon=5\rho^{G-2}$, $\rho=1/2$, for $g\ge G$. With endpoints held fixed the product of all conditional center sums is nonnegative, so entrywise multiplication gives true signed template mass between
\[
 (1-\epsilon)^{2k+2}L_N(1+T_N)^k
 \quad\hbox{and}\quad
 (1+\epsilon)^{2k+2}L_N(1+T_N)^k.                                 \tag{3}
\]
There are two flat links per pair, including the badge. Choose $G$ sufficiently large that $(1-\epsilon)^2(1+t_0)>1$ and increase it again in §3 if needed. The polynomial factor (2) is then harmless and the true mass is at least $\exp(c_2'm)$ eventually.

Each exchange preserves the entire occupation histogram. Its centered $d$ is supported at the isolated centers in the short arc, has zero ordinary sum, and $r=L_m d$ has integer representative with all $|r_j|<\delta N$ and zero sum, including the badge. The deck congruence for $h_m=\gcd(4,3^m-1)$ holds since $6-3-3^{-1}=0\bmod h_m$ and $3^m=1\bmod h_m$, so this is a genuinely clean lift as in TRACE2064/484. Primitivity also follows directly: a nonzero short-arc $d$ has no nontrivial cyclic period; if $(S^q-I)L_m d=0$, then $(S^q-I)d$ obeys the invertible second-order recurrence and, unless zero, has support at least $m/2$ (two consecutive zeros propagate). But $|\operatorname{supp}(S^q-I)d|\le4(k+1)<m/2$. Thus the force is nonzero and primitive for all large odd $N$, including composite ones. Delete all templates that are exact rotations. They have individually nonnegative weight and all are clean, so the positive TRACE473 extensive detector bounds their **entire** mass by $O(me^{-c m})$. The number of templates is not multiplied here. Their deletion leaves (3)'s exponential lower bound unchanged.

## 3. Complete compensation with one free letter, and exact occupation separation

For every template remaining after that deletion take its full record $(d,x_{h\ne i})$. In a compatible record its template completion is **unique**: $x_i=y_j$ by the compulsory transposition and the latter is known from the revealed $x_j$ and $d_j$. The positions $\{i,j\}$ and all possible other swaps were fixed in advance. Any other completion therefore has positions $(a+z,b+z)$ at $i$ on the two paths with $z\ne0\bmod N$, all other labels unchanged. Such a completion can never have equal occupation histograms. Otherwise $e_{a+z}-e_{b+z}=e_a-e_b$ as integer vectors on $\mathbb Z/N$, implying $a+z=a$ and $b+z=b$ since $a\ne b$. A rotation preserves the histogram and is consequently impossible. Conversely every unequal-histogram completion of a compatible record is one of these single-site edits. The record's $d$, $r$, centered lift, deck and primitivity are completely unchanged. This also shows that after deleting rotation templates it suffices to discard their incompatible-with-the-new-class records; none of those records contained another eligible template. Reversing the paths permutes accepted records and conjugates their weights, proving reality of both signed totals.

The fixed-exterior incident local Ward sum of *native_one_unread_position_primitive_rotation_compensation* (2) is at most $N^{-1}e^{-c_tN}$ uniformly, since $t/36>4e(79/50)\tau$ by a strict fixed factor (already $800>36\cdot4\cdot3\cdot79/50$). Even with every other raw label exposed, the total $\ell^1$ residual over compatible leaves is at most $mK_N N e^{-c_tN}$ from the general date-permutation template principle there. The present library has $K_N\le2^k$ deterministic permutations of dates, including the badge in every one. Increase **fixed** $G$ further until $b_0\log 2/[8(G+2)]<c_t/3$. It still satisfies (3), and its finite size, however large, leaves $k\asymp m$. Absorbing the polynomial and reducing the exponent gives the required bound $e^{-c_1N}$. The factor $2^k$ is charged only on the nonnegative majorant of complete-leaf residuals; we never overcount signed path sums. On every retained record the leaf equals exactly $M_E+M_D$, which proves (1).

## 4. Purely geometric nonvanishing badge, without any phase selection

Instead use only the compulsory badge at a variable unordered pair of dates $i<j$ in the first third of the cycle, with $j-i$ and $m-j+i$ at least $\lceil C\log N\rceil$; take $i$ as the unread site. Require all other sites common, and the two neighbors at the two sites respectively equal as in §1. The support of $d$ now **uniquely identifies** the two dates and orientation $i<j$; thus adding over all qualifying pairs, numbering $\asymp m^2$, counts disjoint record classes. At each pair true summed template mass is $(1+o(1))L_N$ uniformly by the two relative bridge estimates. Every weight is individually nonnegative, and after deleting all exact rotations the total changes by $O(me^{-cm})$ as before. By (2) and $m\asymp N$ the remaining mass is bounded between two strictly positive constants independent of $N,m$. Primitivity, liftability and occupation separation are identical. There are only $O(m^2)$ permutations to pay in the one-free-site bound, giving the same absolute exponential total-variation compensation on these records. This version does not assert an order-one contribution after applying the original extra $N^{-2}$-weighted canonical clock normalization.

**Scope and direct inputs.** Native local Fourier Ward translation and positive rotation detector (TRACE473), $\|P-J\|$ from FM021, the exact one-step plane amplitude bound (25) and four-image comb, native clean/deck definition TRACE2064/484, the one-unread template lemma and the independently derived matched-exchange weight bound above. Unlike the pre-existing matched/mismatched phase partition, the new compensation passes from precisely one equal-histogram template to solely unequal-histogram physical pairs differing at only one site, conditionally on all other labels, on identical true clean primitive forces. Unlike an arbitrary positive phase-sector projection, the version in §4 needs no access to the complex amplitudes to specify its two classes. This does not evaluate the sum over the other surviving records or the literal $V_N$/Sine2 limit.
