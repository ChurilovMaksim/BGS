# Up to the physical free-duration range: positive coefficient bulk and exact full W6 tagged compensation for every fixed a<1/3

**Candidate strengthening** of b0da3544. The all-tag suppressed actual original W6 response already only needs D=o(N/d) for its exact localized binomial transforms. Its original plus-only positivity had used a relative Gaussian angular estimate requiring D≪sqrt(N/d). Here recover actual positive plus-only subtotal throughout the physical polynomial range D₊ ≍ N^a for every fixed 0<a<1/3, by a genuinely positive central coefficient bulk of the exact analytic fine H₊, exact monotone binomial products, and the hook coefficient formula for near-zero numerator rows. Other proofs (physical open-flight geometry, matched spectators, finite triangle, tag suppression) unchanged. This is a true stronger selected original W6 signed compensation with evaluated finite −8/3 residual; no unconditional BGS.

## 1. Physical scale and precise gamma inputs retained

There is no physical aperture/attenuation in this ORIGINAL unmarked finite W6 coefficient library. Thus use the original return-free packing c3cdd88a/1403c484 with hard chart core and collar width Δ=R/sqrt N (R=loglog N), T=C log R sufficient to forbid cut slides (polynomial R minimum proper gaps). Its packing retains ≥N/R^C chart centers in same Markov macro rectangle, so every fixed a<1/3 permits total D=D₊ ≍ N^a plus a fixed dimension-ratio tag group, all d_i≥ceil(N^(2/3)/4), k≤K=A Dtot=o(N^{1/3}). Thus no unnecessary stronger enlarged Gaussian aperture packing restriction from the induced setting. All exact literal connector densities and common spectator R L_N of b0da3544 §§1–2 retained; source transfer error exp(−c sqrt N+O(Klog N)) remains absolute o(1). Same k=2 validity, intrinsic selected excess profiles, arbitrary σ,τ. The exact coefficient multiplier T, principal c=T[B], cutoff C=N^-1 T[F], exact q difference, and actual finite light shifts O(Dtot+logN) are precisely b0da3544 §2. Use its rigorous analytic taper localization for q~N, and for j/N=v bounded below by a fixed positive δ, since w_Q,w_J≍N/d≫D. Tag suppression b0da3544 §4 needs only such fixed v threshold (small j Cauchy disk) and therefore already holds for every a<1/3: its combined subtotal is −8/3+o(1).

What remains here is to prove zero-tag actual completed triangle positive exp(cD) at these larger dimensions, where coefficient replacement or merely relative angular kernel approximation is insufficient.

## 2. Positive fine H coefficient bulk: deterministic analytic saddle

Let H=H₊ with exact actual chart product; log H/D→h_p(z)=−pz−log(1−pz) uniformly on a fixed disk radius >3 and H analytic zero-free there, real positive on real interval. It follows coefficients h_n in H(z)=Σ_{n≥0}h_n z^n are real. Use any fixed compact positive radial interval U⊂(0,2] and slightly larger interval U' strictly inside this disk. Define
    μ_D(u)=u (log H)'(u),  σ_D²(u)=u μ_D'(u).
Uniform complex convergence and Cauchy derivatives give μ_D(u)/D→u h_p'(u)>0 and σ_D²(u)/D→u[u h_p'(u)]'>0 on U'. All higher fixed log derivatives O(D). In addition
    Re[h_p(r e^{iθ})−h_p(r)] = Σ_{ℓ≥2}(pr)^ℓ/ℓ (cos ℓθ−1) <0
for θ∈[−π,π] outside zero; the degrees 2 and 3 alone ensure strictness. Uniform strict gap away from zero on compact r∈U'. Near zero, Taylor angular expansion using positive σ_D² and uniform third derivative gives real part of log ratio ≤−cD θ², and away from zero asymptotic uniform convergence gives ≤−cD. In particular max_{|z|=r}|H(z)|=H(r) on these radii for large D.

Choose ε>0 small uniformly on U so that for all integers n with |n−μ_D(u)|≤ε D, there is unique r∈U' with μ_D(r)=n, by monotonicity and variance lower bound. Exact Cauchy coefficient integral at r has stationary linear phase cancellation:
    h_n = H(r) r^-n (1/2π)∫ e^[log H(r e^{iθ})−log H(r)−inθ] dθ.
On scale θ=x/sqrt D its exponent equals −σ_D²(r) θ²/2+O(D|θ|³), and the previous real-part bounds dominate integrably. Thus uniformly these integers
    h_n = H(r) r^-n /sqrt(2π σ_D²(r)) ·(1+o(1)) >0.             (1)
This is an actual positivity of the central coefficient bulk of the fine physical H, not a positivity assumption on arbitrary coefficients or on quantum paths. The integral is real by conjugate symmetry, and the asymptotic uniform positive leading factor proves strict sign.

For off-bulk n≥μ_D(u)+εD use Cauchy radius u e^s with small fixed s>0; sup at real positive radius and Taylor
    log H(u e^s)−log H(u) ≤ s μ_D(u)+C D s².
