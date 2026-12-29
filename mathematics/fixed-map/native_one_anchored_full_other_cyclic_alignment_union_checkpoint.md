# Actual full alphabet signed synchronization union: one fixed anchor on one clock, every cyclic anchor on the other

Use the original actual full fixed smooth categorical partition, TRACE765 explicit corrected weights, the actual long moving word operator bounds and collective lifted column estimate of the full synchronized word collision theorem. Fix two rooted clocks \(5N/4\le m,n\le7N/4\), one prescribed cyclic anchor on the first orbit (rotate it to zero), and \(r\le\min(m,n)\). Independently conditional on the two deterministic rooted coordinate sequences define their smooth categorical labels at all dates. Let \(R(x,y)\) be the probability that the length-\(r\) word at the first orbit's prescribed anchor equals the length-\(r\) word at **some cyclic anchor on the second orbit**, without counting the match multiplicity. There is no distinguished label, return marker, disjoint-window requirement, or language entropy restriction.

**Theorem.** For every fixed \(A>0\), uniformly \(C_A\log N\le r\le\min(m,n)\) with sufficiently large fixed \(C_A\), the actual full signed rooted pair sum and its distinct-geometric restriction satisfy
\[
  \sum_{F^m x=x,F^n y=y}\beta_{m,x}(N)\overline{\beta_{n,y}(N)}
                                  R(x,y)=O_A(N^{-A}).            \tag{1}
\]
This covers all relative locations on the second clock relative to one fixed first anchor; it does not take a union over all possible first anchors simultaneously.

## 1. Factor the exact polynomial at the fixed first anchor

For \(u\in\mathcal A^r\) define the actual signed first-anchor coefficient \(b_m(u)\) as in the collective theorem and define
\[
 d_n(u)=\sum_{F^n y=y}\beta_{n,y}(N)\,
                {\mathbb P}_y(\text{some cyclic length-}r\text{ word equals }u).
\]
The complete pair sum is exactly \(\sum_{u\in\mathcal A^r}b_m(u)\overline{d_n(u)}\). The collective anchored estimate supplies
\[
             \|b_m\|_2\le C N^{1+\sigma/(2\gamma)}e^{-\sigma r}
                              +O(e^{-c_0m})                     \tag{2}
\]
for a fixed sufficiently small \(\sigma>0\) (decrease it below the fixed graph error exponent if needed). In particular \(\|b_m\|_2\) is bounded by the first displayed term with larger constant for \(r\le m\). This handles the complete full-language first word library without entropy cost.

For the second side fix \(u\). Apply the exact overlap-cluster inclusion-exclusion recurrence of the audited all-cyclic low-entropy language union theorem to the singleton dictionary \(\{u\}\). For each selected set of cyclic starts, incompatible overlapping assignments vanish; compatible labels are specified once at each covered date. Group consecutive starts into strict overlap clusters (gap less than \(r\)); between clusters there is a gap at least \(r\), so their covered intervals are disjoint, possibly adjacent. For each cluster interval with fixed endpoints and fixed assigned word on its union, the net alternating coefficient has absolute value at most one by the exact predecessor-list recurrence; the coefficients factor over a specified collection of separate cluster intervals. In the all-circle no-break case it has absolute value at most \(n\). This is signed coefficient cancellation *before* subsequent absolute bounds, not termwise suppression of exponentially many inclusion-exclusion starts.

## 2. Minimal coverings: no full alphabet factor in the synchronized bound

Each such cluster interval of length \(\ell\ge r\) can be covered by an inclusion-minimal subcollection of its original occurrences. It uses at most \(2\ell/r\) windows by the two-neighbor-gap redundancy argument of that theorem; it contains the first and last starts of the original linear cluster. For a fixed interval and length \(\ell\), the list of gaps for such a cover has at most \((2r)^{2\ell/r}\) choices. In the full cyclic no-break case the same bound holds with an extra \(n\) reference start factor. Assign each feasible cluster word a canonical such cover, e.g. the lexicographically first one in ordinary lifted interval order. This assignment is for counting after coefficient cancellation and need not itself have a dynamical meaning.

Crucially for each fixed cover and fixed \(u\), the entire covered word \(v(u)\) is uniquely prescribed if its overlapping assignments are consistent; otherwise it is absent. Conversely \(v(u)\) includes \(u\) at the first selected start and hence determines \(u\) uniquely. Thus the map \(u\mapsto v(u)\) on the compatible subset is injective, for each fixed cover. The same holds for the full cyclic word, using the fixed reference start and reading the associated \(r\) cyclic labels. Use fixed cut/reference rotation to put these labels in the ordinary chronological trace word. There is no count factor \(K^r\): the common dictionary word will be summed by the collective estimate (2) and the one chosen injectively determined second-side cluster.

## 3. Exact operator word bound summed over all cluster collections

The actual lifted norm bound on an individual chronological word \(V_v\) of length \(\ell\) gives \(\|V_v\|\le C N^{p}e^{-\sigma\ell}\), with fixed \(p\); the collective column theorem also gives
\[
 \left(\sum_{v\in\mathcal A^\ell}\|V_v\|_{\rm HS}^2\right)^{1/2}
 \le C N^{1/2+\sigma/(2\gamma)}e^{-\sigma(\ell-1)} .              \tag{3}
\]
This follows by applying its collective column bound to the initial one-step marks, whose total squared HS norms are \(O(N)\). Norms here are the actual adapted Hilbert norms; all trace bounds use their corresponding nuclear ideals.

