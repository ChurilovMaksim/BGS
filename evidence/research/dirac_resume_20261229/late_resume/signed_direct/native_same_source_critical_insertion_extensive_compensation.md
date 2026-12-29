# Extensive positive same-source fixed-point insertion sector and its necessary actual signed compensation

Keep the literal native odd tower N=41^n, zero characteristic, fixed nonzero tau, exact W6 primitive monodromies and canonical tent w. Use the actual fixed point p, aperture B, forbidden-run box U, eligible rooted primitive source sets X_d, critical integer r=ceil(log N/log lambda_p)+b, and true injective fixed-point insertion construction of the independently audited adjacent-clock theorem `native_critical_log_insertion_adjacent_clock_coherent_sector.md` (final source SHA256 a0113d252261f41ed33f9d22d7d21a1647e2a57b1ea777c5f24b2ce6c347042d). Here use only its **same insertion duration r**: d=m-r on every interior canonical clock with m,m+1 in I_N; excluding the last clock has no effect on the scale. Its fixed b is retained, no new limit or parameter averaging.

For each true geometric primitive source eta of period d, consider its eligible rooted visits x in X_d, so every such visit determines the unique actual geometric primitive target gamma_r(x) of period m by one-copy insertion. For each rooted visit use the oriented physical product-chart rectangle action correction

  Delta_r(x)= ± integral_{u/lambda_p^r}^{u} integral_0^s q_p(v,t) dt dv,

with the true fixed connection orientation. Partition the circle into K=8 half-open equal arcs I_j=[j/K,(j+1)/K), j=0,...,K-1, and give x the deterministic physical bin j when N Delta_r(x) mod1 belongs to I_j. This uses only the actual local area at a source visit; do not choose bins by the sampled signs of actual full trace sums. The same source eta, insertion duration, and fixed point are required on both shores. Select every ordered pair of distinct eligible visits x,y on the same geometric eta, in the same bin, and take their actual distinct period-m geometric targets, with every m-fold root choice on each shore.

Define the actual complete signed contribution of this specific selected physical pair set by

  P_N=N^-2 sum_{m,m+1 in I_N} w(m/N) m²
           sum_eta sum_j sum_{x!=y in eta,j} beta_{gamma_r(x)} overline{beta_{gamma_r(y)}}.    (1)

**Theorem.** There are fixed constants 0<c<C such that for all large N,

  c N <= P_N <= C N.                                                     (2)

P_N is real, positive, and each summand after pairing its transpose has positive real part; the bound is on the signed subtotal, not on its unsigned path mass. Write A_N^{other} for the canonical complete actual signed different-geometric-primitive contribution **outside precisely this selected family** (all repeat laps and all omitted clocks retained in the complement). Then

  A_N^{other} = -P_N + O(N/log N),   A_N^{other}/P_N -> -1.              (3)

In particular the omitted true distinct-geometric pairs necessarily cancel this extensive one-copy physical contribution to relative o(1). The canonical signed complement J2 from TRACE2279 is the sum of these two actual pieces up to o(1), so leading cancellation alone gives no value for it at order one. No synthetic spectrum, auxiliary independent phase, inferred positivity for the complement, or conclusion J2 -> -4/3 is used.

## 1. Exact geometry, action calibration and pointwise sign

We inherit from the specified adjacent-clock insertion theorem its already proved positive rooted source estimate

  c_B <= sum_{x in X_d} rho_d(x) <= C_B,   rho_d(x)=Lambda_{d,x}^-1,       (4)

uniformly in the band; its proof removes nonprimitive/bad self-tracks and all r-runs in U, with the latter removed mass O(d lambda_p^-r) made smaller than |B|/4 by the fixed b. Its exact geometric target injection is essential: different eligible rooted visits, even roots on the **same geometric source**, give different geometric primitive targets gamma_r(x). In particular all selected cross-products in (1) are between different geometric primitives; there is no hidden multiplicity of the source visit, no double count across source orbits or bins, and precisely m² root choices per ordered target pair. Different physical m are counted in their own clock. Each source is primitive of period d, so it has exactly d rooted points and rho_d is constant along its orbit. All pairs use the full actual beta, not a phase-averaged coefficient.

