# The true contiguous half-turn overlap front is strictly above one half

Work at the literal coupling, true \(N=41^n\) and even band clocks \(m=2g\). Use original raw W6 labels and centered maximal zero-carry flights, following the general all-offset result 31188025 and the sharp fragmented front 84a7e159. Set \(p_j=P_F(jf)\) for the actual half-unstable-Jacobian potential. Define
\[
 A=p_1+p_3>0,\quad B=p_4<0,\qquad
                  r_c=\tfrac12+\frac{A}{4(A-B)}.                   \tag{1}
\]
Thus \(1/2<r_c<3/4\). Strict positivity is not an assumption on pressure numerics: \(p_2=0<(p_1+p_3)/2\) by the strict convexity from the two actual distinct protected fixed-point unstable multipliers in FM-006, as sourced in 84a7e159. In the constant-Jacobian model this strict correction disappears.

Fix the two relative offsets \(0,g\). The starts of their two flights are arbitrary and independent. Let \(Z_m(\ell)\) be the total **positive** mass \(\sum|\beta_x\beta_y|\) of primitive, distinct-geometric, all-reroot-nonradical rooted pairs having a contiguous carry-free run of at least \(\ell\) edges at each of these offsets. For every fixed \(r\in[1/2,3/4)\) put \(\ell=\lceil rm\rceil\).

1. Uniformly at these clocks,
\[
   Z_m(\ell)\le C m^2\exp\{A(g-2e)+2e B\},\qquad e=\ell-g.       \tag{2}
\]
For \(\ell>3m/4+C\) there are **no** least-period pairs with the two flights, irrespective of weights. The \(O(1)\) ambiguity is a fixed physical/carry collar, not a fraction of a clock. The same upper holds if additional offset/start choices merely multiply the weights by a polynomial.
2. For every fixed \(1/2\le r<r_c\),
\[
 \lim_{n\to\infty}\ \frac1m\log Z_m(\lceil rm\rceil)
       =\frac12\big[(1-4(r-\tfrac12))A+4(r-\tfrac12)B\big]>0       \tag{3}
\]
along every sequence of even band clocks. For \(r_c<r<3/4\), (2) is exponentially small. No exact critical prefactor, signed lower or sharp global threshold for all lag orders is claimed. In particular full raw signed cancellation above one half is not contradicted by (3); **absolute** subtraction of all multiple alignments already fails on a genuine interval strictly above one half. This explains why simply replacing the small positive margin in 31188025 by zero is invalid for that technique.

## Upper: primitivity forces the extra folded intervals to be disjoint

Choose any two specifically registered intervals of exactly \(\ell=g+e\) consecutive clean edges within the flights. Take \(x\) compared to \(y\) on the first and to its half-turn \(L^g y\) on the second, with \(L\) in the original chronology. Let \(\delta\in[0,g]\) be the shorter circular separation of their starts modulo \(2g\). For any clean run both centered endpoint lifts are bounded. After a fixed collar at either end the two orbit positions are consequently arbitrarily close throughout, by the stable/unstable strip estimate. Choose a fixed closeness small compared with the norm of the toral automorphism and below its expansivity radius even after two triangle inequalities.

If \(\delta<e-C\), the two intervals overlap on a single consecutive arc of at least \(\ell-\delta>g+C\) dates. After fixed collars there are at least \(g\) successive dates at which \(y\) is uniformly close to \(L^g y\), both being close to \(x\). Since the pair interchanges on the second half clock, this is true for the entire \(2g\)-cycle. Expansivity gives \(L^g y=y\), contrary to primitivity. When the runs are viewed on the target shore instead, the second start is shifted by \(g\); its shorter separation is \(g-\delta\). Applying the same argument gives the other necessary bound. Thus
\[
                         e-C\le\delta\le g-e+C.                      \tag{4}
\]
It implies the no-pair conclusion when \(2e>g+2C\), and uses both primitive shores.

Fold into four strands \(X_i=L^{j+ig}x,Y_i=L^{j+ig}y\), \(i=0,1\), on \(0\le j<g\). For each offset the run contributes one matched edge at every folded date, with one *extra* edge on a cyclic length-\(e\) interval; the two offset colors are the disjoint perfect matchings of \(K_{2,2}\). The folded starts have circle distance \(\min(\delta,g-\delta)\). By (4), their two extra intervals overlap at only \(O(1)\) dates: on a circle of length \(g\) their intersection length is \((e-\delta)_++(e-g+\delta)_+\). Consequently at \(2e-O(1)\) dates there are three or four edges; at every other date there are two, one of each color. Discarding the fixed collars of the two runs changes only a bounded number of dates. There are also only a bounded number of linear subintervals on which the edge graph is constant.

