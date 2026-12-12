# Local signed transfer for an adversarial binary-incidence mask

**BGS-TRACE-641**. Independently reviewed analytic source.

12 December 2026. **Working proof for independent audit**, not yet a claim. This sharpens X1 at fixed positive R from [physical_native_dense_phase_maximal_runs.md](physical_native_dense_phase_maximal_runs.md) (X). Inputs and notation: X §§1–5, **bgs_20261212_dense_phase_incidence_only_obstruction.md** (O), A = **physical_native_four_switches_intrinsic_cell.md** §§2,4–6, and the relative Gibbs lemma of **physical_native_two_short_links_absolute_bound.md** §3. For the last threshold extraction use **bgs_20261212_dense_phase_multiplicity_tail.md** (Y). This concerns the *physical*, fixed-coupling, zero-twist pair coefficients and a test of the labelled threshold array alone. There is no lower bound for an unmasked sum, spectral statistic, or general enlargement.

## 1. Statement and scales

Use the constants b,B,κ of X. Let
\[
 a=\frac1{8+4\kappa},\qquad \eta=\frac1{1+2\kappa a}=\frac{4+2\kappa}{4+3\kappa},
 \qquad 1/\eta-1=\tfrac12-4a .
\]
Thus \(\eta>6/7-10^{-68}\) with the sharp b,B. For \(\delta=R/\sqrt N,\ R>0\) fixed, \(m\asymp N\) and odd N, the intended result is an indicator of the binary matrix supported on perfect-matchable pairs, with
\[
 \left|\sum_{x,y}\overline{\beta(x)}\beta(y)\,T(E)\right|
 \ge \exp(c_R m^\eta).
 \tag{Z1}
\]
The same indicator works on distinct primitive pairs. At \(\delta=m^{-1/2+o(1)}\), any fixed \(0<\eta'<\eta\) gives \(\exp(c_{\eta'}m^{\eta'}\log m)\) with an adapted indicator.

Take the largest even \(s\le c_0m^\eta\), \(c_0\) small; in the general radius case take \(s\asymp m^{\eta'}\) even. Keep H and \(\gamma=\delta b^{-H}\) exactly as X2 with the new a. Write
\[
 J=\lfloor m/(400s)\rfloor,\quad T_*=\lceil\sqrt s\rceil,\quad
 W=s^{1-4a},\qquad J\ge A_0 s^{1/2-4a}.
\]
The constant \(A_0\) may be taken arbitrarily large by decreasing \(c_0\); fix it after all geometric and operator constants. Thus \(J/\log m\to\infty\), \(T_*J=o(m)\), \(T_*J\ge A_0 W\), \(s\gamma=o(W)\). Use gaps \(100J\le l_i\le300J\). Each schedule uses X3 including **both incoming zeros** per transposition.

Require the following additional combinatorial condition for a sufficiently small fixed \(\varepsilon>0\), sufficiently large fixed \(k_*\), and fixed \(C_*\) large. For \(k_*\le k\le C_*\sqrt s\), any k consecutive source arc labels and any k consecutive labels in target order have at most \(\varepsilon k\) labels in common. This is a restriction on allowed schedules, not on the input array. It holds for a \(1-o(1)\) fraction of connected matchings, as follows.

Expose a path of k directed steps in target order, \(v_0,\dots,v_k\) all distinct, with chords \((v_{j-1}+1,v_j)\) modulo \(2s\). A repeated chord must be reversed; let p be their number. There are at most \(2^k k^p\) choices of the p pairs of steps. For a fixed such pattern, their \(2p\) equalities \(v_b=v_a+1\) are independent constraints: each predecessor index a occurs at most once as a tail, and each output index b at most once as a head, because each step belongs to at most one pair. A consistent cycle would have length divisible by \(2s\), impossible. Thus at most \((2s)^{k+1-2p}\) choices of values remain. The probability of each specified path having exactly those repetitions under a uniform unrestricted matching is at most \((C/(2s))^{k-p}\), by the \(k-p\) prescribed distinct chords. If \(p\ge\varepsilon k/4\) this already gives \(2s\,C^k(k/(2s))^{\varepsilon k/4}\) after summation (increase C). Otherwise \(\varepsilon k\) prescribed hits on a fixed source interval of size k involve at least \(\varepsilon k-2p\) free components of the equality graph. Each such component loses a factor at most \(k/(2s)\) in its choices. Sum over the hit sets at cost \(2^{k+1}\). Union over \(2s\) source intervals, all k, and condition on connectivity at cost \(s+1\) by the matching count in M §4. With \(k_*\) sufficiently large the exceptional probability tends to zero. A k-label target interval extends to the distinct path required by this argument under connectivity.

## 2. Positive reference events and localized observables

Use the fixed primitive Markov code of X, with diameter so small that two marked points with the same symbol are within one tenth of the small comparison tolerance in the cone argument, and with the ordinary mixing transfer-operator estimates uniform at small h. Denote the stationary two-sided symbolic law by \(\mu_h\), and its projection by \(\nu_h\). In pressure-normalized periodic sums use the *exact real potential* \(p_h-P_h\) on this code. For every word of length \(u\le m\),
\[
 \mu_h[w]/\mu_0[w]\le C .
 \tag{Z2}
\]
Indeed use the auxiliary period \(u+C'J\) and the one-block comparison as in X §5 step 2; the ratio is \(\exp O((u+J)/N^2+e^{-cJ})\). Stationary joint word probabilities across g free symbols agree relatively with products up to \(\exp O(n q^g)\) on n blocks. This follows by the same positive operator comparison as for the cyclic law, without closing the cycle. All symbols, words and representatives below are on this genuine Markov code.

A basic block at a cut is the centered radius-J word; use one physical representative per word. For a transposition e let
\[
 B_e=1_D K_N,\quad
 p=\Pr_{\mu_h\otimes\mu_h}(D),\quad z=\mathbb E_{\mu_h\otimes\mu_h}B_e
\]
on the two representatives, with X4 and X6. These numbers are common to all e. By X5, X7 and the proof of X9,
\[
 p\ge c\delta^2 B^{-2H}\ge m^{-2},\qquad
 |z|\ge p\exp(-C s^{-4a}),\qquad
 |B_e|\le\exp(O(\gamma+N^{-2}\log m)).
 \tag{Z3}
\]
Use an outer representative event \(D^+\) obtained by allowing an \(e^{-cJ}\) tolerance at all walls of D, with c sufficiently small. Its probability is \(p+O(e^{-cJ})\), and the corresponding representative wall event has probability \(O(e^{-cJ})\) by X §§3,5. Outside representative distances \(\le4\gamma\) take both events to be empty. Let P be the requirement that **every** representative cut pair has distance \(\le4\gamma\). All genuine acceptances imply P by X §2. Whenever P holds the true cyclic shadow y exists, regardless of acceptance. In X4–X8 one may replace the auxiliary small-gap domain by \(d(u,v)\le5\gamma\); the D cutoff remains \(3\gamma\). No gap in this enlargement but outside D's cutoff can pass the actual decision, since X3 implies gap \(\le2\gamma\). In particular one may include the redundant \(3\gamma\) cutoff in every local core by imposing it on the **representatives**, avoiding any additional fine-distance wall.

The genuine integrand on the periodic code, after removal of \(e^{S_m p_h(x)}\), is up to a relative \(O(e^{-cm})\) on accepted sources a product of the following actual functions:
* \(G_e\) at each transposition, consisting of the six binary tests at \(-H,H,H+1\) at its two joins (the three per triple as in X4, now for the true shadow), the redundant representative cutoff, and the exponential of local exponent contributions at dates within J of either join;
* \(F_t\) at each remaining target date t, the exponential of its exponent contribution alone.

Here a date t, with aligned source date \(\sigma(t)\), contributes the difference at \(y_t,x_{\sigma(t)}\) of \((-\phi+f_h)/2+i\theta_h\), and its scaled signed ribbon for the map step starting there. Assign the signed connection triangle at each join to the join itself. This is exactly the decomposition in A §5, O4 and X8 **before** replacing finite shadows by isolated brackets. Opposite direct chords cancel; the gauged periodic \(p_0\) difference is the negative of the whole-period \(\phi\) difference. Endpoint hits force all padded bits by X §4. The estimates there, used on each individual collar, give on P
\[
 |F_t-1|\le e^{-cJ},\qquad
 |G_e|\le 1_{D^+}\exp(O(\gamma+N^{-2}\log m)),\qquad
 |G_e-B_e|\le e^{-cJ}+C\,1_{\rm representative\ wall}.
 \tag{Z4}
\]
The last difference is zero outside \(D^+\). For the extra cutoff use the cone estimate on the two adjacent arcs with tracking \(O(\gamma)\) before the padded end, so the two hits at each join force each prediction at the join to be within \(\gamma\) for large m. Equivalently compare to the isolated brackets; their positive and negative leaf distances at the join are \(\le (1+o(1))\gamma\) on the required hits. These imply the gap \(\le (2+o(1))\gamma\).

## 3. Local level expansion and the hard wall estimate

For a level \(1\le r\le T_*\) put \(D_r=rJ\). Around each of the two joins of e include source intervals of radius \(10D_r\) about the two source cuts and, via \(\sigma\), all source symbols visited by the two target intervals of radius \(10D_r\) about the joins. For t include just one source interval around \(\sigma(t)\) and one target interval around t with the same radius. Enlarge each union to whole source arcs it meets, including basic blocks at both ends. These supports are nested, comprise \(O(r)\) source arcs, and are independent of the actual symbol values.

Define \(G_e^{(r)},F_t^{(r)}\) by taking their exact values on one arbitrary P-satisfying periodic extension of the specified local symbols. If none exists keep the preceding value. Level zero is respectively \(B_e,1\). Write \(\Delta_{i,r}\) for the differences of successive levels. On comparing any two such extensions, source positions at the tested dates agree to \(e^{-cD_r}\) by the cone bound. So do the target positions: throughout the selected target intervals both shadows are \(O(\gamma)\)-close to their reordered references, and the references share a symbol at every date. The middle subinterval thus has exponential precision by the cone bound. **There is no need for a source window of radius \(D_r\) around every visited target date.** Hölder scalar terms, smooth small-lift areas and \(O(JN)\) prefactors give the same estimate, reducing c. Consequently:
1. Every \(F_t\) increment is at most \(Ce^{-crJ}\); a core increment is supported in \(D^+\) with the same magnitude bound except at a binary wall. For \(r=1\) use the representative wall in Z4; for \(r\ge2\) a genuine change of binary decision implies that a P-extension of the level-r support realizes an exact tested distance within \(Ce^{-crJ}\) of \(\delta\), by comparison on the common level \(r-1\). Every such change also lies in the representative wall, by Z4's comparison (including cases where both products vanish, for which the increment is zero). The same estimates with \(r=T_*\) hold for the last approximation to the actual functions on P.
2. **Fine wall bound.** Under the stationary law on the relevant support, or independent stationary laws on disjoint larger word intervals containing its connected pieces, the probability of the indicated binary change at level r is at most \(Ce^{-crJ}\). It suffices to prove the same bound for any of the six tests. For r bounded by a fixed constant use the representative wall estimate, with a smaller c. Otherwise put \(D'=rJ\).

To prove 2, consider a positive test at date \(H\) or \(H+1\) on an incoming side. Its original source reference is the continuation of the incoming source arc beyond the cut j; its **future** therefore starts down arc j, while the actual target begins the different arc \(\pi(j)\). Free the \(\ell=\lfloor c_1D'\rfloor\) consecutive symbols immediately *after* this source test date and fix all other symbols in the support. Here \(c_1>0\) is a sufficiently small fixed constant. Also specify the free symbols appearing along the true target interval of radius \(D'\) about the test, at cost at most \(|\mathcal A|^{c_2 D'}\) choices for alphabet \(\mathcal A\), with \(c_2>0\) as small as desired. Indeed the free segment and that target interval are covered by source and target paths of at most \(C r\) successive arc labels, and their overlap in labels is at most \(\varepsilon C r\). Each shared arc costs at most \(300J\) symbols. Choose \(\varepsilon\) small after \(c_1\) and take the bounded-r cutoff sufficiently large. This uses precisely the overlap condition of §1, and only the single target interval, not the other intervals included in the support.

For every successful free word choose one P-extension realizing the wall. All its target test positions are mutually \(O(5^{-D'+O(1)})\)-close by the cone comparison on the common target symbols. For such a wall the small difference between source and target is in the strict unstable cone: the isolated positive-time bracket difference is along an unstable leaf with slope uniformly \(<1/2\), the actual comparison differs by \(O(e^{-cJ})=o(\delta)\), and its norm is \(\delta+O(e^{-cD'})\). Split by the two signs of the dominant component. In each class, the source unstable coordinates in a common lift differ by \(O(e^{-cD'})\). All source test positions have common past symbols for at least \(D'\) steps, so their mutual distance is also \(O(e^{-cD'})\): if their stable component dominates, iterate backwards in the cone to that past endpoint. Hence for sufficiently small \(c_1\) the source positions track one another for the entire free segment by the Lipschitz bound B. Every coded point in the union of the successful free cylinders tracks a representative of its class throughout this segment up to the Markov diameter plus \(o(1)\). At the midpoint it lies in a ball of radius \(O(5^{-\ell/2})\) by the cone comparison. The union of these free-word cylinders has stationary probability \(O(5^{-\ell})\) by area and Z2. For a negative test at \(-H\) use the stable component, free the immediately preceding symbols instead, and reverse time.

Conditioning on the fixed exterior word portions costs at most a constant times the stationary probability of the free-word event: the Gibbs upper bound for a concatenation is \(C\mu_h[u]\mu_h[w]\mu_h[v]\) by bounded distortion, and allowing all middle words of length \(\ell\) gives \(\ge c\mu_h[u]\mu_h[v]\) by the free-gap relative comparison; an empty end is harmless. The freed interval lies in one connected source component, and extra independent larger components are fixed. The preliminary specification of overlaps is a union bound, **not** a conditioning on rare overlaps. Choose \(c_2\log|\mathcal A|<c_1\log5/2\). This proves the claimed exponential fine wall bound. For fully periodic positive estimates on a support not filling the cycle one can first merge nearby specified intervals, leaving free gaps at least J, and use the relative cyclic estimate. In particular these shell comparisons need no absolute continuity of \(\nu_h\).

## 4. Positive bounds used under independent block laws

We give details before performing any complex cancellation. Use the same argument under the normalized positive cyclic law or a product of stationary word probabilities on contiguous aggregate intervals with gaps at least J (the latter arise in §5). Designate a subset of v transpositions as active. A term has k nonbaseline increments, of which the core ones are on active transpositions. Let r be the largest level, zero if \(k=0\). Its assigned active factors are all v core factors, either \(\Delta_{i,r_i}\) or \(B_i\), and all nonbaseline interior increments. The baseline interior factors are 1. Assume all the basic blocks of active transpositions and all increment supports are included in the observed intervals, with every connected support component contained in a single observed interval. Then, for fixed k and levels, the sum of absolute active products is at most
\[
  p^v\,\exp\{C s^{-4a}v-cJ(k+r)\}, \quad k>0,
 \tag{Z5}
\]
and at most \(p^v\exp(C s^{-4a}v)\) for \(k=0\). Here and below constants do not depend on the layout or the sufficiently small choice of \(c_0\). When discarding arbitrary other coordinates, the word laws stay stationary within each observed interval. A small additive error is not needed in Z5.

Indeed in a first bound charge \(e^{-cJ}\) per interior increment and either \(O(e^{-cJ})\) in magnitude or a representative-wall event for each nonbaseline core. Every core still has its \(D^+\) support. By the basic-block relative comparison (within each observed interval, then over independent intervals, or cyclically) the simultaneous cost is at most
\[
 e^{O(sq^J)}(p+Ce^{-cJ})^v
 \exp(O(v(\gamma+N^{-2}\log m)))\,(C m^2e^{-cJ})^k .
\]
Here \(p^{-1}\le m^2\) and a fixed exponential in k absorbs the choices of wall versus small factor. For a second bound, retain only the exponential estimate for the largest level increment. For an interior increment or a small core increment it holds in sup norm. Otherwise §3 gives probability \(O(e^{-crJ})\) on its local support. Keep the \(D^+\) demands for all active pairs except those with a basic block meeting or within J of this single support, removing \(O(r)\) such pairs. If necessary merge support pieces with gaps smaller than J, without changing this count. Apply the positive relative comparison to the resulting supports and remaining basic blocks; the exponential fine wall bound applies to each union of support words under the independent stationary laws on those support pieces. The loss is at most \(m^{C r}C^k\) beyond \(p^v\exp(O(s^{-4a}v))\). Since \(J/\log m\to\infty\), the geometric mean of the two bounds gives Z5. For \(k=0\) the elementary basic-block bound suffices.

On the periodic code the exact marked integrand is zero off P; so is the product of truncated approximations, since a violated pair has both baseline and every approximant zero. On P, replacing all functions by their values through level \(T_*\) costs in the positive normalized integral
\[
 p^s\exp\{C s^{1-4a}-cJT_*\}.
 \tag{Z6}
\]
To see this telescope the bounded actual and approximating products. Use their \(D^+\) supports, the bound \(1+O(e^{-cJ})\) on every interior factor, and the second estimate of the preceding paragraph for each possible final error. The polynomial number of sites and the loss \(m^{O(T_*)}\) are absorbed by reducing c. The same argument covers the \(O(e^{-cm})\) physical transverse error. Z6 is \(o(|z|^s)\) by Z3 and choice of \(A_0\).

## 5. Exact expansion across inactive gaps

Here is the operator argument ensuring a local loss, rather than a factor exponential in the total number s of barely oscillating amplitudes. Fix a choice of k increments and their levels, and write \(U\) for the union of all their source supports. Mark the source arcs in those supports (there are \(O(kr)\)), including the basic blocks at their ends. Make an aggregate word for each maximal contiguous run of such marked arcs and their endpoint basic blocks. Every remaining basic block is a singleton word. They have free gaps at least J. Mark as initially active each transposition having an endpoint in an aggregate run. For \(k=0\) use the \(2s\) singleton words alone. Any expansion term is a function of these observed word values only.

If the marked arcs and their endpoint blocks involve at least \(s/2\) cut labels, apply Z5 directly on the cyclic code with \(v=s\). Then \(s\le Ckr\), and for this term its ratio to \(|z|^s\) is at most
\[
 \exp\{C s^{-4a}\min(kr,s)-cJ(k+r)\}.
 \tag{Z7}
\]
The remaining terms have \(n\ge c s\) observed words separated by gaps at least J, since at least \(3s/2\) singleton cut words remain.

Pass to the normalized future transfer operator \(\mathcal L\) for \(p_h-P_h\) on a fixed symbolic Hölder space, and put \(\Pi f=\mu_h(f)1\). With a uniform \(q<1\), on this space
\[
 \mathcal L^g=\Pi+E_g,\qquad
 \|E_g\|\le Cq^g,\qquad
 T_w f=\mathcal L^{|w|}(1_{[w]}f),\qquad \|T_w\|\le C\mu_h[w].
\]
The last estimate is (6) of the relative lemma with a bounded Hölder factor evaluated on a prepended word; it follows by the same distortion argument. For \(d=\lceil JT_*\rceil=o(m)\) choose one representative in every d-symbol future cylinder, and let \(P_d f\) be the function taking the representative value on each cylinder. Its Hölder operator norm is uniformly bounded (two representatives of cylinders with a common j-prefix share those j symbols), \(P_d1=1\), and its rank is \(\le e^{Cd}\). On an observed tuple \(w_1,\ldots,w_n\) in cyclic order with respective following gaps \(g_1,\ldots,g_n\), the normalized periodic mass equals, with positive relative error \(O(e^{-cd})\),
\[
 \operatorname{tr}\big(P_d\,\mathcal L^{g_n}T_{w_n}\cdots
                            \mathcal L^{g_1}T_{w_1}\big).
 \tag{Z8}
\]
This is a finite-rank trace. To verify it, sum the output at each d-cylinder representative on input its own cylinder indicator. Every admitted predecessor of length m begins with that prefix and closes to a unique periodic word, and conversely. The two futures agree for \(m+d\) symbols, so normalized weight distortion summed over all m dates is \(O(\theta^d)\). Crucially d need **not** fit in one free gap; no independence estimate is applied to this prefix. The seam may be chosen at any observed word boundary. Summing the approximation error against an absolute term is bounded by \(O(e^{-cd})\) times Z5 with \(v=s\). This is harmless even against \(|z|^s\) by Z3 and \(d\ge A_0 W\), also after summing all increments below.

Expand each free gap in Z8 as \(\Pi+E_{g_i}\). If all gaps are errors, finite rank gives the estimate
\[
 e^{Cd} C^{2n}q^{Jn}\prod_i\mu_h[w_i].
\]
It is exponentially negligible after summing with our bounded marks, since \(n\ge c s,\ d=o(Js)\) and \(s\log m=o(Js)\). A finite-rank trace has modulus bounded by rank times operator norm, by its nonzero eigenvalues.

Otherwise at least one rank-one \(\Pi\) is available. Cut the cyclic product at such a projection. Each word surrounded by two projections gives exactly the scalar \(\mu_h[w_i]\) via \(\Pi T_{w_i}\Pi=\mu_h[w_i]\Pi\), also across the seam since \(P_d\Pi=\Pi\). A chain adjoining activated error gaps is bounded using the operator norms above. With t activated gaps the total cost is \(C^{O(t)}q^{Jt}\) times the stationary word weights for these chains: at most \(2t\) words are adjacent to activated gaps and \(P_d\), if present inside a chain, costs only a uniform constant. No dimension loss occurs. More precisely, the chain scalars depend **only** on words in the chains; untouched singleton factors remain exactly independent in the sum.

Add to the active transpositions those with either endpoint in a chain. All other transpositions are represented by two singleton words, with stationary weights, and untouched by the increments. They integrate to \(z\) each, prior to absolute values. For active words the remaining chain weights are bounded as above, and all other word weights are their exact stationary probabilities. Apply Z5 with
\[
 v\le C\min(s,kr+t).
\]
Thus, except for \(k=t=0\), the term divided by \(|z|^s\) has upper bound
\[
 \exp\{C s^{-4a}\min(s,kr+t)-cJ(k+r+t)\}.
 \tag{Z9}
\]
For \(k=t=0\) the term is exactly \(z^s\). No chain growth constant was charged per inactive word or per merely observed cut.

Finally
\[
 \min(s,kr)\le\sqrt{s}\max(k,r),\qquad
 J\ge A_0s^{1/2-4a}.
\]
Choose \(A_0\) large so that Z7 and Z9 are at most \(\exp(-c'J(k+r+t))\) for every nonleading term, taking \(t=0\) in Z7. There are at most \(m^{C(k+t)}\) ways to choose the k nonbaseline sites and levels and the t activated gaps. This sum is \(o(1)\). The same count against Z5 absorbs the seam errors (factor \(e^{-cd+Cs^{1-4a}}\)) and the all-error trace terms (factor \(e^{-cJs}\), even allowing \(e^{O(m\log m)}\) only where the individual \(e^{-cJk}\) decay is kept). More explicitly, on the all-error trace bound multiply by Z5 with \(v=s\) under the independent observed word laws before summing, so only \(\sum_k m^{Ck}e^{-cJk}\) is needed. This proves uniformly for each restricted schedule that its periodic signed mass is
\[
 e^{mP_h}z^s(1+o(1)).
 \tag{Z10}
\]
The geometric/symbolic discrepancy costs \(O(e^{-cm})\) as in X §5 on the **original** marked product, once, before any expansion, and is negligible by Z3. The common complex phase in Z10 must not be discarded before summing schedules.

## 6. Extracting a Boolean indicator

The number \(\mathcal N\) of allowed schedules is at least \(m(c m^2/s)^s\). Indeed for the gap compositions start with \(2s\) integers \(\lfloor m/(2s)\rfloor\) or one larger summing to m, and add independent integers in \([-20J,20J]\) summing to zero. The zero sum is a most numerous value (the convolution of symmetric unimodal integer sequences is again symmetric unimodal, by decomposing each into centered interval indicators). Thus at least \((40J+1)^{2s}/(80sJ+1)\) gap lists work. Mark an arbitrary source origin, divide by \(2s\) for the marked cut, then multiply by the count \((1-o(1))(2s)!/[2^s(s+1)!]\) of allowed connected pairings and m independent target origins. This gives the bound including fixed exponential constants.

Let M count **these restricted** schedules on the binary matrix. Y1 applies to this subfamily with the reference probability p of Z3: its proof uses only the first-schedule minimum spacing and X3, and an upper count by all alternatives. Here \(J/\log m\to\infty\), \(H=O(\log m)\), \(p\ge m^{-2}\), and \(s\log m=o(m)\). In Y §3 delete \(O(T)\) cut pairs for \(T=\lfloor s/\log m\rfloor\), losing \(m^{O(T)}\), where \(TJ=o(m)\). The retained duplicate bound \(5^{-JT/6}\) beats \(e^{-D_0s}\) for any fixed \(D_0\), and the pressure-normalized coding and imprimitive errors are negligible. Thus the absolute cost of multiplicity \(>e^s\) or exclusions of non-distinct-primitive pairs on each first schedule is \(\le p^s e^{-D_0 s}\).

By Z10 the common-argument sum with multiplicity has modulus \((1+o(1))\mathcal N e^{mP_h}|z|^s\). Apply the layer-cake argument of Y §4 to \(\min(M,\lfloor e^s\rfloor)\): one of the Boolean thresholds \(T(E)=1_{\{M(E)\ge j\}}\) achieves at least \(\mathcal N p^s e^{-C s}\) in modulus and the same threshold works after restriction to distinct primitive pairs. Every accepted matrix has a perfect matching. By Z3 at fixed R this yields
\[
 m\left(\frac{c_R m}{s^{1+2\kappa a}}\right)^s .
\]
Take \(c_0\) smaller if needed. For the general radius replace \(c_R\) by \(m^{o(1)}\). This establishes the proposed Z1 with the stated scope. Threshold existence uses no claim that its value is efficiently computable from N alone.
