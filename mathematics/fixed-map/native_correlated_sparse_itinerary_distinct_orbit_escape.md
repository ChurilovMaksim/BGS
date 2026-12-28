# Complete signed distinct-orbit deletion for buffered cyclic low-mismatch physical itineraries

Use the unchanged original physical \(F=C_\tau L\), \(\tau=10^{-80}\), odd N, and true full-period root weights \(\beta_m(x)\). For fixed \(0<A<B\), take proportional clocks \(AN\le m\le BN\). Use one **time-independent** positive analytic partition \(a_{j,N}\), \(j=0,\ldots,q-1\), of the fixed finite size q and uniform weighted Fourier bounds of `native_moderate_absorption_word_plancherel_and_correlated_w6_itinerary_escape.md`, exact source SHA256 `b09bde597667ff11126b0a5c7725c91d5550f8185fce9c76493eed5a4c5baa20`. At every N its first two weights are at least \(\epsilon>0\) on one fixed nonempty open physical ball O. This ball and all fixed radii are independent of N. The binary heat-majority partition with two fixed pure-label balls and a common overlap ball in that source is a concrete choice.

For each true orbit root define the complete positive word weights \(P_w(x)=\prod_{t=0}^{m-1}a_{w_t,N}(F^t x)\). For the graph \(\Gamma_{wv}=1\) if the Hamming distance between w and **some cyclic rotation** of v is at most \(\lfloor\theta m\rfloor\), put
\[
 \Phi_m(x,y)=\sum_{w,v}\Gamma_{wv}P_w(x)P_v(y)\in[0,1].
\]
For every sufficiently small fixed \(\theta>0\), there are constants \(c,C>0\) such that uniformly at proportional clocks
\[
 \sum_{x\sim y}|\beta_m(x)\beta_m(y)|\Phi_m(x,y)\le C e^{-cm},\tag{1}
\]
where \(x\sim y\) is the same true geometric orbit, with all rooted pairs and imprimitive orbits retained. Combining (1) with the full graph Plancherel estimate (5)–(6) of the stated source yields the **separate** signed distinct-geometric orbit bound
\[
 \left|\sum_{x\not\sim y}\beta_m(x)\overline{\beta_m(y)}\Phi_m(x,y)\right|
 \le C e^{-cm}.\tag{2}
\]
More generally, (1) holds for every (even time-ordered, non-cyclic) complex word-pair matrix $\Gamma$ with $|\Gamma_{wv}|\le1$ and maximal absolute column sum at most $e^{\zeta m}$ for a sufficiently small fixed $\zeta>0$, if its left-hand side uses $|\Phi_\Gamma(x,y)|$. If both maximal absolute row and column sums are at most $e^{\zeta m}$, (2) also holds for this entire class of arbitrary complex correlated selections (no hard clipping claimed for a general complex weight). In particular all subexponential-degree graphs work, not only Hamming or date-alignment graphs. The preceding Plancherel escape supplies the full signed bound by Schur; §2 below supplies the independent same-orbit and rare-visit bound. These conclusions also hold for the exact hard-clipped buffered graph in its §3 (not its hard inner subset alone). In the tower \(N=41^n\), excluding separately the true nonzero bare displacement radical as in the actual W6 retained-sector theorem gives
\[
 \left|\sum_{(x,y)\in\mathcal R}\beta_m(x)\overline{\beta_m(y)}\Phi_m(x,y)\right|
 \le C e^{-cm}+C N^2e^{-c_\tau m/\log(2N)},\quad\mathcal R=\{x\not\sim y,\;y-x\notin K_N\}.\tag{3}
\]
The second term is the actual prior radical bound; no full exponential estimate for that subtracted term is inferred. Thus this entire positive correlated resolution has negligible contribution to the required \(-4/3\) interference, not merely a small total after adding back an unknown selected diagonal. As in the preceding source, the binary buffered union still contains exponential unsigned nonradical distinct-orbit mass. No inference for a sharp physical Hamming selector without its buffer, or for the complement or the full original BGS law, is claimed.

