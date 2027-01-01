# Two-thirds for all-offset fragmented W6 flights, with an exponential true positive overlap on the other side

Extend Part II of `native_once_counted_all_relative_half_clock_w6_flights.md`, SHA256 `3118802564198a70706fd2ba69d72d3d7f65db22db6356b0fd708cdaae256abd`. Use the same literal fixed coupling, \(N=41^n\), canonical integer clocks and actual \(\beta_x\overline{\beta_y}\), exact centered zero-carry relative metric, and maximal cyclic runs of at least \(u\) consecutive edges. For offset \(a\), \(D_u(x-L^a y)\) counts total dates in *all* its long runs; they need not be adjacent. Call the offset heavy at fraction \(\theta\) if \(D_u\ge\theta m\). The signed theorem below is for the original zero pin without an extra phase-dependent or base-root probe.

**Upper.** Write \(h_0=\log(3+2\sqrt2)\) and \(\varepsilon_*<3\cdot10^{-8}\) for the actual uniform error on the periodic unstable exponent of the original map. If
\[
              \theta>\frac23\left(1+\varepsilon_*/h_0\right),        \tag{1}
\]
take sufficiently large fixed \(K_\theta\), \(u\ge K_\theta\log(3N)\). The absolute native mass of distinct-primitive pairs with **at least two distinct heavy relative offsets**, counted even with their number of ordered offset pairs, is \(O_\theta(e^{-c_\theta m})\). Consequently the full once-counted unweighted signed sector with *some* heavy offset, or any uniformly bounded function of all heavy-offset run records vanishing on the empty record, satisfies the same exponential signed conclusion as Part II of the companion, including all-reroot nonradical restriction. This improves the generic three-quarters counting threshold by using the compatibility of folded displacements.

**Positive obstruction.** Put \(f=-\tfrac12\log J^u F\), \(P=P_F(f)>0\), and \(P_4=P_F(4f)<0\). Then
\[
                \theta_* =\frac{4P}{4P-P_4}\quad\text{satisfies}\quad
                         2/3\le\theta_*<1.                            \tag{2}
\]
For every fixed \(\theta<\theta_*\), and \(K\log(3N)\le u=o(m)\), on all sufficiently large **even** band clocks there are genuine distinct-primitive, all-reroot-nonradical pairs simultaneously heavy at offsets \(0\) and \(m/2\) with **unscaled absolute** total weight at least \(e^{c_\theta m}\). In particular no argument that discards all multi-offset terms by an absolute estimate can extend this cancellation method below two-thirds. This is a lower bound on the positive overlap, not on its signed value, not a phase-averaged argument, and not a failure of unfiltered BGS. We do not equate exact thresholds on the small interval between (1) and (2).

## 1. Count a compatible folded fibre

