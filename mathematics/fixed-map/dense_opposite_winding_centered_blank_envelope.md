# Actual dense opposite-sign winding: quantitative centered blank envelopes

**Claim:** BGS-TRACE-1146.

Two compatible exact signed-removal theorems for the original fixed model. The first removes highly persistent paths in trimmed zero-digit cores. The second gives a sharper necessary geometric constraint at prescribed middle vertices of shorter blanks, by controlling exceptional edges on the full cut transfer. Neither controls the amplitude of all remaining paths. The two masks are distinguished; no inequality between signed sums is inferred from inclusion alone.

## Part A. High persistence in short blank cores

Keep all exact recentered affine/Weyl/midpoint/endpoint conventions of [BGS-TRACE-1145](dense_opposite_winding_microscopic_visit_elimination.md) §§1–4, actual fixed kick \(\tau=10^{-80}\), zero character on \(N=41^n\), and the dense \(a\in G_m\) with \(m\asymp N\) and no blank of length \(L_0=\lceil B\log(2N)\rceil\) (large fixed B). Use its proportional jump cutoff \(J_0=\lfloor\kappa_*N\rfloor\), \(\kappa_*=10^{-3}\), common aperture \(|\ell|_*\le R=2(J_0+4)\), and \(\delta_N\le e^{-\kappa_*N/12}\). The full dense-cut comparison is already proved by the long-blank indicator Wiener norm in that note §4. The present selection is defined in that **cut** affine product; no masked cut error for this second selection is assumed. The winding indices are actual full rooted opposite-sign coefficients, not a distinct-primitive-only projection.

Fix \(0<\varepsilon<1/4\) and \(H=N^{1-\varepsilon}\). With \(\ell_u=(\ell_1+\ell_2/\sqrt2)/2\), \(\ell_s=(\ell_1-\ell_2/\sqrt2)/2\), the adapted norm satisfies \(|\ell_s|+|\ell_u|=\max(|\ell_1|,|\ell_2|/\sqrt2)\) identically. In these \(A\) eigencoordinates write \(r_\ell=\max(|\ell_s|,|\ell_u|)\), \(|\ell|_*=|\ell_s|+|\ell_u|\). At each maximal bare zero-digit run of length at least
\[
 L_*=
 \left(\frac{2}{\log\lambda}+\frac{2}{\log4}\right)\varepsilon\log N+O_\tau(1)
\tag{A}
\]
choose one prescribed central core by the rule below. The cores for a fixed \(a\) are disjoint. A core is called *high-persistent* in a path if at every vertex of the core \(r_\ell\ge H\). For each \(a\) let \(r(a)\) be its number of nonzero bare digits. The signed aggregate of paths having at least
\[
 k_1(a)=\left\lceil 40000\,r(a)\frac{\log\log(2N)}{H}\right\rceil
\tag{B}
\]
high-persistent eligible cores is \(O(\exp[-cN\log\log(2N)/\log(2N)])\). Thus after removing this part, the surviving dense paths with many such blanks are forced below \(H\) somewhere in nearly all of their cores whenever the number of eligible blanks dominates (B). This neither bounds the number of eligible blanks uniformly from below nor estimates the surviving signed amplitude.

### A1. Deck decay along a bare blank

On a run \(n_j=0\) of L clocks, the centered \(a_j\) follows the actual homogeneous real L recurrence. Its stable coordinate is bounded by the initial endpoint times \(\lambda^{-\text{distance from first endpoint}}\), and its unstable coordinate by the final endpoint times \(\lambda^{-\text{distance from last endpoint}}\). Both endpoint sizes are fixed constants. At state \(\ell_j\), the cat applies first; before the kick the coordinate is \(A\ell_j\) and its shifted deck is \(Ac_j\); the affine translation \(b_j\) is added after the integral kick jump. From the exact recentering \(c_j\equiv-d_j\bmod N\), \(d_j=\operatorname{round}(NJa_j)\), and \(AJ=JL\), the smallest centered representative of that kick deck obeys
\[
 D_j=\operatorname{dist}_*(Ac_j,N\mathbb Z^2)
 \le N|J a_{j+1}|_*+C_0
 \le C_0N\lambda^{-t}+C_0
\tag{C}
\]
when the output endpoint lies at least t dates from both ends of this run. Here \(C_0\) is one fixed arithmetic constant enlarged as necessary. No zero-deck hypothesis is used. Reducing the integer deck modulo \(N\mathbb Z^2\) preserves the absolute sine factors, since the argument changes by an integral multiple of \(\pi\).

