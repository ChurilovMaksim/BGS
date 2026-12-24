# Actual cross-tower primitive action compatibility: integer charge resonances, pointwise triple relation and growing-level Haar power coupling

**Stable claim:** BGS-TRACE-1227

**Independently audited scoped theorem.** Fixed literal nonlinear cat, tau=10^-80, base N=41^n, one common actual geometric primitive period d~N in the canonical compact band (same orbit, not new orbit at each dimension). At tower dimensions N_j=41^j N the winding-corrected principal action of each orbit is dimension-independent, so its phases at these levels are genuinely coupled, not independent. We derive:
1. exact all-integer-charge transport bound for the mixed normalized sector phase products across any finite set of tower levels, with charge K=sum_j k_j 41^j; nonzero charges exponentially small under half-pressure absolute orbit law for fixed k_j, and controlled explicitly for varying charges;
2. at zero charge K=0, the deterministic subprincipal resonance mean and L² mismatch, including quantitative variance coefficient, and an actual **uniform pointwise triple-level phase relation** with charges (41,−1682,41) canceling both principal and first subprincipal action;
3. after deterministic phase centering at each level, the joint phases of the same actual orbit across a number J_N of levels growing linearly with period d couple in expected sup distance to the single Haar power curve (Z,Z^41,...,Z^(41^J_N)), not independent Haar coordinates, for J_N log41 <= (P/2−epsilon)d. This avoids any assumption on base-41 normality or averaging dimensions.

All these concern actual geometric orbit sector phases and the specified positive half-pressure root law, not eigenphase statistics, independence of different orbits, or a full unmarked trace bound at m~N. The bound for a single nonzero charge still has the raw trace-cap scale N, and normalized weak mixed laws by themselves cannot resolve exponentially small first Fourier moments. The exact cross-dimension native action relation is a genuine additional constraint absent in independent rephase comparisons. No priority claim.

Inputs: TRACE625 exact real-h Wiener logarithm factorization W5–W6 and all-character auxiliary integer-dimension comb cap; TRACE802 classical action angular discrepancy (including half-pressure), subprincipal variance and fourth moment; exact winding half-sign in W6; half-pressure periodic partition bound from TRACE632 C4. We preserve common scalar phase normalization explicitly.

## 1. Common geometric coefficients and actual tower phases

For actual bare root labels G_d=Fix(L^d), structural conjugacy identifies actual physical periodic roots. Fix d in a compact positive d/N band (canonical 5/4..7/4 admissible). For all integer dimensions M>=N, the exact plane sector coefficient has established form
    b_(M,d)(x)=c_(M,d) lambda^(-d/2) e(M S_d(x)) exp B_(M,d)(x), |c|=1,      (1)
where e(s)=exp(2pi i s), S_d is the **same dimension-independent winding-corrected** principal action (includes integer-K winding half-sign), and B_(M,d) is the real-Planck Wiener logarithm (rank-one scalar and complete transverse correction absorbed). At odd M=N_j=41^j N these are the actual finite matrix geometric coefficients up to the known common unit scalar; all statements below remove that scalar and c_(M,d). Exact previous Wiener bounds:
    a_0 real,  ||B_(M,d)−S_d^sum a_0||_A <= C(d/M+.22^d),                 (2)
where S_d^sum denotes d-date Birkhoff sum (not the action S_d), and for any integer M>=1 the plane character cap
    sup_(chi in G_d^) |Σ_(x in G_d) chi(x) b_(M,d)(x)| <= M.             (3)
This cap includes even auxiliary M without asserting physical finite midpoint identification there. The coefficient nonvanishing for M>=N follows from exact log (1).

Define delta_j(x)=Im B_(N_j,d)(x), and normalized unit phase
    xi_j(x) = b_(N_j,d)(x)/(c_(N_j,d)|b_(N_j,d)(x)|)
            = e(N_j S_d(x)) exp(i delta_j(x)).
This removes only common unit phases; raw geometric phase products are recovered by multiplying the corresponding constants. Half-pressure probability at the base dimension
    nu_(N,d)(x)= |b_(N,d)(x)| / Z_(N,d),
    Z_(N,d)=exp(Pd)(1+O(N^-1)+O(exp(-c d)))
on all rooted labels, with P=P_L(−phi/2)>0. On primitive roots the renormalized law differs in total variation O(exp(−Pd)) because proper-repeat absolute mass O(1) from full inverse-stability sum and higher repeats. Results below apply to either, with stated trivial exponentially small correction to normalized bounds. Also the reference weights r_d=lambda^(-d/2)exp(S_d^sum a_0)=exp(−S_d^sum phi/2) differ relatively from |b_(M,d)| by O(d/M²+exp(−c d)) for M>=N, by real-h modulus expansion. This gives simultaneous weights across tower to O(1/N) in base normalized law, but the same root x, not independent samples, throughout.

