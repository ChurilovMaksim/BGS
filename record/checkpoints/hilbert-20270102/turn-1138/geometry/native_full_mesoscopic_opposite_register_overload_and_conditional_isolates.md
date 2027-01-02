# The entire mesoscopic opposite-charge register at the cold pin: resolving the unobserved neutral flags on an overloaded pair

**Original observable and bound.** Take the unchanged literal coupled W6 pin on the tower and canonical band, with precisely the bare rooted orbits, actual physical amplitudes, directed half-open conventions, genuine enters/exits and no full-circle-zero flag as in 31188025 and d224f2b7. The two simultaneous charges are EXACTLY +1,-1. Write B_D=(the two complete D-self lists, the complete list of all distinct-offset mutual flag pairs sharing D consecutive edges on either original time circle). Write R_l for the **whole** set of mutual maximal flags of length at least l, including the neutral isolated ones, irrespective of how many other flags or overbookings occur. The combined datum contains exact starts, offsets and full endpoints, not just counts.

There are native constants C,c>0 such that, if C log(2m)≤D≤m/4, D<l≤m, K=floor(m/(l−D)), for every |F|≤1 of **both** registers with F(empty,R)=0 and arbitrary original root characters ξ,η,
\[
 \left|\sum_{X,Y\ {\rm primitive}}\beta_m(X)\overline{\beta_m(Y)}
             \xi(X)\eta(Y)\,F(B_D(X,Y),R_l(X,Y))\right|
       \le C\exp[-cD+C K\log(2m)].                                      \tag{1}
\]
The term on the right is useful when the positive read budget is smaller than the negative cost; the result does not call the large positive raw total a probability. The unknown neutral flights on a second, possibly remote part of the clock may now be read by the test. For a fixed finite cap s on the number of unreported flags which a test has polynomial interaction order in (see §2), replace K by s. In particular for every fixed rho>0 the *entire* rho m mutual list is available under one logarithmic overbooking or self report, at any fixed inverse-power precision by increasing D/log(2m). In all cases the tableau is still a finite geometric-label mark, not access to the complex amplitudes of individual pairs.

**Full mesoscopic overbooking theorem.** Let γ>0 (allowed to vary) and a=γ/(1+γ). If l≤m and a l²≥C m log(2m), then for every bounded function H of the *whole* R_l of norm at most one, vanishing unless its sum of flag lengths counted with multiplicity is at least (1+γ)m, the actual above opposite-charge sum with H(R_l) is at most
\[
                            C\exp[-c a l].                               \tag{2}
\]
For any fixed overload fraction the result applies already for l≥C_γ sqrt(m log(2m)), with all relative offsets counted only once as a pair and **arbitrary bounded nonlinear marks of ALL long flags**, not just the offending overlap. Optional geometric/all-reroot radical deletions add the explicit separate bound in §3. Earlier d60b5f2e: d2cb7525 / native_all_scale_macroscopic_overbooking_by_joint_template_arrangements.md proves this notion with fixed positive macroscopic scale and fractional margin, using its own differentiated limited-dimensional argument. Result d224f2b7a52cf0740aa3185e3a82e8e8658f0e408803d48c4e71679736d76f36 reaches logarithmic overlap lengths for the *reported* full overbooking/self list, but expressly cannot mark untouched isolated flags. We apply that actual theorem as a black box, along with the predecessor's ordinary single-flag Wiener bound, with independent character summation; this yields (1)-(2) also for strictly submacroscopic l and actual nonlinear joint marks. It is not a second proof of the log-self sieve or a claim that every isolated neutral flight cancels alone.

## 1. Recover precisely the free labels at a fixed observed register

A potential mutual flag f=(a,i,t), t≥l, has indicator P_f(X,Y). There are at most m³ choices (a,i,t). The fixed single-flag lemma in 31188025 §2, itself the two adjacent nonzero edge indicators times its entire full-length clean window in physical_logarithmic_blank_winding_suppression_2026-12-04.md §§5–6, gives finite-group Wiener norm ≤Cm^18 uniformly in the full t, not e^{Ct}. It includes the two strict adjacent failures. Pull back along the bare homomorphism (X,Y)↦X−L^a Y of G_m². Restriction retains the same norm; any product of j P_f has ordinary normalized Wiener norm ≤(Cm^18)^j. No test of the actual phase, arbitrary extra real meeting point, or unrestricted physical path is being pulled back.

