# Fifth connected split contributions at the CUE null marker have the same negative sign as order four

**Result (Haar reference only).** Refine the exact all-order CUE companion identity 8ed02ad8. At macroscopic central marker parameters p/N→t=87/50=1.74, a/N,b/N→a0=b0=87/200=.435, the connected order-five coefficient of the logarithmic neutral Haar determinant ratio, after multiplication by N³, has a strictly **negative** limit, just as the order-four null coefficient. Thus the compensating positive net in the exact CUE Ward identity necessarily comes from orders at least SIX at this marker (and on a small neighborhood by continuity), not merely one extra trace split. This is an explicit reference dynamic of signed connected orders; it is not an actual toral trace estimate or weak Sine₂ inference.

## 1. Exact fifth coefficient as small/large split, with all factorials

Write κ_k^(N) for Haar trace cumulants, as the exact ordered nonempty block formula of Soshnikov Entropy 25 (2023), Lemma1 Eq26, https://www.mdpi.com/1099-4300/25/5/725 , derived in a3a64950. The connected marker ratio log expansion has upper marker factor ∏(1−T^{d_i}) and lower ∏(1−S^{e_j}), balanced total p. For strict interior marker exponents 0<a,b<p, no orders <4. Order 5 consists of (three positive, two negative traces) or vice versa. For three positive frequencies with total p and selecting marker a, a proper subset of the three has sum a, either a singleton leaving long part p−a split into two, or a size-two subset splitting a itself with unsplit long p−a. Their marker signs are − or +, respectively. On the lower two-frequency shore the marker choice b has sign −. In cumulant expansion 1/(3!2!), the 2 ordered lower splits (including repeated case via subset multiplicity) cancel 2!, and on upper shore choose a distinguished subset of size 1 or 2 in 3 ways, leaving factor 3/3!=1/2. Sum over the two ordered positive split durations. This is exact even when some durations coincide or several distinct subsets have same sum, since each marker subset is counted with its own sign.

Consequently the 3-positive/2-negative order5 coefficient at marker (p,a,b) is exactly

    C5^+ = 1/[2 b(p−b)] · [
      − Σ_(i=1)^(a−1) κ5(i,a−i,p−a,−b,−(p−b)) /[i(a−i)(p−a)]
      + Σ_(j=1)^(p−a−1) κ5(a,j,p−a−j,−b,−(p−b)) /[a j(p−a−j)] ]. (1)

The 2-positive/3-negative term is the same with a,b swapped (real Haar cumulants under conjugate reversal), and C5 is their sum. The minus/plus signs in (1) are marker subset signs, not a phase assumption. Take integer p,a,b in the indicated macro limit with a=b permitted; the repeated small vs long frequencies remain distinct since t=4a0. This derivation is general at strict interior markers.

## 2. Continuum scaling of the exact ordered-partition cumulant

For scaled frequencies v_i=n_i/N, neutral total, the exact trace range formula gives κ5^(N)(n_1,…,n_5)/N equal to the piecewise-linear function

    K(v)=Σ_(m=1)^5 (−1)^(m−1)/m
            Σ_(ordered nonempty blocks C_1,…,C_m)
          (1−max_t s_t+min_t s_t)_+,
    s_t=Σ_{j≤t} Σ_{i∈C_j}v_i, s_0=0.

There are exactly Σ_m m! S(5,m)=541 ordered partitions. This finite function is globally Lipschitz (uniform finite sum of max/min affine functions). It vanishes when a split frequency is zero, since an exact higher joint cumulant with the constant P_0=N is zero; equivalently the ordered partition formula has that property by cancellation. Therefore along either split x∈[0,l], |K|≤C min(x,l−x), uniformly also for nearby t,a,b. The integrands K/[x(l−x)] are bounded uniformly at endpoints (not only integrable); Riemann sums in (1) converge after scaling by N³. Precisely at the central parameters put A=a0=87/200, t=4A, L=t−A=261/200, and

    K_short(x)=K(x,A−x,L,−A,−L), 0≤x≤A,
    K_long(x)=K(A,x,L−x,−A,−L), 0≤x≤L.
    I_short=∫_0^A K_short(x)/[x(A−x)] dx,
    I_long =∫_0^L K_long(x)/[x(L−x)] dx.

Then N³ C5^+→(−I_short/L+I_long/A)/(2 A L). The other shore identical at a=b. Uniform Lipschitz endpoint bound and compact interior continuity also give continuity of the limiting coefficient in nearby t,a,b (scale split variable to unit interval). No exchanging an infinite connected sum with this Riemann limit; order 5 fixed.

## 3. Exact piecewise-affine evaluation and strict sign

At these rational central parameters the exact finite ordered-partition sum gives the tables

    K_short(x) = −x                     for 0≤x≤13/100,
                 −13/100                for 13/100≤x≤61/200,
                 x−87/200              for 61/200≤x≤87/200;

    K_long(x) = −x                     for 0≤x≤61/200,
                x−61/100              for 61/200≤x≤113/200,
                −9/200                for 113/200≤x≤37/50,
                139/200−x             for 37/50≤x≤1,
                x−261/200             for 1≤x≤261/200.

For reproducible exact finite proof of the tables, enumerate all subset-sum affine functions S_I(x)=α_I+β_I x (32 subsets of the five labeled frequencies). Every partial sum in every ordered block partition is such a function; all possible slope changes of the trace range expression occur at S_I−S_J∈{−1,0,1}. Collect the rational solutions within the split interval plus endpoints; on each resulting open cell max/min order and sign of 1−range fixed, so the exact cumulant is affine. Evaluate the 541-term formula at the two rational trisection points of that cell, recover its affine intercept/slope, then merge adjacent identical affine pieces. The independent exact finite script `verify_CUE_fifth_connected_split_companion.py` performs precisely these rational operations and checks the displayed tables (not approximate sample fitting). Thus the table is a finite exhaustive exact calculation of the ordered-partition expression. Continuity supplies all boundary values.

In particular both split functions are nonpositive. From short table, −K_short≤min(x,A−x), hence |I_short|≤2 log 2<7/5 (elementary log2<.7). From long table's first and last pieces, each gives integral magnitude log(L/(L−61/200))=log(261/200), because L−61/200=1. Other pieces nonpositive, so |I_long|≥2 log(261/200). The elementary log(1+y)≥y/(1+y) yields

    3|I_long| ≥6 log(261/200) ≥ 6·61/261 =122/87 >7/5>|I_short|.

Since L=3A, this implies −I_short/L+I_long/A=(|I_short|−3|I_long|)/L<0. Both shore order5 limits are equal and strictly negative. Numerical evaluation only for scale: I_short≈−1.219774497, I_long≈−.806655236; full N³ C5≈−1.62009380, while order4 limit −(2A+1−t)/(A² L²)≈−.403407358. Sign proof uses only the exact tables and rational/log inequalities. By continuity strict negativity also holds on some fixed neighborhood of these macro parameters.

By exact Haar log support 8ed02ad8, the COMPLETE connected sum at each such marker is zero. Since order≤3 absent and order4 and order5 both negative on the neighborhood at large N, the total connected orders ≥6 must supply their positive opposite, not just compensate order4. No assertion that a particular sixth or higher order suffices; indeed exact small-N all-order controls already show many orders of both signs. The natural ideal matrix benchmark thereby requires nontrivial higher connected compensation. For the actual fixed U_N, scalar-origin cumulants have different structure, and none of these Haar limits is inferred from weak Sine₂ or current native estimates.