The exact real-h scalar first phase jet b is real Hölder on the bare label torus (TRACE802/TRACE599); with h_M=(2pi M)^−1,
    delta_j=h_(N_j) S_d^sum b + E_j,
    ||E_j||_infty <= C(d/N_j²+exp(−c d)).                      (4)
This is pointwise uniform M>=N: per-edge log expansion i h_M b plus O(h_M²), transverse log O(exp(-c d)). In particular the angle convention is e(2pi M action) but delta_j in radians, so h includes 2pi. No h expansion at growing imaginary parameter.

## 2. Exact nonzero integer charge cap across tower

Take any finite set of nonnegative j and integer k_j, positive or negative. Put
    K=Σ_j k_j 41^j ∈ Z,   L=Σ_j k_j 41^-j ∈ Q.
For any bare Wiener mark J, if K≠0, the mixed moment numerator for nu_(N,d) is
    |b_(N,d)| J prod_j xi_j^(k_j)
       = lambda^(-d/2) e(K N S_d) J
                         exp(Re B_(N,d)+i Σ_j k_j delta_j).
For K>0 compare exactly to b_(K N,d) divided by its common c. The multiplying Wiener factor is
    J exp(Re B_(N,d) − B_(K N,d) + i Σ_j k_j delta_j).
For K<0 use conjugate of b_(|K|N,d) divided by conjugate common c, with −overline{B_(|K|N,d)} in multiplier. Negative character signs do not affect the cap (3), since conjugating maps characters to characters. The real zero-h reference in (2) cancels in both cases; ||delta_j||_A<=C(d/N_j+.22^d) by its imaginary-part norm contraction. Hence exact coefficient bound by (3) and Wiener algebra exponential:
   | E_nu [ J prod xi_j^(k_j)] |
     <= C |K| N e^(-Pd)
          exp{ C[d/N+.22^d+ Σ_j |k_j|(d/(41^j N)+.22^d)] } ||J||_A .     (5)
For primitive-restricted law subtract imprimitive mass ≤C||J||_infty/Z and renormalize; absorbed since |K| N>=N. This is uniform over finite tower sets/charge vectors with explicit dependence as written. In particular fixed charges K≠0 yield exponentially small normalized mixed moments. It is an exact transport of the entire complex monodromy logarithm, not a Taylor approximation of rapidly varying phases multiplied by high harmonic. The signed principal-charge relation depends on the ACTUAL shared S_d at all dimensions; independent rephase comparators have no such identity. Note factor |K|N at raw scale: this is no improvement of the existing unmarked |Tr U^d|<=N cap.

## 3. Zero-charge deterministic resonance and quantitative phase correlation

If K=0, the principal action cancels exactly pointwise. Let bbar=int b dmu_(1/2) under equilibrium measure of -phi/2, and use signed radian center
      B_* = d bbar/(2pi N).
From (4),
   prod_j xi_j^(k_j)
     = exp(i[B_* L + L(S_d^sum b−d bbar)/(2pi N)+ Σ k_j E_j]).        (6)
The established pressure/variance theorem for this real Hölder b under normalized periodic half-weight law gives mean S_d^sum b=d bbar+O(1), variance d sigma_b²+O(1), fourth centered moment O(d²), sigma_b²=P''(-phi/2+z b)|_(z=0). In particular ||S_d^sum b−d bbar||_L²<=C sqrt d, uniformly. Using actual base weight rather than real r_d changes expectation of this squared centered variable by relative O(1/N) (pointwise relative weights), hence bound unchanged; its variance remains d sigma_b²+O(1) (mean shift O(sqrt d/N) by Cauchy). Primitive deletion exp-small likewise. This is exactly TRACE802 pressure input; no new CLT assumption. Thus Lipschitz complex exponential in (6) gives
   ||prod xi_j^(k_j)−exp(i B_* L)||_L²(nu)
       <= C[ |L| sqrt d/N
                 +Σ |k_j| (d/(41^(2j)N²)+exp(−c d))].          (7)
This bound applies to arbitrary finite charges with K=0 and explicit magnitude. For fixed charges and d~N it is O(N^-1/2); hence resonant mixed expectation is deterministic phase exp(i B_* L)+o(1), also when multiplied by bounded mark J with error bounded by ||J||_infty times (7).

For fixed charges, a more precise modulus correction follows from independent copies of the same weighted root. Write the residual radian phase epsilon(x)=L(S_d^sum b−d bbar)/(2pi N)+Σ k_j E_j(x), subtracting deterministic phase B_*L. Then variance
    Var epsilon = L² d sigma_b²/(4pi² N²)+O(N^-3/2)