Set
\[
 t_N=\max\left(1,\left\lceil\log_\lambda\frac{4C_0\tau N}{10^{-8}H}\right\rceil\right),\qquad
 b_N=\left\lceil 2\log_4\max(1,R/H)\right\rceil+3 .
\]
For a maximal run of length \(L\ge2t_N+b_N\), choose the \(b_N\) steps starting \(t_N\) dates after its beginning. Then every considered output endpoint lies at distance at least \(t_N\) from both ends. At sufficiently large N, (C) gives \(\tau D_j\le10^{-8}H\) throughout. The integer threshold \(2t_N+b_N\) equals (A), as \(\tau,\kappa_*,C_0,\varepsilon\) are fixed. There are at most \(r(a)\) such runs (one per possible nonzero predecessor), and chosen cores are disjoint. This threshold is much shorter than the two-ended exact zero-deck threshold \(2\log_\lambda N+O(1)\), e.g. for \(\varepsilon=1/10\).

### A2. A high-persistent core block has exponentially small unweighted norm

For one cutoff lifted kick in this shifted deck, the exact generator entries are the (fixed) Weyl coefficients times \(2N\sin(\pi\Omega(u,l-c)/N)\). Repeating the same weighted Dyson estimate as the long-blank proof §3, but with the short deck representative of size \(D_j\), gives weighted column jump sum
\[
 \sum_u |K_{l+u,l}| e^{|u|_*/10}
 \le(1-5400\tau)^{-(|l|_*+D_j)/9}
 \le \exp[1200\tau(|l|_*+D_j)].
\tag{D}
\]
Indeed the weighted generator column sum is at most \(600(|l|_*+D_j)\), and after \(h\) elementary jumps \(|l|\) grows by at most \(9h\); then sum the binomial series exactly as at zero deck. The row version uses the inverse kick (time \(-\tau\)); the same bound holds. Truncating total jump or putting any aperture projections cannot increase these absolute sums. This estimates exact sine phases without replacing the kick by its principal flow.