For a fixed realized B let C(B) be the set of length≥l mutual flags explicitly present in an overbooked pair named by B. Because these are the two COMPLETE original labels, one need not infer its length from the duration of a derived common core. Some such flag can appear together with a shorter partner not reported in R_l; it still belongs to C(B). The remaining I=R_l\C(B) includes only flags having no D-long overlap with ANY other mutual flag on either shore. Distinct flags at its own offset already have disjoint edges by genuine maximality. On each I source arc trim its first and last r=floor(D/2) edges. If two remaining arcs shared an edge e, both original arcs would contain the full 2r+1 consecutive edges centered at e. Since 2r+1≥D, their distinct-lag pair would have been reported. This contradicts membership in I. The argument is cyclic, works on both sides of the wrap and does not assume the entire two-arc overlap is connected. Full-circle-zero flags are absent. Therefore
\[
    \sum_{f\in I} (t_f-2r)\le m,\qquad
    |I|\le\left\lfloor m/(l-2r)\right\rfloor\le K.                 \tag{3}
\]
We only need source disjointness. No bound of this sort was claimed for the number of *reported* flags or for the total positive mass of all isolated flights.

## 2. Conditional finite differences over the genuinely missing labels

Define, for A any subset of the universe of potential long flags,
\[
 D_A(B)= {\bf1}_{A\cap C(B)=\varnothing}
     \sum_{T\subset A}(-1)^{|A|-|T|}\,F(B,C(B)\cup T).
\]
On impossible data extend F by arbitrary values of modulus ≤1, with F(empty,·)=0; also define C for such B by the stated deterministic label operation. Then |D_A|≤2^{|A|} and D_A(empty)=0. Ordinary subset inversion at a specific actual pair gives the exact pointwise equality
\[
  F(B_D,R_l)=\sum_{|A|\le K}D_A(B_D)\prod_{f\in A}P_f .
                                                                    \tag{4}
\]
Indeed if the product is nonzero and the prefactor not killed, A⊆I, so (3) makes the truncation exact; summing the differences over A⊆I telescopes to the claimed value. The choices A are universal and are made BEFORE using the signed measure. We do not extrapolate the small signed mass of B to a subset selected by an arbitrary base-phase mark. This exact conditional identity is needed for that reason.

For a fixed A, normalize D_A by 2^{-|A|}, expand the ordinary finite character series of the product P_f, and use d224f2b7 (1) on every resulting pair of characters. This costs ≤Ce^{-cD}(2Cm^18)^{|A|}. Only here do we take the absolute sum of coefficients. The number of subsets of order j is at most m^{3j}, and summing j≤K proves (1), with a new absolute constant. More generally if the extension may be chosen so that for each actually realized B the set function T↦F(B,C(B)∪T) has all mixed differences of orders >s equal to zero on subsets of I, then (4) stops at min(K,s). This includes any fixed-degree bounded statistic, with coefficients allowed to depend arbitrarily on the full B. It does NOT include an arbitrary nonlinear mark of many isolated logarithmic flags.

## 3. Overload forces an observed overlap without guessing which flag won

Take D=floor(a l/4). The hypothesis in (2), given a sufficiently large native constant and l≤m, implies D≥C₀ log(2m), D≤m/4 and K≤2m/l. If B has no reported overlap, (3) holds for ALL of R_l. Its total duration is ≤m+2r |R_l|≤m/(1−D/l)≤m/(1−a/4)<(1+γ)m. Thus any actual pair selected in (2) has a nonempty overbooking list (not merely a self-contact). Insert the indicator of its nonemptiness when extending F in (1). The assumed a l²≥C m log(2m) makes C K log(2m)≤cD/2, proving (2). For an original fixed normalization the per-clock statement simply sums with its actual coefficients.

For optional removal of same-geometric pairs, a nonempty B forces a true positive maximal nonzero self-flight of length at least D on one common primitive geometry (use the reversed half-open box when swapping the two shores). Its polynomially many reroots cost only poly(m)e^{-c'D} in squared modulus by 31188025 §2. For distinct geometries, the nonzero-radical positive two-shore bound TRACE1958 (5) plus at most m² reroots costs poly(m)e^{-c_tau m/log(2N)}, independent of l,K and of the values of the original |F|≤1. Do this pruning on the physical observable AFTER the identity; one need not multiply the radical loss by the potentially large Wiener budget in (4). It would be false to announce a uniform e^{-c l} radical bound for l near m from this input.

**What remains.** For the full unread nonlinear mutual union at the logarithmic scale with a macroscopically large free neutral family, (1) need not be small. Even a completely isolated single mutual flag is outside (1) if both shores are self-avoiding and there is no D-overbooking. No claim follows here about this remaining ordinary partial matching, its complement, canonical −4/3, typical full spectrum or weak Sine₂.