For the proof of the phase condition, keep the calibrated single-source action identity of that theorem (4):

  A_{gamma_r(x)}=A_eta + r A_p + Delta_r(x)+O((d+r)e^-c0d) mod1 .        (5)

A_eta is independent of root, as it is the closed physical source holonomy. Recall the independently checked one-copy geometric justification: compare isolated splice and finite shadow on both source collars floor(d/2); restrict to their interior floor(d/3) using two-ended cone estimates; outside this region the tracking tails are exponentially small. The isolated leaf connectors leave exactly the local rectangular area, with the original winding phases retained. The candidate's final SHA above includes that precise one-copy collar clarification. No second source tour is hidden in (5).

The full W6 ground eigenvalue has its nonzero exact contour-ground scalar, unit phase from physical prequantum calibration and the angular ground correction described in TRACE1221 and the actual all-polynomial intensity/physical angular representative theorem (`native_true_w6_all_polynomial_intensity_measurements.md` §1). Specifically its true real angular representative I_h has fixed positive Hölder norm O(h), h=(2pi N)^-1. Summability of the two-ended tracking tails gives

  S_m I_h(gamma_r(x)) = S_d I_h(eta) + r I_h(p) + O(h),                  (6)

uniform in the band and visits. This holds equally for any two rooted visits on eta because the reference sum S_d on the whole primitive orbit is root-independent. The transverse trace remainder relative to ground is O(.175^m); for large N it cannot introduce a zero trace or a sizable phase change. The per-step scalar unit phase is common at the same clock, not freely assigned to a source. Combining (5),(6) proves that for a common unit scalar C_{eta,N,r} and some real epsilon_x tending uniformly to zero,

  beta_{gamma_r(x)} / |beta_{gamma_r(x)}|
       = C_{eta,N,r} exp(2pi i N Delta_r(x)) exp(i epsilon_x).           (7)

Here epsilon_x=O(h+N(d+r)e^-c0d+.175^m) after allowing a common orientation choice. This comparison uses the true W6 angular representative, not a classical substitute. The same adjacent-clock magnitude proof gives

  |beta_{gamma_r(x)}| asymp rho_d(eta)^(1/2) lambda_p^(-r/2)              (8)

uniformly. Indeed the Hölder unstable log along each true shadow differs from its single reference source sum plus r fixed dates by O(1), and the actual ground modulus has exp(O(m/N²)) correction. Thus if x,y are in the same bin on the same source, their phase difference in (7) is at most 2pi/K+o(1) modulo 2pi in chordal angle. With K=8 its cosine is bounded below by a fixed positive number eventually. By (8)

  c_1 rho_d(eta) lambda_p^-r <= Re(beta_x overline{beta_y})
                             <= |beta_x overline{beta_y}|
                             <= C_1 rho_d(eta) lambda_p^-r.               (9)

No random bin distribution is needed; half-open bins partition every true visit, even on a boundary. The product reference phase cancels exactly within a source and duration, so it does not matter that different source orbits have very different physical actions.

## 2. Source multiplicity gives the missing factor d

Let k_{eta,j} be the eligible visit count from the d actual rooted points of eta in bin j and v_eta=sum_j k_{eta,j}<=d. The genuine total pressure-zero primitive-root stability mass satisfies

  sum_{eta:least period d} d rho_d(eta) <= C_0                          (10)

by the actual positive stability sum (weighted periodic equidistribution; equivalently the maintained W6 ground comparison inputs). Equations (4),(10) state

  c_B <= sum_eta rho_d(eta) v_eta <= C_B,   sum_eta rho_d(eta)<=C_0/d.

