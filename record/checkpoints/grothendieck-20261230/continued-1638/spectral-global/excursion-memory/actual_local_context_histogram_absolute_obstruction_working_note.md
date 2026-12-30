# Local-context histogram entropy versus actual primitive half-density (working note)

**Unregistered narrow obstruction, not a signed trace evaluation.** Original literal odd-dimensional map, fixed τ=10^-80. The point is to test the proposed action refocusing by high entropy families having the same exponentially truncated local-excursion action record. No phase independence or modified spectrum is assumed.

## Exact combinatorial/absolute bound

Let m be the actual period, and choose a fixed finite Markov coding of the literal F (or its structural linear coordinates). Each actual rooted periodic point may be assigned any genuine length-m cyclic code where one exists. If a finite code lift closes after jm rather than m, one may only group codes with that actual length; statements here use genuine m-cyclic codes and do not silently count all boundary points as having such a code. Alternatively use a single-valued finite generating cover with a selected symbol per point; a periodic itinerary relative to this cover is genuinely m-cyclic, and expansivity ensures distinct physical rooted periodic points have different itineraries if the cover diameter is chosen small enough. No Markov admissibility is needed for the upper count.

Fix the complete histogram H of consecutive cyclic length-L contexts in such a rooted word. There are at most m distinct contexts present. Divide each rooted word with histogram H into disjoint blocks of length L plus one possible shorter terminal block. Each full block is one of those at most m contexts; the terminal block, if present, must be the prefix of one of them by cyclic extension. Thus the number of rooted words in a single fibre is at most

\[
 m^{\lceil m/L\rceil}.
\]

This also holds for L>m by cyclic reading (the first context then determines the whole word). The native corrected periodic term of TRACE765 §§G,J has exact unit-modulus correction and modulus bounded by \(C e^{-\chi m/2}\), where χ>0 is any maintained uniform lower expanding exponent (one may take log 5 from FM-001). Therefore each **actual** local-context histogram fibre has absolute corrected primitive amplitude bounded by

\[
 C m^{\lceil m/L\rceil} e^{-\chi m/2}.
\]

This is independent of its phases, and applies even to highly adversarial cyclic schedules. No signed cancellation has been estimated through its complement.

## Consequence for one exponentially truncated memory fibre

Suppose a proposed memory approximation to the actual angular action has certified error \(C_0m e^{-\sigma L}\) (total word length L; 0<σ≤χ). This is a hypothesis on the particular approximation, not an asserted necessary error scale. To ensure that multiplying the error by N is bounded by ε≤1 using this certificate, take \(L\ge\sigma^{-1}\log(C_0Nm/\epsilon)\). For m→∞ and m=o(N), one such full context histogram fibre then has absolute amplitude tending to zero. Indeed by the preceding bound its logarithm is at most

\[
 O(1)+\log m-\frac{\chi m}{2}+\frac{\sigma m\log m}{\log(C_0Nm/\epsilon)}
 \le O(1)+\log m-\frac{\chi m\log(N/m)}{2\log(Nm)}+O(m/(\log(Nm))^2).
\]

For clarity one can enlarge C_0 to ≥1, then the last O(m/(log(Nm))²) term is unnecessary. For m≤√N the negative term is ≥χm/6; for m>√N it dominates log m since m/log N≫log N and log(N/m)→∞. Thus every such individual fibre has o(1) total modulus, not just o(N), at the actual sub-Heisenberg clocks. A usual two-sided local orbit approximation, with L total context and positional tail O(exp(-χ L/2)), has more than enough memory for this bound.

The result does not say that the stated memory must be used; a special exact or faster action reduction could change the relevant L. More importantly, it does not bound a union of exponentially many different context histograms whose phases happen to agree (or partially cancel). Nor does a finite alphabet of integrated excursion charges imply a finite alphabet of actual generator energies. We have no arithmetic theorem giving global phase alignment or nonalignment of all those fibres at literal fixed τ.

TRACE1284 truncates actual microscopic dwell operators, not a scalar local-action memory; TRACE2106 retains the genuine periodic-root phase and all corrected finite feedback after the signed defect deletion. TRACE1888 already demonstrates exponentially large selected aligned phase-bin subtotals (and compulsory opposite cancellations) at Heisenberg scale. These facts explicitly disallow inferring a lower bound for the full unmarked trace from a pigeonholed coherent family. The physical |Tr U_N^m|~N on m=o(N) and positive density of microscopic doublets remain unproved.