## 1. Exponential rarity of deficient visits under the exact positive stability measure

Write \(\nu_m=\sum_{F^m x=x}|\det(I-DF^m(x))|^{-1}\delta_x\), the actual stability-weighted positive periodic measure. It has bounded mass, and by the norm-uniform estimate (T) of `weighted_periodic_equidistribution.md`, for any fixed Hölder exponent there are constants \(C,\chi>0\) with
\[
 |\nu_m(f)-\int f\,dz|\le Ce^{-\chi m}\|f\|_{C^\alpha}.
\]
The exact positive squared full-root W6 measure is bounded by \(C_B\nu_m\) at the stated clocks, by TRACE1227/1249 and the primitive displacement Fourier-profile comparison (the same pointwise positive comparison used in the logarithmic-arc Palm theorem). No positivity of the original signed orbit amplitudes is assumed.

Choose a fixed smooth \(0\le g\le1\) supported inside O and equal one on a smaller open ball. The area invariant Gibbs coding has a cylinder compactly contained in this one-plateau. A fixed-length mixing bridge makes the occurrence of this cylinder in the next fixed block have conditional probability bounded below by some \(p>0\) after every admissible prefix, by the genuine Gibbs cylinder comparability and a common bridge length. Iterated conditioning on disjoint completed blocks (other nonnegative g values may be ignored) yields, for ordinary invariant area,
\[
 \int \exp[-\sum_{t=0}^{b-1}g(F^t z)]\,dz\le C e^{-s b},\quad s>0.
\]
This is the positive fixed-hole moment argument in the exact Palm source ba7cfeb1 §4, with fixed O, independent of the soft partition values. Let \(b=\lfloor a m\rfloor\) for a sufficiently small fixed a>0. The Hölder norm of the smooth test
\[
 T_m(z)=\exp[\eta m-\sum_{t=0}^{b-1}g(F^t z)]
\]
is bounded by \(C\exp(\eta m+C_1 b)\): use the fixed Lipschitz bound of F in each of b iterates and the exponential on the nonpositive half-line being 1-Lipschitz. Choose a so \(C_1a<\chi/4\), and then choose \(0<\eta<\min(sa/4,\chi/4)\). The rare event \(L_m(x):=\#\{0\le t<m:F^t x\in O\}\le\eta m\) implies \(T_m(x)\ge1\), since even the first b dates have total g no larger than \(\eta m\). Its positive weighted mass is therefore at most
\[
 \nu_m(T_m)\le Ce^{\eta m-s b}+Ce^{-\chi m+\eta m+C_1 b}\le Ce^{-c_1m}.
\]
Using only a small initial fraction of the full period is important: applying the exponential Hölder periodic transfer to the whole exponential test without checking its norm could fail. Consequently
\[
 \sum_{L_m(x)\le\eta m}|\beta_m(x)|^2\le Ce^{-c_1m}.
\tag{4}
\]
The full squared mass is bounded, including all proper repeats.

## 2. Selected geometric diagonal: an auxiliary-product bound, not physical stochastic dynamics

Fix actual x,y, with no restriction on y. The exact product weights \(P_w(x)P_v(y)\) form a probability on two auxiliary words. For a fixed cyclic alignment, the m compared letter pairs involve each date of each word once, so they are independent **under this product of scalar weights**, even when the actual roots or orbit dates repeat. This product is simply the deterministic expansion of the mask, not an independence statement for physical dynamics or amplitudes.

At every date at which x lies in the overlap ball, both \(a_{0,N},a_{1,N}\ge\epsilon\) imply \(\max_j a_{j,N}(F^t x)\le1-\epsilon\). Regardless of the aligned y position, the probability of equality is at most that maximum because the other letters' weights sum to one. Thus on the \(L=L_m(x)\) overlap dates the independent mismatch indicators have probability at least \(\epsilon\). For their sum S, at exponential tilt 1,
\[
 \mathbb P(S\le\theta m)\le e^{\theta m}\mathbb E e^{-S}
 \le\exp[\theta m-\epsilon(1-e^{-1}) L].
\]
Only these L dates are counted; any other mismatch increases the total. If \(L>\eta m\), and \(0<\theta<\epsilon(1-e^{-1})\eta/2\), this is at most \(e^{-c_2m}\), uniformly in y and the alignment. The union over m rotations costs only m. Hence \(\Phi_m(x,y)\le m e^{-c_2m}\) for all y whenever x is nondeficient. For deficient x the universal bound is one. This argument also allows arbitrary deterministic permutations of word dates if there are at most \(e^{o(m)}\) prescribed alignments; each must use the dates once. The statement only uses cyclic alignments so the exact physical reroot symmetry is retained.

For the more general graph statement, a simpler bound dispenses with the date matching altogether. On a nondeficient x, each word entry has $P_w(x)\le(1-\epsilon)^{L_m(x)}$. Therefore for each y
$$|\Phi_\Gamma(x,y)|\le\sum_vP_v(y)\sum_w|\Gamma_{wv}| P_w(x)\le e^{\zeta m}(1-\epsilon)^{\eta m}.$$
Choose $\zeta<-\eta\log(1-\epsilon)/2$. For deficient x the universal bound is still one because $|\Gamma_{wv}|\le1$. This bound is valid for arbitrary relative-date relationships and arbitrary complex tests of the complete pair of words, without any restriction to permutations of dates or a fixed alignment. The earlier mismatch argument is useful for the explicit Hamming case and keeps its more precise binomial estimate.

By cyclic invariance of the actual full-period coefficient, every x has precisely d(x) distinct same-geometric partners, \(d(x)\le m\), with equal modulus. Therefore from (4) and the bounded full squared mass
\[
 \sum_{x\sim y}|\beta_m(x)\beta_m(y)|\Phi_m(x,y)
 \le m\sum_{L_m\le\eta m}|\beta_m(x)|^2 +m^2 e^{-c_2m}\sum_x|\beta_m(x)|^2\le C e^{-c_3m}
\]
after decreasing c. The same proof with the column-sum bound proves the asserted general version. This proves (1), even though the full unmarked geometric diagonal is m+o(m). The same-orbit phases actually agree, so its signed subtotal has the same bound.

## 3. Complete selected interaction and exact radical subtraction

Shrink \(\theta\) further if needed to fit the graph degree entropy threshold of the preceding Plancherel theorem. Its bound for the complete signed selected sum is \(C_B N^{2+2\xi}e^{-2c_0m}m\exp[m(H_2(\theta)+\theta\log(q-1))]\). At m≥AN every polynomial factor is absorbed by reducing the exponent. For arbitrary complex matrices having both row and column bounds, the elementary Schur estimate gives $\|\Gamma\|_{2\to2}\le e^{\zeta m}$; choose $\zeta< c_0$ as well to apply the complete Plancherel estimate with no entropy loss. Subtract the now independently controlled same-geometric diagonal to prove (2) in both cases. For the binary heat-majority clipping, the complete kernel changes by at most \(2m E_N\), \(E_N=C e^{-cN(\log N)^2}\), against a full unsigned root-pair mass \(O(e^{C_Bm})\); this error is superexponentially small in N and preserves (1) and (2). For the radical subtraction, the nonzero bare displacement radical bound of `native_w6_arithmetic_radical_and_retained_signed_cross_nonvanishing.md` eq. (5) applies termwise absolutely with any multiplier in [0,1], and among distinct geometric pairs the displacement cannot be zero. Thus (3) follows without treating the radical predicate as invariant under independent rerooting. The clock aggregation with bounded canonical weight and normalization by N² preserves negligible size. Although the unsigned mass lower bound of the preceding source remains exponential, the actual signed distinct-orbit contribution of this selected graph is negligible; the remaining high-entropy interaction still must supply the actual target. No full −4/3 value, asymptotic zero-twist pair law, or Sine2 theorem follows.