Choose s proportional small ε; sum geometric over high n. For low n≤μ_D(u)−εD use u e^-s. Hence
    Σ_(|n−μ_D(u)|>εD) |h_n|u^n ≤ C H(u)e^-cD.                  (2)
In particular central bulk (1) has positive mass H(u)(1+O(e^-cD)), and all central n∼D. Choose A in K sufficiently large to include this bulk with a uniform margin, as well as Cauchy tail needs.

## 3. Exact q-binomial product preserves this positive bulk and radial monotonicity

For q∼N, u=q/N∈U, let
    P(q)=Σ_(n≤K) h_n u^n f_{q,0}(n),
    f_{q,0}(n)=∏_(a=0)^(n−1)(q−dn+a)/q                 (physical support).
All n≤K=o(q/d), so support interior. Uniform lower f≥exp(−C K²/(q/d))=exp(−o(D)), upper f≤1. The positive bulk (1) and off-mass (2) show uniformly
    P(q)>0,   log P(q)/D→h_p(q/N), 
    Σ_(n≤K)|h_n|u^n f_{q,0}(n)=P(q)(1+O(e^-cD+o(D))).         (3)
This works even if D≫sqrt(q/d); exact multiplier costs subleading exponent D²/(q/d)=o(D), and cannot change the bulk sign.

For q≤m∼N in the positive radial interval, compare exact weights
    u^n f_{q,0}(n) = N^-n ∏_(a=0)^(n−1)(q−dn+a).
For bulk at m, n≥cD, each ratio to q=m is ≤1−(m−q)/m, so ≤exp(−cD(m−q)/N) product. Off-bulk absolute mass at m is e^-cD H(m/N), negligible against P(m) by (3). Thus uniformly
    P(q) ≤ C P(m)[e^-cD(m−q)/N+e^-c0D+o(D)].                  (4)
