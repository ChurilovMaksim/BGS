# Actual compact nonlinear cot-generator comparison along both physical and Haar flows

This uses the exact nonisotropic semigroup/leakage theorem d01c8e, the absolute fresh Gaussian comparison1254bc83, and the actual native broad aperture relative QE. It proves an averaged comparison of the FULL singular cot generators for smooth compact tests of finitely many local trace resolvent fields, along both auxiliary evolved laws. It is not yet a martingale uniqueness theorem or semigroup equality for instantaneous broad ports, and not initial spectral stationarity.

## 1. Fresh physical marked real Poisson moments on compact unmarked events

At each actual U_t (either Haar-direction or fixed physical broad-Gaussian-direction cot flow from the literal native U), the maintained relative aperture stability gives, for L=(logN)^c0, R_N=(logN)^(c0/10),

    β_N²=E_(Θ,U_t)||Π_R(P/a−I)Π_R||HS² ≤ (logN)^(-c1)

for some fixed c1>0, uniformly fixed bounded cot times, using a=log^-o(1), η≤log^-c0, and the leakage tradeoffs in84def7de/d01c8e. Let P_z=(1−|z|²)(I−zU_t)^-* (I−zU_t)^-1 be the positive matrix Poisson kernel at a fixed microscopic height/offset, and let Ω be any unmarked event with tr_N P_z bounded by a fixed K (for each of the finitely many coordinates). For fresh unnormalized x∼CN(0,P/(aN)), normalized v=x/||x||, write Y=Re H_v(z)=v*P_z v. Then for EVERY fixed integer p≥1,

    sup_N E_(Ω,Θ,U_t,v) Y^p <∞,                             (1)

with constants depending p,K,height and actual rate margin.

Proof: split raw x into micro projected Poisson contribution and its positive far spectral complement (no offdiag between projections as P_z is a function of U_t). A circular Gaussian positive quadratic form of covariance C has p-th moment ≤p![Tr(CA)]^p for A≥0, by diagonalizing C^1/2 A C^1/2 and expanding independent exponentials. On the good covariance event ||Π(P/a−I)Π||op≤1, Tr(C ΠP_zΠ)≤2 tr_N P_z≤2K. The bad covariance event has probability ≤β_N²; there the crude conditional moment bound is C_p(K/a)^p, so its contribution vanishes since β_N is inverse-log power while a^-p is sub-log-power. For the raw positive far contribution, its conditional mean M_tail≤C K/a on Ω; exact origin averaging uniformly in U_t and fixed Tr C=1 gives E M_tail=O(1/R_N) by integrable Poisson tail. Therefore its p-th moment on Ω is ≤C_p (K/a)^(p−1) O(1/R_N)=o(1). This proves raw moments. For normalized v, on ||x||²≥1/2 multiply by at most 2^p; on complement Y≤C_s N and the actual Gaussian lower-tail probability exp(−c aN) (fresh direction) defeats N^p. Haar fresh directions obey (1) directly via their Gaussian/Dirichlet moments and bounded trace Poisson, or the same argument with P=I. These moments are only on the indicated unmarked compact events; no count UI outside is asserted.

## 2. Exact rank-one resolvent jump and singular phase tails

Write H_v(z)=<v,(I+zU)(I−zU)^−1v>=Y+iZ and D_v(z)=N^-1<v,zU(I−zU)^−2 v>. The actual normalized trace field m_z=N^-1 Tr[zU(I−zU)^−1] changes under V=(I+(u−1)vv*)U, u=e^{iφ}, by determinant lemma differentiation:

    Δ m_z = (u−1) D_v / (1−(u−1)(H_v−1)/2)
          = 2i D_v / (a_c−i H_v),   a_c=cot(φ/2).           (2)

Here a_c is cot coordinate, not aperture area a. The cot measure is Lebesgue da_c. Exact spectral diagonal bound gives |D_v|≤|z|/[N(1−|z|²)] Y≤C_s Y. Hence |Δ m_z|≤C_s uniformly for ALL v, spectrum and phase (denominator magnitude ≥Y>0). The global uniform bound is important for compact test support below.

For normalized v, H_v has positive real part, H_v(0)=1, and its fractional moments over independent uniform origin are uniformly bounded by C_p for 0<p<1 (principal analytic H^p mean value, 1254bc83 §1). Thus absolute |H_v| is tight with a uniform algebraic tail, even without any unmarked good event.

For the quadratic jump remainder of a C² bounded-Hessian field test, use

    ∫_(|a_c|>A)|Δ m_z|² da_c ≤ C Y²/A   when |H_v|≤A/2,
    ∫_R |Δ m_z|² da_c ≤ C Y            always.

The first follows from |a_c+Im H_v|≥|a_c|/2; the second integrates the exact Lorentzian denominator, using |D_v|≤C Y. On Ω, (1) with p=2 and fractional tail of H give the averaged small-phase quadratic remainder o_A(1), uniformly N,t and both fresh direction laws. No invalid integration of a standalone unweighted old covariance over infinite cot measure is involved.

For the linear PV tail the exact symmetric pair integral is

    PV ∫_(|a_c|>A) Δ m_z da_c
       = 2i D_v [log(A+iH_v)−log(A−iH_v)],                  (3)