by the centered variance bound and uniform O(N^-1) last term; cross is O(N^-3/2) by Cauchy. Fourth centered moment O(N^-2). Since |E exp(i epsilon)|²=E_(x,y) cos(epsilon(x)−epsilon(y)), Taylor with fourth-moment remainder gives
    |E_nu prod xi_j^(k_j)|²
         =1−L² d sigma_b²/(4pi²N²)+O(N^-3/2).              (8)
No strict positivity of sigma_b² needed. In particular take levels j=0,1,2 and k=(41,−1682,41). Both K=41−1682*41+41*1681=0 and L=41−1682/41+41/1681=0 exactly. Consequently by (4),(6) the **pointwise** relation holds for every rooted physical orbit, with no Gibbs averaging:
    xi_0^41 xi_1^(−1682) xi_2^41 = 1+O(N^-1),
uniform on compact d/N bands. This cancels both principal action and the first subprincipal phase. If working with raw coefficient phases instead, multiply the left by the explicit common scalar correction (product of the dimension-common phases to these powers). No asserted cancellation of higher Planck phase jets.

## 4. Growing number of tower levels: couple actual phases to a single Haar power curve

Let z(x)=e(N S_d(x)). The already proved TRACE802 half-pressure classical-action arc discrepancy under nu_(N,d) is delta_N<=C sqrt(N/Z_(N,d))=C sqrt(N) exp(−Pd/2), including primitive restriction. It follows directly from its exact frequency transport, and is not an assumption about normality of base-41 expansion. On the circle represented by turns in [0,1), this arc discrepancy bounds the CDF deviation from uniform by delta_N, including left endpoints. Couple z with uniform Haar variable Z using the randomized CDF interval of each atomic value (conditional on angle t choose u uniform in [F(t-),F(t)]). Then |t−u|<=delta_N almost surely, so |z−Z|<=2pi delta_N. This is a coupling under the actual positive orbit-root law, not a distribution over dimensions.

Center each tower phase by its deterministic subprincipal part:
    xi'_j = xi_j exp(−i B_* 41^-j).
By (4), for all j>=0 at once,
    xi'_j = z^(41^j) exp{i[h_N 41^-j (S_d^sum b−d bbar)+E_j]}.
Thus
    ||sup_(j>=0) |xi'_j−z^(41^j)||_L²(nu) <= C N^-1/2      (9)
since 41^-j<=1, d/N_j²<=C/N, exp tail uniform, and Birkhoff fluctuation norm <=C sqrt d. This is a same-root deterministic phase comparison; no separate root-independence across levels.

For any finite J_N,
    sup_(0<=j<=J_N)|z^(41^j)−Z^(41^j)| <= 2pi 41^J_N delta_N
pointwise by power Lipschitz. Combine with (9). If J_N grows with N such that
    J_N log41 <= (P/2−epsilon) d
for any fixed 0<epsilon<P/2, then
    E sup_(0<=j<=J_N)|xi'_j−Z^(41^j)|
             <= C N^-1/2 + C sqrt(N) exp(−epsilon d) ->0.       (10)
This gives a quantitative joint-law coupling across a LINEAR number of tower levels in period d, i.e. dimension ratios up to exponential in d, despite using the same fixed actual primitive period. Its comparison is the deterministic Haar power curve (Z,Z^41,...), not independent phase coordinates. No growth in phase-test derivatives is hidden; the power factor exactly paid via exponential base principal discrepancy, whereas the true subprincipal correction decays at higher levels. In particular for any fixed finite levels true phases after centering converge jointly to this coupled Haar law. This conclusion is about corresponding orbit sectors, not eigenvalues or unmarked traces at clocks comparable to each NEW dimension (d may be small relative to those dimensions).

## 5. Why this is a real native constraint but not the full Heisenberg estimate

The comparison of independently reassigned primitive phases can preserve all amplitude/traces-square/diagonal-matched data, exact finite determinant and even W17 numerical repeat cap, while no shared e(N_j S_d) across levels. Equations (5)–(10) use the missing exact native phase compatibility; in particular the uniform triple relation and arbitrary tower power relation are sensitive to dimension-wise independent reassignment. However weighted angular/charge-zero law convergence alone does not estimate the exponentially cancelled physical first phase sum: total half-pressure mass exp(Pd), and raw nonzero charge bound |K|N remains of trace-cap size. Even changes to tiny normalized weight sectors can change the unnormalized sum substantially. No inference of BGS, full Abel or canonical upper/lower beyond prior bounds, nor independence of distinct primitive actions from these same-orbit cross-level correlations. The next missing ingredient is to exploit exact shared action phases in DIFFERENT primitive contributions at the needed long-clock accuracy, not to assume independent powers or generic normality.


The source statement at N<d<2N is used here on a fixed compact positive d/N band: the same Wiener proof only requires the upper bound on d/N, and the classical all-period pressure and variance estimates are uniform there. This does not address d comparable to each different larger dimension.