In the core compress every vertex to \(H\le r_\ell\) inside the same finite aperture. With input/output \(X=r_\ell\), \(X'=r_{\ell'}\), call an entry near if \(|u|_*\le\max(X,X')/200\) and far otherwise; the exact index recurrence is \(\ell'=A\ell+u+b_j\), \(|b_j|_*<4\). For the far columns use \(l=A\ell\), \(|l|_*\le12X\), in (D) and charge at least \(X/2000\) from the exponential jump gauge. For far rows use \(l'=\ell'-b_j\), \(|l'|_*\le3X'\) at large N, and charge \(X'/2000\). Since \(\tau D_j\le10^{-8}H\) and \(\tau=10^{-80}\), each far row and column has absolute sum at most \(e^{-H/3000}\); hence the far operator has norm at most this by Schur. The step compressed product norm before removing far entries is \(\le1+\delta_N\); its near part has norm \(\le1+\delta_N+e^{-H/3000}\) by subtracting the far operator. This does not assume that an arbitrary entrywise mask is a contraction.

For near entries, \(X'\le6X+\max(X,X')/200+4\); for \(H\) large this implies \(X'\le6.05X\), and so \(|u+b_j|_*\le X/20\). Thus while the stable coordinate dominates at two consecutive vertices, \(r_{\ell'}\le(\lambda^{-1}+1/20)r_\ell<r_\ell/4\). Once the unstable coordinate dominates (place ties there), it keeps dominating and \(r_{\ell'}\ge(\lambda-1/20)r_\ell>4r_\ell\). There is at most one transition from stable to unstable. Since all retained radii lie in \([H,R]\), at most \(2\log_4(R/H)+1\) consecutive near steps are possible. The near-only product on this core of length \(b_N\) is therefore the **zero matrix**. Compare the original high-persistent core block \(S\) by telescoping over one far factor: this gives
\[
 \|S\|\le b_N e^{-H/3000}(1+\delta_N+e^{-H/3000})^{b_N-1}
 \le e^{-H/4000}.
\tag{E}
\]
There are no anisotropic boundary weight ratios in (E).

### A3. Aggregate the genuine cut subword removal

For each chosen core split its unconditioned aperture-product block \(Q\) exactly as \(S+(Q-S)\). The second factor keeps the actual paths with some vertex below \(H\); it does not delete phase cancellations by taking absolute weights. \(\|Q-S\|\le(1+\delta_N)^{b_N}+e^{-H/4000}\). Rest steps have norm at most \(1+\delta_N\), and the endpoint remains a unitary diagonal. Expanding these disjoint-block choices, the part with at least \(k_1(a)\) high-persistent cores has ordinary trace bounded by
\[
 O(N^2)\,2^{r(a)}\,e^{-Hk_1(a)/4000}\,
          (1+\delta_N)^m\,\exp\!\left(r(a)e^{-H/4000}\right).
\]
The rank bound is the finite aperture dimension. At fixed \(r\), there are at most \((80em/r)^r\le(80eL_0)^r\) dense winds. By (B), the high-core norm contributes \(\exp(-10r\log\log(2N))\), overwhelming the digit entropy \(\exp(O(r\log\log N))\) with coefficient at most two and the pattern cost \(2^r\). Absorb the finite rank since \(r\log\log(2N)\gg\log N\), sum \(r\ge m/L_0\), and obtain the asserted rate.

This selection may be removed **together** with either of the macro low–low removals of the earlier dense note: the core output \(\|a_{j+1}\|_\infty\le C N^{-\varepsilon}/\tau=o(1)\) on these windows, so the selected macro dates (output max-norm \(\ge1/8\)) are disjoint from the cores. Their two exact expansions can be refined simultaneously, multiplying the norm costs. The untouched near-unit factors contribute \(e^{o(r)}\), since the number of macro dates is \(\le64r\). The intersection of the two discarded sectors has at least one of the two exponential suppressions and the extra overlap pattern cost at most \(e^{O(r)}\), already absorbed. Thus inclusion-exclusion does not assume an intersection of two small signed sums is automatically small. All statements concern the signed aggregate of indicated cut path sectors and the known full dense-cut approximation; no same result is inferred for an arbitrary uncut masked partition or for positive path counts.

## Part B. A stronger centered envelope from relative force

Uses the original zero-character fixed \(U_N\), \(\tau=10^{-80}\), \(N=41^n\), full rooted opposite-sign Bloch transfer. Keep the integer recentering, endpoint phase, fixed \(J_0=\lfloor\kappa_*N\rfloor\) (\(\kappa_*=10^{-3}\)), common aperture and dense mask of [BGS-TRACE-1145](dense_opposite_winding_microscopic_visit_elimination.md) §§1–4. In all formulas total aperture cutoff error for the full dense masked sum is the separate \(O(e^{-cN})\) Wiener comparison from there, not a bound for uncut arbitrary path selections. The result strengthens the short-blank *high persistence* pruning of Part A above: it forces a low label at the **prescribed center** of a shorter blank instead of somewhere in a trimmed core. It does not evaluate the escaping signed remainder, any primitive-filtered matrix, \(V_N\), or the microscopic law.

### B1. Adapted norm is exactly the same Weyl cutoff norm

For \(A=S^T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), use eigenvectors \((1,\sqrt2),(1,-\sqrt2)\), eigenvalues \(\lambda,\lambda^{-1}\):
\[
 \ell_u=(\ell_1+\ell_2/\sqrt2)/2,\quad
 \ell_s=(\ell_1-\ell_2/\sqrt2)/2,\qquad
 |\ell_u|+|\ell_s|=\max(|\ell_1|,|\ell_2|/\sqrt2)=|\ell|_* .
\]
The identity is \(|x+y|+|x-y|=2\max(|x|,|y|)\) for real coordinates. Thus \(\|A\|_*=\lambda<6\), the rounding \(E_j=NJa_j-d_j\) satisfies \(|E_j|_*\le1/2\), and \(|b_j|_*=|E_{j+1}-AE_j|_*\le(1+\lambda)/2<4\). The jump support \(|u_1|\le9,|u_2|\le1\) gives \(|u|_*\le9\), and \(|\Omega(u,\ell)|\le(9\sqrt2+1)|\ell|_*<14|\ell|_*\). With the native Fourier \(\ell^1\) norm \(<2\), \(2\pi\cdot14\cdot2\exp(9/10)<600\) is the same absolute weighted sine-generator bound. The common aperture remains \(|\ell|_*\le R=2(J_0+4)\), unchanged. Below \(r_j=\max(|\ell_{j,u}|,|\ell_{j,s}|)\le R\), distinct from the number \(r(a)\) of nonzero winding digits.

In a recentered step \(\ell_{j+1}=A\ell_j+u_j+b_j\), the original kick acts at input \(A\ell_j\) in deck \(Ac_j\), before the affine output translation \(b_j\). Write \(D_j=\operatorname{dist}_*(Ac_j,N\mathbb Z^2)\). The relative Dyson absolute jump bound from Part A is valid at every deck:
\[
 \sum_u |K_{l+u,l}| e^{|u|_*/10}
 \le \exp[1200\tau(|l|_*+D_j)]
\tag{D}
\]
and the row bound uses the row output as argument of the inverse kick. This follows by the same rising-product series, replacing the zero-deck \(|l|_*\) by \(|l|_*+D_j\); reducing the deck modulo \(N\mathbb Z^2\) only changes signs of sine factors. Compression and total jump cutoff retain (D).

### B2. Most steps obey the relative-force cutoff, in the signed aggregate sense

Fix \(\eta=10^{-4}\), a slack \(H\) with \(H\ge N^\sigma\) for any fixed \(\sigma>0\) (constants fixed, no relation to the structural conjugacy despite the conventional letter), and call a cut edge bad if
\[
 |u_j|_*>\eta\max(r_j,r_{j+1})+10^6\tau D_j+H.
\tag{F}
\]
On a column, (D) costs at most \(1200\tau(12r_j+D_j)\) because \(|A\ell_j|_*\le12r_j\). On a row it costs at most \(1200\tau(2r_{j+1}+4+D_j)\), from \(\ell_{j+1}-b_j\). Every bad entry charges \(\eta r_j/10+10^5\tau D_j+H/10\) for the column and the corresponding \(r_{j+1}\) charge for the row. At literal \(\tau\), both exact absolute sums are \(\le e^{-H/20}\). The bad matrix \(B_j\) therefore has unweighted Schur norm at most \(x=e^{-H/20}\). The complementary good matrix \(G_j=T_j-B_j\) keeps the other exact cut entries, with norm \(\le1+\delta_N+x\), \(\delta_N\le e^{-\kappa_*N/12}\). The endpoint diagonal is unchanged.

Expansion over bad-edge positions is exact with no double counting. Keep terms with at least
\[
 k_0(a)=\left\lceil400\,r(a)\log\log(2N)/H\right\rceil
\]
bad positions. The ordinary trace bound at any fixed direction is at most aperture rank \(O(N^2)\) times
\[
 (1+\delta_N+x)^m \sum_{k\ge k_0(a)}\binom mk x^k
 \le 2(1+\delta_N+x)^m e^{-Hk_0(a)/40}
\]
for large N: \(\binom mk\le m^k\) and \(mx\le e^{-H/40}\). For dense \(a\), \(r(a)\ge m/\lceil B\log(2N)\rceil\), and there are at most \((80em/r)^r\le\exp(2r\log\log(2N))\) directions with that digit count, for large N. The bad edge penalty is \(\exp(-10r\log\log(2N))\). Absorbing the rank and the sum over at most m counts gives signed aggregate
\[
 O\bigl(\exp[-cN\log\log(2N)/\log(2N)]\bigr).
\tag{S}
\]
This is not an absolute weight bound for the underlying path expansion. The surviving cut terms have fewer than \(k_0(a)\) bad steps. In any family of edge-disjoint prescribed blank windows, at most this many windows can be contaminated by a bad step, not necessarily zero if few qualifying blanks exist.

### B3. Deterministic center envelope on a blank with no bad steps

Let a bare digit blank run for \(L\) clocks, numbered \(j=0,\ldots,L-1\). On those clocks the centered bare lift evolves linearly, so the two endpoint bounds in L eigencoordinates give
\[
 D_j\le C N(\lambda^{-(j+1)}+\lambda^{-(L-(j+1))})+C.
\]
Indeed \(Ac_j\equiv -Ad_j \equiv -NJ a_{j+1}+O(1)\pmod{N\mathbb Z^2}\); on the blank, the stable coordinate of \(a_{j+1}\) is controlled from the initial endpoint, and the unstable coordinate from the final endpoint. The universal constants account for the exact J coordinate change. At good steps the recurrence obeys
\[
 |\ell_{j+1}-A\ell_j|_*
 \le\eta\max(r_j,r_{j+1})+10^6\tau D_j+H+4 .
\]
For an interior vertex \(1\le j<L\) with stable coordinate dominating, use the preceding step and \(\max(r_{j-1},r_j)\le r_{j-1}+r_j\) to absorb \(\eta r_j\); the neighbor coefficient is \((\lambda^{-1}+\eta)/(1-\eta)\le\lambda^{-1}+2\eta\). With unstable coordinate dominating, solve the next step backwards in that component and absorb \(\lambda^{-1}\eta r_j\); the coefficient is \(\lambda^{-1}(1+\eta)/(1-\lambda^{-1}\eta)\le\lambda^{-1}+2\eta\). In either case
\[
 r_j\le\rho\max(r_{j-1},r_{j+1})
       +C\tau N(\lambda^{-j}+\lambda^{-(L-j)})+C H,\qquad
 \rho=\lambda^{-1}+2\eta .
\tag{R}
\]
The shifted exponent for \(D_j\) rather than \(D_{j-1}\) costs only a fixed \(\lambda\). This estimate does not need an assumption about the stability type remaining unchanged.

Set \(\theta=\lambda^{-1}+4\eta\in(\rho,1)\). The finite maximum principle with both endpoint radii at most R gives
\[
 r_j\le C_1(R+\tau N)(\theta^j+\theta^{L-j})+C_2 H,
 \qquad 0\le j\le L.
\tag{CE}
\]
More explicitly, pick constants \(C_1,C_2\) to dominate the forcing in (R) using \(1-\rho/\theta>0\) for the exponential part and \(1-\rho>0\) for the constant part. This right side \(v_j\) majorizes both endpoints and is a supersolution of (R) since \(\theta^j\ge\lambda^{-j}\) and either adjacent exponential sum is at most \(\theta^{-1}\) times the current one. At a positive interior maximum of \(r-v\), (R) then gives that maximum at most \(\rho\) times itself, a contradiction.

For fixed \(0<\varepsilon<1/4\), take \(H=N^{1-\varepsilon}/(4C_2)\). A fully good blank of length
\[
                    L\ \ge\ (2\varepsilon/|\log\theta|)\log N+O(1)
\]
has \(r_j<N^{1-\varepsilon}\) at its prescribed middle vertex and, increasing the fixed additive allowance, also the middle adjacent vertex. The geometric term in (CE) can be bounded by \(N^{1-\varepsilon}/4\); the slack term is exactly \(N^{1-\varepsilon}/4\). The number of allowed contaminated disjoint blank windows is \(O(r(a)\log\log(2N)/N^{1-\varepsilon})\) by (S), of the same order as in the older high-persistence subcut. The leading length is nearly \(2\varepsilon/\log\lambda\), compared to \(2\varepsilon/\log\lambda+2\varepsilon/\log4\) there. This is a necessary path-geometry constraint after a signed removal, not a continuum limit or a positive measure statement about native traces.

### B4. Can be combined with macro low–low pruning without a signed intersection assumption

At macro dates jointly split by the micro projection \(P\) of the previous subcut and by the bad-edge mask \(B_j\). The bad+low term is \(P B_jP\) of norm at most \(x\), and the bad+nonlow term is \(B_j-PB_jP\), of norm at most \(2x\). The good+low term has norm at most \(\|PT_jP\|+x\), and the good+nonlow term at most \(1+\delta_N+\|PT_jP\|+2x\). All four are exact entry restrictions. Hence to bound the intersection one may sum over all micro choices while retaining the bad-count threshold; each selected bad factor costs at most \(3x\) and the near-unit macro cost \(\exp(O(q(N^{-\gamma}+x)))=\exp(o(r(a)))\) because \(q\le64r(a)\). The same proof of (S) applies. Thus both discarded totals and their intersection are small; no implication about intersections is drawn merely from two signed sums being small.