An \(E=2\) graph with one edge from each color has one connected triple and one singleton; its physical covering-pressure rate is \(p_3+p_1=A\). A graph with three or four edges is connected and has rate \(p_4=B\). Apply the true four-strand connected-component covering proof in 84a7e159 to the fixed graph intervals, using regular \(O(1)\) distortion per interval and a fixed partition-sum bound for the omitted collars. The positive mass for the given starts is at most \(C\exp[A(g-2e)+2eB]\) since \(B<A\). Summing at most \(m^2\) ordered starts proves (2). There is no hidden assumption that equal bare words literally characterize all nearby true roots.

## Lower: a change of the singleton shore preserves both least-period possibilities

Take start \(0\) on the first matching and \(d=\lfloor g/2\rfloor\) on the second. Use runs of symbolic length \(g+E\), \(E=e+C_0\) with \(C_0\) a fixed padding large enough to retain \(\ell\) true centered-carry edges after trimming. Since \(r<3/4\), for large \(m\) the folded extra intervals \([0,E)\) and \([d,d+E)\) are disjoint. On those intervals the graph is connected. On \([E,d)\) the triple is \(X_0,Y_0,X_1\) and \(Y_1\) is free; on \([d+E,g)\) the triple is \(X_0,Y_0,Y_1\) and \(X_1\) is free. To see the labels, in the second color the lower source strand is active on \([d,g)\) and the upper source strand on \([0,d+E)\). Switching the singleton is essential: otherwise one shore could become a repeated orbit.

At each of the four folded macrointervals choose independently **one** admissible loop at a common vertex of the fixed finite mixing Markov code for every connected component, repeating the chosen loop on each strand in that component. A component with \(j\) strands contributes \(jf\) to the true Gibbs potential, with at most a constant junction distortion per strand/interval. A loop at a fixed vertex of length \(d'\) carries total partition mass \(\ge c e^{p_j d'}\) for all sufficiently large \(d'\); choose \(C_0\) also larger than the fixed mixing threshold (at \(r=1/2\) the two connected intervals have fixed length). Concatenating the four assigned strands into the original two \(2g\)-periodic symbolic roots is always admissible. Every required matching edge has identical symbols for its entire prescribed interval, including interior macrointerval junctions, because the two strands continue across the seams and both symbols agree whenever the edge is active. Only the two *global* endpoints of each full matching run require collars. By symbolic exponential continuity, throughout the retained interior the actual bare difference is sufficiently small at consecutive dates that its centered lift has no lattice jump. There are therefore indeed two contiguous, not just fragmented, native flights of length at least \(\ell\).

At the specified rooted coordinates the parent words and component loop choices are recovered from the pair of symbolic roots. The coding map is finite-to-one with bounded degree; the change to physical coordinates preserves this property. Hence the actual positive mass of this catalog, prior to exclusions, is at least
\[
                          c\exp[A(g-2E)+2E B].                       \tag{5}
\]
The bounded errors in \(E=e+O(1)\) cost a constant, not an exponential rate. This construction differs from imposing a shared prefix on all four strands throughout both runs.

If one shore \(x\) is improper its total physical half-weight over all its possible roots is \(O(1)\), by TRACE1888 §A on this clock. For each such \(x\), the other shore tracks prescribed pieces of the actual \(x\) trajectory for at least \(3g/2-O(1)=3m/4-O(1)\) distinct dates: its two prespecified matching intervals of length \(g+E\) have starts separated by \(d\) on one shore and \(g-d\) on the other. The union is at least \(g+\min(d,g-d)\) on either shore. Split this union into at most four intervals each with one chosen reference. The pointwise cumulative half-Jacobian upper on a matched piece of length \(b\) is \(C e^{-b\log(5)/2}\); bounded Hölder distortion plus a spanning cover of the rest charges at most \(C e^{p(m-3m/4+O(1))}\). Injection into the free gap choices follows from expansivity since the other locations have fixed small reference neighborhoods. The total improper contribution is consequently \(O(\exp[(p/4-3\log(5)/8)m])\), exponentially small since \(p\le \log(3+2\sqrt2)-\frac12\log5\). The same holds for the other shore. Same-geometry primitive mass is at most \(m\sum_x|\beta_x|^2=O(m)\). Nonzero distinct-geometric all-reroot radical deletions cost \(O(m^2N^2e^{-c_\tau m/\log(2N)})\), by the termwise positive TRACE1958 (5). For \(r<r_c\), the main exponent in (5) is strictly positive by (1), so all these deletions preserve the lower rate. Combining with (2) gives (3).

This theorem isolates an exact native positive overlap mechanism, specific to opposite half-clock lags. It is not the weaker conclusion that a manufactured phase filter may defeat signed estimates, and it does not determine the unmarked cold pair law or the total noncommon covariance.