where branches follow from the half-line a_c>A to infinity (their principal arguments are in the consistent upper/lower half planes because Y>0). If |H_v|≤A/2, magnitude ≤C Y |H_v|/A. Split further at |H_v|≤sqrt A; the low part costs O(EY/sqrt A), the remaining part costs E[Y 1_{|H_v|>sqrt A}], small by (1) and the uniform fractional tail. On |H_v|>A/2, the log difference is bounded by C+log^+|H_v|+log^+(1/Y), since max |A±iH|≤3|H| and min≥Y. Multiply by Y. The Y log^+(1/Y) term is bounded by 1/e and multiplied by a vanishing tail probability. For Y log^+|H_v| use Cauchy with uniform E_Ω Y² and the uniform vanishing second-log tail of H from its fractional moment. Thus the LINEAR PV tail is also o_A(1) averaged on Ω, for either fresh direction law along either evolved process. This avoids requiring a separate weak-(1,1) theorem or subtracting a potentially divergent unpaired first-order term.

## 3. Fresh physical/Haar comparison of H_v and D_v

The full absolute Herglotz coordinate comparison of1254bc83 applies along both evolved laws by84def7de/d01c8e and their actual rates, using the growing micro band and evolved diagonal QE. The normalized derivative coordinate D_v admits the same comparison, more simply: its normalized matrix kernel zU(I−zU)^−2/N is bounded in absolute value by C_s P_z and has integrable unfolded tail. The local Gaussian coupling on growing Π_R handles its op norm after scaling by N, and far mean absolute tail O(1/R) follows positivity and exact uniform origin expectation of the trace-one fresh covariance. Normalization x→v changes this derivative comparison by o(1) in L1: for every fixed unnormalized x, the absolute quadratic kernel is dominated by C_s x*P_z x whose origin mean is C_s||x||², hence norm normalization error bounded by C E| ||x||²−1 |. The same argument applies to real marked Poisson field. Therefore for a finite set of coordinates, H_v and D_v can be coupled to their Haar-port versions with difference→0 in probability, averaged along both actual evolved laws and common origin. All fresh conditional distributions are the proper physical or Haar directions at the same state; no previously used port is treated as independent.

## 4. Full nonlinear generator comparison for C² compact field tests

Let F∈C_c²(R^{2d}) be a fixed real/complex smooth compact test of d normalized local resolvent fields m=(m_z1,...,m_zd), represented by their real and imaginary components. Because every rank-one jump satisfies |Δ m_zj|≤C_j by (2), there is a fixed enlarged compact Ω_F of unmarked field coordinates such that both F(m) and F(m+Δm) vanish, as do derivatives at m, whenever m lies outside Ω_F. Thus the generator integrand is exactly zero outside Ω_F for every direction/phase. On Ω_F the unmarked normalized Poisson traces are bounded since tr_N P_z=1+2 Re m_z. No global moment bound on unmarked counts is needed here.

Split cot integral into |a_c|≤A and symmetric tail |a_c|>A. The latter is the linear Taylor term ∇F(m)·Δm plus a quadratic remainder bounded by C_F Σ|Δm_j|². Their averaged tails tend uniformly to zero by §2 on Ω_F for either fresh law along either evolved flow.

For fixed A, the finite cot interval functional

    G_A(m,H,D)=∫_(−A)^A [F(m+Δm(a_c;H,D))−F(m)] da_c

is bounded and continuous on the closed constraint set Re H_j=Y_j≥0, |D_j|≤C_jY_j, with Δ defined zero at Y=0 except its arbitrary single resonant denominator point a_c=−Im H_j. Indeed along converging tuples, if Y_j>0 the jump is continuous at all a; if Y_j→0, then D_j→0 and Δ→0 for every a except the single limiting resonance. Dominated convergence on the finite interval (uniform jump/F bounds) proves continuity also at Y_j=0. Thus the fresh physical/Haar coupling of §3, tightness of H,D and compact m on Ω_F imply vanishing expected difference of G_A at the same unmarked current matrix. Outside Ω_F both zero exactly. Then A→∞ using the uniform tails yields

    sup_(t in fixed compact interval) E_(Θ,U_t) | J_phys F(m(U_t,Θ))−J_Haar F(m(U_t,Θ)) | →0,

where U_t may follow EITHER of the two actual auxiliary evolutions from the literal native starting matrix. The absolute value here is after computing each conditional generator; it is bounded by coupling expectation and separate tail estimates, so no artificial cancellation between different states is used. Bounded multipliers of the common unmarked state/origin may be included. This is a genuine nonlinear signed-generator approximation for smooth compact local test functions, not merely a linear matrix moment or fixed-phase comparison.

To deduce full local semigroup equality one still needs tightness/martingale-problem uniqueness for the limiting field state or an appropriate Duhamel approximation of evolved test functions; convergence of generators on this cylinder class alone is not that theorem. Most importantly, equality of physical and Haar auxiliary cot evolutions would not prove invariance of the actual fixed native INITIAL point process. Same-used-port inverse correlations and the exceptional scalar law remain outside this result. No J2 or BGS universality follows.