Consider a collection of \(k\ge1\) specified disjoint second-clock cluster intervals, lengths \(\ell_i\ge r\), and fixed covers for each interval. For each compatible \(u\) their chronological marked operator word alternates \(V_{v_i(u)}\) of lengths \(\ell_i\) and fixed unmarked powers. If at least one date is unmarked, take one unmarked step in nuclear norm \(O(N)\), all other unmarked powers bounded, and use the uniform individual operator bound on all except, say, the first marked cluster. By trace duality and the HS bound on its operator norm, the absolute contribution of this entire cover group, summed over compatible \(u\) with the actual factor \(b_m(u)\), is at most
\[
 C N(C N^p)^{k-1}e^{-\sigma\sum_{i>1}\ell_i}
          \sum_u|b_m(u)|\|V_{v_1(u)}\|_{\rm HS}.
\]
The net cluster coefficient is uniformly bounded in absolute value by one and does not affect the inequality. Cauchy in \(u\), injectivity of \(v_1\) on this cover group, and (2),(3) bound the expression by
\[
       C N^{C_1}(C N^p)^{k-1}e^{-\sigma(r+\sum_i\ell_i)}.         \tag{4}
\]
Any additional consistency restrictions on \(u\), including those from other clusters or canonical cover choice, can only decrease this nonnegative majorant.

If all second-clock dates are marked, choose one marked step in the first cluster as the nuclear factor \(O(N)\); rotate the trace to remove that step at a cluster endpoint. The remaining chosen cluster word has length \(\ell_1-1\). Deleting a fixed date from its full word has multiplicity at most \(K=|\mathcal A|\), since the original word determines \(u\) injectively and only one of its symbols has been removed. Hence Cauchy and (3) still give (4), with a fixed factor \(e^{2\sigma}\sqrt K\) incorporated into the constant. In the full cyclic no-break case there is one reference-cut full length-\(n\) cluster; take a marked step nuclear and perform the same argument with its fixed cut, additional factor \(n\) for the recurrence coefficient, and at most \(n\) choices for the reference start. All logarithmic durations here tend to infinity, so the shortened chosen cluster is nonempty for large \(N\).

The number of possible ordered interval collections is at most \(n^{2k}\) (overcounting all starts and lengths). For each one the product of cover counts is at most
\[
 (2r)^{2\sum_i\ell_i/r}=\exp(o(1)\sum_i\ell_i)
\]
uniformly when \(r\ge C_A\log N\). For all large \(N\) this exponent cost is less than \((\sigma/2)\sum_i\ell_i\). Sum (4) over the cover groups and interval collections. Apart from fixed polynomial prefactors and the first marked interval's bound, the resulting geometric series is controlled by
\[
         N^{C_2}e^{-\sigma r}
                 \sum_{k\ge1}(C N^{p+2}e^{-\sigma r/2})^k .
\]
This is smaller than any prescribed inverse power by the fixed longer logarithmic duration. The no-break full cyclic single cluster has the same exponential suppression \(O(N^{C_3}e^{-\sigma(r+n/2)})\). Thus the *exact entire second-clock union polynomial* with the actual graph weight, summed against the simplified first-clock anchored vector, is \(O_A(N^{-A})\). There is no assumption of independence between different signed orbit factors or of disjoint start events.

## 4. Corrected pair weight and exclusion of same geometry

The second-clock whole truncated polynomial is replaced by the true smooth singleton occurrence event by the categorical product total-variation telescope. Uniformly at one continuous coordinate sequence, the \(\ell^1\) difference of this vector of occurrence probabilities over all \(u\in\mathcal A^r\) is bounded by \(n\) times the full label-law \(\ell^1\) error: for any complete length-\(n\) categorical assignment the incidence vector over distinct observed \(r\)-words has at most \(n\) ones. Thus the cutoff error summed absolutely over \(u\), even after multiplication by the exponential unsigned second-orbit graph mass, is superpolynomially small. Similarly the established absolute-summed one-side graph-factor difference \(O(.54^n)\) gives \(\ell^1\)-error at most \(Cn(.54)^n\) for the entire second-side \(d_n\)-vector, since the nonnegative true occurrence incidence probability vector has total mass at most \(n\) at each root. Multiply these errors by the bounded \(\ell^\infty\)-norm of the actual first vector from (2). This proves (1) with the two true simplified weights. No pair error was multiplied by an unbounded exponential unsigned opposite side.

For same-geometric pairs, the probability of the event is bounded by the union bound over the \(n\) second-side starts of the individual anchored match probabilities. Cauchy in the categorical alphabet bounds these by the soft product of \(S^{1/2}\) on the respective matched intervals of either orbit. The actual positive periodic Gibbs escape bound of the collective theorem applies uniformly to each such fixed interval. There are at most \(2N\) same-geometric partners per root; use \(|ab|\le(|a|^2+|b|^2)/2\) and the two one-side majorants. The correction is at most \(C N^2(e^{-cr}+e^{-c'N})\), hence negligible. This proves the distinct-geometric statement.

The proof resolves all overlaps, all higher orders, and the nonlinear occurrence union on the second calendar for a *single* anchored first word. It relies on the one-variable overlap-cluster recurrence and the injective reconstruction of each merged second-side cluster from that common word. If both first and second anchors are arbitrary simultaneously, different second-side clusters can use different first words and one cluster can involve many first anchors; the foregoing singleton reconstruction argument does not apply to the full two-calendar union. The full fixed-pinned form factor and BGS law remain open.