For q≥m−N/D (also allowing O(D) light displacement), all positive bulk weights lose at most a fixed constant factor, and off error remains negligible, so P(q)≥c P(m). More generally if |q−q'|≤C(D+log N), exact product ratios at every n≤K differ from 1 by O(D(D+logN)/N)=o(1). Applying (3) at q converts this absolute-weight comparison into P(q')=(1+o(1))P(q), uniformly q∼N. Also if q'≤q with q'∼N, product monotonicity and (3) imply P(q')≤(1+o(1))P(q). These exact sign/monotonicity statements do not rely on positivity of the Fourier interpolation kernel.

Let E(v)=1/H(−v), analytic with zero first coefficient in its log. Uniform log bound O(D|v|²) for sufficiently small |v|, since Z1=0. Write e_j=[v^j]E(v). Cauchy at radius 2v for real v>0 sufficiently small gives Σ_j |e_j|v^j≤2 exp(CD v²), and at radius D^-1/2 gives
    Σ_(j≥1)|e_j|v^j=O(D v²) for 0≤v≤D^-γ, any fixed 1/2<γ<1. (5)
For the latter use e_1=0, bounded E on that radius, and v/r→0. All j-binomial multipliers are in [0,1] even when support is clipped. Therefore on v≤v_cut=D^-γ, T_j E=1+o(1) uniformly including j=0. On v≤δ small fixed, its absolute coefficient majorant stays ≤2exp(CD v²). This argument does not invoke j gamma interpolation when v shrinks.

## 4. Principal direct rows and cutoff hook rows near small v

Take t=m/N∈[5/4,7/4], u=q/N=t−v−a0/N in fully-direct rows (light a_i within cutoff). On v≤v_cut, exact bivariate transform c=T_{q,j}^{0,1}[H(u)E(v)−1] factorizes as
    c(q,j)=P(q)(1+o(1))−1+O(e^-cD),                           (6)
because replacing the common total-degree K truncation by separate rectangular truncations costs analytic Cauchy tail e^-cD (fixed A large and all row arguments inside common disk). Thus these rows are genuinely positive. For j≤N/D, (3)–(4) give P(q)≥cP(m) and N/D→∞ rows, so their normalized positive sum ≥cP(m)/D. For v_cut<v≤δ, by (4) and (5)
    |c(q,j)| ≤ C P(m)[e^-cDv+e^-c0D+o(D)] e^{C Dv²}+O(1).
Choose fixed δ small to make Cv²≤c v/2 and Cδ²<c0/4. Since Dv_cut→∞, the entire normalized remaining small-v direct row sum is exponentially negligible relative P(m)/D. Light shift a0≥0 only strengthens radial loss; for every such retained light shift the small-v main sum differs from the unshifted main by relative o(1), by exact q product comparison after (4). Large upper cutoff changes occur at v≈.5, not here.

Control the cutoff rows F=(1+Euler)S via exact hook coefficient formula, not a possibly large relative gamma approximation. For n=l−1,m'=r, standard hook generating identity gives
    [u^n v^{m'}] F = (n+m'+1) Σ_(i=0)^(m') (-1)^i h_(n+1+i) e_(m'−i).
This follows also directly by multiplying the formal hook S series by u+v=H(u)E(v)−1. For Q∼N and n+i+1≤K, compare f_{Q,1}(n) u^n to f_{Q,0}(n+i+1)u^(n+i+1): their ratio ≤C^{i+1} uniformly, since u in compact positive interval, f_{Q,1}(n)/f_{Q,0}(n)≤1+O(K/Q), and the gamma log derivative from (5) of b0da3544 is O(K/(Q/d)+1/Q) uniformly real 0≤n≤K (by derivative of local log expansion or direct gamma digamma difference). Thus shifting n by i+1 costs at most exp(o(i+1)), even when D≫sqrt(Q/d). The extra coefficient n+m'+1≤K. Sum absolute weights by h-index n'=n+1+i and e-index m'−i, and use (3); for v≤δ with Cδ<1/2 the factor Σ_i(Cv)^i is bounded. Hence exact
    |T_{Q,J}^{1,1} F| ≤ C D P(Q)e^{C Dv²},
    |T_{Q,J}^{1,1} ∂_u F| ≤ C D² P(Q)e^{C Dv²}.                (7)
For the derivative shift the h-index is n+2+i instead and an extra n≤K appears; same product argument. Degree truncation retained throughout. For Q=q−d or q−2d the monotone comparison P(Q)≤(1+o(1))P(q) applies, q∼N and Q∼N. By exact cutoff row/Pascal identities (3),(4) of b0da3544, the FULL-direct paired rectangle response d² C(q,j)−(d−1)² C(q−1,j) is bounded by
    C [dD/N + d²D²/N²] P(q)e^{C Dv²}.
This is o(P(q)) on v≤v_cut and negligible after summing the remaining small-v rows by the decay argument following (6). Thus it is negligible relative the small-v positive principal sum, even for D≫sqrt(N/d). No omission of the paired d,d−1 cancellation.

## 5. All other rows are exponentially lower

For fixed v≥δ and q∼N, the two-variable gamma kernels (b0da3544 §3) with w_Q,w_J≍N/d ≫D give upper bounds
    |T R_H(u,v)| ≤ R_H(u,v) exp(O(D²/(N/d))+o(D)),
    |T F|+|T ∂F| ≤ R_H(u,v) exp(o(D)).
Polynomial D derivatives absorbed. Indeed along angular arcs log ratio difference ≤C D(|θ|+|φ|); Gaussian kernel absolute integral bounds exp(CD²/min(w_Q,w_J)) times constants, and outer angular tails exp(−c min w+CD) negligible. F and ∂F have only polynomial D prefactors on local angular patches, denominator u+v separated; globally analytic exp(CD) envelope; same tails. Here D²/w=o(D), no relative accuracy required. Real exponents follow uniform fine law.

For remaining direct v≥δ, the real Hratio exponent h_p(t−v)−h_p(−v) is strictly below h_p(t), uniform fixed δ and t band. For complete reflected rows v≥δ, u=t−1+v+o(1), v≤1/2+o(1); real exponent max ≤h_p(t−1/2)−h_p(−1/2), strictly lower than h_p(t). For reflected rows v<δ, (3),(5),(7) bound by exp(D[h_p(t−1+δ)+Cδ²+o(1)]); choose δ even smaller so this is strictly less than h_p(t) uniformly. For partial/cutoff/seam rows j/N=.5+O(d/N+Σa_i/N), same smaller reflected endpoint exponent applies on BOTH branches. Polynomial factors from all finite derivative weights N², all rows/clocks, and light shift counts do not affect fixed rate margin since D=N^a≫log N. The full actual finite reflection, including equality seam and light parity, is included in these estimates, not discarded at leading order by assumption.

Consequently normalized plus-only principal small-v sum dominates all other responses uniformly light shifts. It is ≥c P(m)/D with P(m)=exp(D[h_p(t)+o(1)]), positive. Exact q comparison makes its dependence on light shifts relative o(1); averaging signed coefficients of L_N with bounded absolute sum and total 1 preserves it, tail already negligible. This proves W₊≥exp(c D) for the actual canonical fully completed W6 library at every fixed 0<a<1/3. The physical transfer absolute errors remain exp(−c sqrt N+O(Klog N)), and the analytic tail beyond K exp(−cD), as before.

Combine with exact tagged suppression and constant finite response in §1: the disjoint nonzero-tag actual completed excess profiles satisfy
    W_≥1tag = −W₊ − 8/3 + o(1),    W₊≥exp(c N^a),    any fixed 0<a<1/3.

This reaches every fixed polynomial exponent below the source-count ceiling N/d, using actual literal W6 geometry and exact matched spectators. It is still not the full unmarked signed residual: arbitrary unrelated orbit pairs, shorter/noncommon flights, and unrestricted global profile count are unaddressed. The mechanism is deterministic analytic sign compensation on a large recoverable selected family.