Now apply Cauchy over the pairs (eta,j), with positive weights rho_d(eta):

  (sum_eta rho_d v_eta)^2
      <= (K sum_eta rho_d)(sum_eta rho_d sum_j k_{eta,j}²).

Consequently sum_eta rho_d sum_j k_{eta,j}² >= c_B² d/(K C_0). The quantity counting ordered distinct visits within bins is

  sum_eta rho_d sum_j k_{eta,j}(k_{eta,j}-1)
      = sum_eta rho_d sum_j k_{eta,j}² - sum_eta rho_d v_eta
      >= c_2 d

for all large N, and is <=d C_B since each k_{eta,j}<=d. This is the source of the additional factor d; it is not an assumption that visits are independent or that a typical orbit has a specified phase distribution. The subtraction is only the actual diagonal visits, precisely the excluded same-target case by injection.

By (9) the signed pair sum (before its m² root factor) is therefore between constants times d lambda_p^-r, for every interior m. It is exactly real by the transpose symmetry of the selected ordered pair set. The m² factor then gives a per-clock positive subtotal between constants times m² d lambda_p^-r. Since d=m-r asymp N and N lambda_p^-r is bounded above and below by fixed positive numbers, this is Theta(N²) uniformly. Finally the nonnegative canonical tent has discrete sum asymp N on the retained m. Dividing by N² proves (2). In contrast to the adjacent-clock theorem, no match of individual roots on two clocks is being used: the many distinct visits on the same genuine long source give the quadratic multiplicity.

## 3. Necessary compensation in the exact full signed complement

The complete sum for V_N is the genuine W6 all-lap expansion of |Tr U_N^m|² for each m. The equal-geometric-primitive portion, including its appropriate repetitions, has canonical sum 4+o(1) by the existing unmarked diagonal theorem (also TRACE2279). Define C_N^{all} as the signed contribution of all ordered different geometric primitive labels, with their actual m-compatible repeat laps. Then V_N=4+C_N^{all}+o(1); this is the same distinct-primitive readout J2_N up to o(1), by TRACE2279. Our family (1) is a subset of those labels using only actual primitive targets of full period m, not an alternative contribution to the diagonal. The omitted complement A_N^{other}=C_N^{all}-P_N is thus exactly the signed sum over the other physical distinct-primitive pairs. The unconditional bound V_N=O(N/log N) from TRACE113 and TRACE115/116 (`microscopic_unitary_stability_20261027.md`) gives |C_N^{all}|=O(N/log N). Therefore (3) follows with no control of individual omitted pair amplitudes. Both sides refer to once-counted symmetric sets in the real canonical expansion; there is no sign or magnitude claim for an arbitrary subfamily beyond (1).

## Relation to earlier extensive cancellation results and precise novelty

This is not the first native extensive signed-compensation theorem. `physical_native_free_time_hard_aperture_extensive_compensation.md` (free-timing three-join relinking family) already gives evaluated Theta(N) positive gates and negative compensating remainder, and even selected Theta(N log N) pieces, under a different hard aperture and timing construction. `native_odd_primitive_one_step_repeat_insertion_sector.md` (TRACE1137) uses two tours of a source and an inserted fixed-point step; its selected family has order-one unsigned mass and vanishing signed band, not the one-copy same-source positive sector here. `native_growing_short_primitive_insertion_library_shore.md` treats source shore removals for a different two-copy construction. The new mechanism is the one-copy critical logarithmic insertion, exact same-geometric-source grouping, and predetermined finite bins of the actual local rectangular connection area. Its extensive lower bound uses the elementary weighted root multiplicity identity, not a free timing integration over independent sources or a selected sign on the trace product. We do not assert disjointness relative to the earlier relinking families or additivity with their compensated pieces. This mechanism exposes real extensive cancellation but does not estimate its tiny residual. In particular it cannot yet determine the fixed-map signed complement -4/3.