Use the winding quotient \(P_g:G_m\to G_g\) in the companion §3, with \(g=\gcd(a-b,m)\) and \(q=m/g\ge2\). For a specified long-run schedule with \(D\) dates in \(k\le m/u\) runs, put \(R=m-D\). The unrestricted bare root count is \(C^k\lambda^{R+Ck}\) as established there. For each fixed \(q\), uniformly for every target \(t\in G_g\), the stronger conditional count is
\[
  \#\{v\text{ obeying the schedule}:P_gv=t\}
        \le C_q^{k+1}\lambda^{(1-1/q)R+C_q(k+1)}.                  \tag{3}
\]
To see this take a fixed small tolerance \(\Delta\) below the bare expansivity constant. Trim a fixed number \(c_q\) of dates from both ends of each clean interval until all the remaining points are within \(\Delta/(10q)\) of zero; the hyperbolic centered-endpoint calculation is uniform and costs at most \(2c_q k\) dates. Working forward with \(S\) only reindexes the same cyclic intervals. Fold the clock into \(q\) consecutive strands of length \(g\). At folded date \(j\), the points of the strands are \(S^{j+ig}v\), \(0\le i<q\), with sum the **known** point \(S^j t\) modulo \(\mathbb Z^2\). Mark those strands not fixed to the small box there as free, and write \(r_j\) for their number. Then \(R'=\sum_j r_j\le R+2c_q k\). On any folded time interval where the free-strand set is constant, and \(r_j>0\), omit one predetermined free strand and encode the remaining \(r_j-1\) free strands by ordinary bare dynamical spanning words. At a date with no free strands encode nothing. Given the encoded words, two roots have mutual distance less than \(\Delta/(3q)\) in the coordinates of the encoded strands (choose the fixed covering resolution accordingly) and of the fixed strands, by their common small box. Since the strand sums agree, the distance on the **omitted** strand is at most the sum of those \(q-1\) distances, by the torus group triangle inequality. Hence all \(m\) dates of the two bare roots are within \(\Delta\), so they coincide by periodicity and expansivity.

The folded free-strand set changes only where an original trimmed interval begins or ends modulo \(g\), or at the boundary of the folded chart. There are at most \(2k+1\) such linear time blocks, and at most \(q\) separate encoded strand segments per block. For each segment of duration \(d\) the fixed bare Markov covering costs at most \(C_q\lambda^d\) choices by fixed padding and entropy \(h_0\). The total encoded duration is exactly
\[
         R'-\#\{j:r_j>0\}\le R'(1-1/q).
\]
This proves (3) with all collars, endpoints and switching entropy charged. It does not claim that a single thin winding strip describes a fragmented schedule.

Let \(V_\theta\) be the displacement library of all nonzero heavy records. Sum (3) over possible schedules, allowing the elementary \(m^{2k}\) choices for each order. In combination with the unrestricted count this yields
\[
 \begin{split}
 |V_\theta|&\le\exp[(1-\theta)h_0m+O(m\log(2m)/u)],\\
 \sup_t|V_\theta\cap P_g^{-1}(t)|&\le
     \exp[(1-1/q)(1-\theta)h_0m+O_q(m\log(2m)/u)]                  \tag{4}
 \end{split}
\]
for each fixed \(q\). In counting the two qualifying offsets first choose \(v_a\in V_\theta\), then \(v_b\) in its compatible \(P_g\)-fibre, and finally at most \(C\lambda^g\) possible \(y\); \(x\) is determined. For \(q=2,3\), divide the resulting exponential rate by \(\lambda^m\) as in the actual modulus cap of the companion. Its exponent per clock is at most
\[
             h_0[1-(2-1/q)\theta]+\varepsilon_*+O(1/K_\theta).
\]
The worse of these is \(q=2\). For \(q\ge4\) use the simpler two unrestricted counts instead of the conditional bound: the exponent is at most \(h_0[1-2\theta+1/4]+\varepsilon_*+O(1/K_\theta)\), strictly smaller than zero already near two-thirds. Taking \(K_\theta\) large absorbs all polynomial time choices and gives the negative margin claimed in (1). Part I/II's signed single-offset estimate, primitive subtraction and all-reroot radical control now apply unchanged. In the radical upper bound only one heavy library is present, \(\mathrm{poly}(m)|V_\theta|N^2\lambda^{m/2}\); at this threshold its absolute exponent is negative. Thus the original once-counted full joint pin, not a target-conditional value, is covered.

## 2. A true four-strand positive configuration

The pressure identity \(P_F(2f)=0\) and convexity give
\[
 0=P_F(2f)\le(2/3)P_F(f)+(1/3)P_F(4f),
\]
hence \(P_4\ge-2P\). Also \(P_4<0\) by the uniform instability bound on Birkhoff sums of \(2f\) and the pressure-zero normalization. This proves (2). For \(\theta<\theta_*\), fix \(t\) strictly between \(\max(\theta,3/5)\) and \(\theta_*\), so
\[
                   4P(1-t)+P_4 t>0.                                \tag{5}
\]
At \(m=2g\), choose \(d=\lceil tg\rceil+O(1)\) and a common vertex \(v\) of the finite mixing bare Markov code. Form four length-\(g\) symbolic segments, each built from **the same freely chosen loop** \(B:v\to v\) of length \(d\), followed by an independently chosen loop \(F_i:v\to v\) of length \(g-d\), \(i=1,2,3,4\). Concatenate the first two segments periodically for the first orbit \(x\), the last two periodically for \(y\). All four roots see the common code on the interior of \(B\), as well as on both half-clock copies in each orbit. By continuity of the code with exponential collars, after discarding a fixed number of dates at the two ends of each copy the four actual **bare** positions stay mutually within a box small enough that their successive pair-difference lifts have no lattice jump. There are at least \(2d-O(1)\ge\theta m\) clean edges shared at **each** of offsets \(0,g\); each of the two constituent intervals has length \(d-O(1)\ge u\). If the two intervals join through a boundary this only increases the counted coverage. This is a genuine orbit construction, not independent samples of phases.

By bounded distortion for the original physical Hölder potential lifted to the code, the true symbolic two-root half-density for this catalog is bounded below by the product of the four independent \(f\)-loop sums and the **one** common \(4f\)-loop sum. There are a fixed number of junctions; changing each reference extension has bounded total potential error per segment. The finite mixing Ruelle loop bounds give
\[
              C^{-1}\exp[4P(g-d)+P_4d].                             \tag{6}
\]
There is no quadruple overcount from reusing \(B\): at fixed rooted symbolic coordinates the four words and common prefix are recovered. Bounded fibres of the product coding cost a fixed factor. The uniform native W6 modulus comparison on the band transfers (6) to positive \(|\beta_x\beta_y|\), including whatever proper roots may initially have been represented.

Here are explicit checks that primitive and geometric exclusions do not consume (6). From TRACE1888 §A, the total positive half-weight of all proper roots on one shore is \(O(1)\). With such an \(x\) fixed, both \(d-O(1)\)-date common intervals on \(y\) shadow prescribed pieces of that true \(x\)-orbit. On each trimmed interval the true \(f\)-sum on \(y\) differs from its reference sum by \(O(1)\), by the two-ended hyperbolic lift and Hölder continuity. Uniform unstable expansion gives \(S_j f\le C-j(\log5)/2\) on any native segment: the strong cone multiplier is at least 5 in an adapted frame and changing the endpoint frame costs only a constant. The remaining two gaps have full \(f\)-partition upper bound \(C e^{2P(g-d)+O(1)}\), via the genuine small-resolution spanning-word estimate and expansivity from the companion. Thus the positive imprimitive-x contribution is at most \(C\exp[2P(g-d)-d\log5]\). The same holds for imprimitive \(y\) by symmetry of this catalog. Since \(P\le h_0-\tfrac12\log5\) by the same uniform expansion bound, at \(d/g>3/5\) the exponent is negative: \(2(2/5)(h_0-\tfrac12\log5)-(3/5)\log5=(4/5)h_0-\log5<0\). For primitive same-geometric pairs the **entire** positive product mass is \(m\sum|\beta_x|^2=O(m)\), whereas (6) grows exponentially by (5). For different geometries the excluded any-reroot radical mass is at most \(C m^2N^2e^{-c_\tau m/\log(2N)}\) by the actual termwise positive TRACE1958 (5). These losses leave an exponential lower as claimed, without assuming the independent free words happen to be primitive or unique on the boundary of a Markov partition.

**Meaning of the front.** The obstruction says why forcing another application of the same absolute overlap count cannot treat the full no-common residual. It does not prohibit a signed treatment of those large overlapping sectors. The earlier coordinate-basis majority-union results `cca6356b`, `ebcff772` do have signed folded mechanisms in their own coordinate-word model; their absolute overlap threshold is instructive, but their symbols are not the present primitive geometric W6 labels. The actual folded fibre counting and true pressure witness above address this distinction. Neither the unweighted logarithmic all-offset union nor the fixed-pin BGS/Sine₂ law is evaluated.
