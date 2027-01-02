# All-fixed-order rank-one optical Hardy Ward and actual broad Gaussian cot-generator transfer

**Exact optical identity and unconditional native probe comparison.** This is complementary to the registered gauge-free cot-level Lévy generator (TRACE2615 chain), its one-ratio harmonic-mean character calculation, the prior density convex-production identity, the new multicycle stationary sewing, and Wick338930 actual full same-band Gaussian response. We do not assume stationarity of the fixed spectrum. New points are the all-positive-ratio Hardy scattering production, exact matched-scattering-count deletion, and comparison of the **full integrated bounded generator** for a normalized broad physical Gaussian aperture to the Haar port, using only the actual short relative QE assumptions of Wick338930. No rank loss and no count UI.

## 1. Exact optical Ward at fixed origin, all fixed positive ratios

Let U any finite unitary, v any normalized port, u=e^(i phi) and V=(I+(u-1)vv*)U. For |w|<1 let b_w=<v,wU(I-wU)^-1 v>, H_w=1+2b_w with Re H_w>0. The rank-one determinant lemma gives det(I-wV)/det(I-wU)=1-(u-1)b_w. For fixed q and an arbitrary list of strictly interior probe pairs (C_j,A_j), form the coherent ratio response

    R(u)=prod_(j<=q) [1-(u-1)b_Cj]/[1-(u-1)b_Aj],    R(1)=1.

Each pole is outside the closed unit disk, since |b_A/(1+b_A)|<1 (Re b_A> -1/2). Thus R is analytic on some neighborhood of the closed disk for each fixed source/port; possible constant factors or repeated poles cause no problem. Define the analytic scattering field

    G(u)=(R(u)-1)/(u-1), G(1)=R'(1)=sum_j(b_Aj-b_Cj).

The exact optical identity 2 Re(u-1)+|u-1|²=0 is equivalent to |u-1|²=4 sin²(phi/2) and (u-1)/|u-1|²=u/(1-u). Expanding |R|²=|1+(u-1)G|² and using the cot-level measure yields

    PV int_(0,2pi) (|R(e^(i phi))|²-1) dphi/[2 sin²(phi/2)]
          = 4pi( ||G||_(H²)^2 - Re R'(1) ).                       (1)

Here the Hardy norm is the angular mean of |G|². The quadratic term is exactly 4pi||G||²; the linear term is 4 Re PV int uG(u)/(1-u) dphi = -4pi Re G(1). To see the PV equality, for G=u^k, k>=0, subtract u/(1-u): the difference is a finite polynomial with only positive frequencies, hence mean zero. The remaining PV integral is -pi by u/(1-u)=-1/2+i cot(phi/2)/2. General analytic G is valid by subtracting G(1) first (removable pole and uniformly convergent Taylor series on a larger disk). This is at each fixed actual origin; it does not use a phase average of U.

An explicit all-order matched-scattering deletion follows. Write R(u)=sum_(k>=0) r_k u^k, absolutely convergent with all moments, sum r_k=1. The H² coefficient of G at index j is sum_(k>j) r_k, hence

    ||G||² = sum_(k,l>=0) min(k,l) r_k conjugate(r_l),
    Re R'(1) = (1/2) sum_(k,l>=0)(k+l) r_k conjugate(r_l).
    
Therefore (1) is exactly

    -2pi sum_(k,l>=0) |k-l| r_k conjugate(r_l).                    (2)

Every equal scattering-count channel k=l is killed **exactly**, at all orders, before any root or ensemble averaging. This is the optical Ward deletion, not an assumption that all channels are paired. The unequal channels have their original complex products and are not generally zero. The counts k,l here refer to powers of the single port phase u, not physical evolution clock lengths; one may not replace one by the other without a real chronology proof.

For q=1 put d=b_A/(1+b_A). Then G=(b_A-b_C)/[(1+b_A)(1-u d)] and

    ||G||² = |b_A-b_C|²/(1+2 Re b_A).
    
For arbitrary q with distinct nonzero d_Aj the rational function G admits a unique proper partial fraction representation sum_j gamma_j/(1-u d_Aj), giving the explicit positive Cauchy Gram

    ||G||² = sum_(i,j) gamma_i conjugate(gamma_j)/(1-d_Ai conjugate(d_Aj)).

Repeated poles or zero d's are handled by polynomial terms and higher-order poles or simply by continuity from the distinct case (all poles outside closed disk). A factorization alternative writes each ratio R_j=1+(u-1)g_j(u) and G=sum_(nonempty I)(u-1)^(|I|-1) prod_(j in I) g_j. Thus the product's same-port cross terms survive even after deleting equal count channels; no assertion that a norm of a single cycle equals the independent scalar product.

## 2. Positive-ratio scattering production and deterministic radial drift

Take the precise registered positive common-origin radial observable

    F0(U,Theta)=prod_j e^(-d_j) |D_U(w_Cj)/D_U(w_Aj)|²,

where w_Cj=e^(-h_j/N)e^(-i(Theta+offset_j/N)), w_Aj similarly with H_j>h_j>0, d_j=H_j-h_j, all fixed. The same proof applies to other admitted fixed ratios with the positive damping/interlacing estimates of the gauge-free cot-generator source; we keep this convention. Let t translate **all heights** h_j,H_j simultaneously. The relative change under the port pulse is F0(V,Theta)/F0(U,Theta)=|R|². Put z=cot(phi/2); the measure is dz in absolute value. Since |u-1|^-2 dphi=dz/2, the positive term in (1) equals exactly int_R |R(z)-1|² dz. Thus at every origin/port,

    J_v(F0)=F0 [ int_R |R(z)-1|² dz -4pi Re sum_j(b_Aj-b_Cj) ].    (3)

For the Haar unit port, E_v b_w=Tr B_w/N exactly. In the actual radial conventions, partial_s log |D_U(e^-s/N e^-iTheta)|²=(2/N) Re Tr B_w. Consequently

    J_N(F0;U) = 2pi (d/dt)|_0 E_Theta F0(U,Theta;t)
              + E_(Theta,v) F0 int_R |R(z)-1|² dz.               (4)

This is the all-fixed-unmarked-positive-ratio analogue of coherent drift plus nonnegative jump production. It is an exact optical stationarity *balance law*, not stationarity. It gives a new sign-resolved interpretation of the generator, while the registered two-hole harmonic mean determines its scalar signed character coefficients. For q=1, it reduces to the above connected rational term and agrees with direct scalar residue integration. For q>1 all cross ratios are retained.

Gauge removal is exact: determinant lemma also gives R(z)=prod_j (z-iH_Cj)/(z-iH_Aj). Translate the real level by Y=Im H_(reference), so R is a rational function of the centered fields Z_w=-(Im H_w-Y)+i Re H_w in the upper half-plane. The integral of |R-1|², being absolutely convergent, is translation invariant. The drift uses only real differences. Both terms therefore need no absolute Hilbert gauge.

For each normalized v, the registered interlacing relative bound |R|²<=C_q holds uniformly in all real levels, actual U and origin. Moreover |Z_w|<=C R_v where R_v is the positive marked reference Poisson density, using the fixed-height/offset kernel comparability; the unmarked analogous density Q0 satisfies F0<=exp(-c Q0). If |u|>2 max|Z_w| (now u denotes the centered **real level** only), expanding the finite product gives |R(u)-1|<=C max|Z_w|/|u|. On the complementary set use |R-1|<=C. Thus a bound on E F0 R_v² gives uniform expected production tail C/M on |u|>M, and a bound on the drift's weighted first moment. Haar has E_v R_v²<=2Q0², so both are uniformly bounded. This is the same gauge-free tail geometry as the registered cot generator, now applied separately to the nonnegative scattering term.

## 3. Broad actual Gaussian port: uniform inverse norm and positive moment estimate

Use the admitted actual physical positive AW aperture P=P_N with trace aN, op norm bounded, aN->infty, and actual relative short-time QE

    ||P_T/a-I||_(2,N)<=eta_N->0, T=O(log N),
    P_T=T^-1 sum_(t<T) U^-t P U^t.

These are precisely Wick338930's actual hypotheses (more generally suffice T=o(N), T²/(aN²)->0). Draw x complex Gaussian of covariance C=P/(aN), trace C=1, and normalize v=x/sqrt(S), S=||x||². This gives a true normalized physical rank-one reflection and its exact optical identity; do not use the unnormalized pulse coefficient u-1 as if xx* were a projection.

Let lambda=max spec C<=C0/(aN)->0. Then ES=1, Var S=Tr C²<=lambda. The positive Laplace transform satisfies

    E exp(-tS)=det(I+tC)^-1 <= (1+t lambda)^(-1/lambda), t>=0.

Indeed log(1+t x)/x decreases for x>0, and sum eigenvalues is one. Hence, for lambda<1/2,

    E S^-2 = int_0^inf t det(I+tC)^-1 dt
               <= 1/[(1-lambda)(1-2lambda)] = O(1).              (5)

This remains true for a singular aperture, and no exponentially rare bad norm is multiplied by N².

More strongly, for ANY positive semidefinite matrix B, any fixed origin, and Z=x*B x,

    E_v (v*B v)² = E[Z²/S²] <= (E Z²)(E S^-2).                  (6)

Proof by the same positive integral: tilting by exp(-tS) changes Gaussian covariance to C_t=C(I+tC)^-1 <= C, with normalization det(I+tC)^-1 (also for singular C, work on its range). The Gaussian second moment of positive quadratic B is (Tr C_t B)²+Tr(C_t B C_t B), monotone under this order. The latter follows since B^1/2 C_t B^1/2<=B^1/2 C B^1/2 and trace of a positive matrix square is monotone: for X<=Y, Tr(Y²-X²)=Tr[(Y-X)(Y+X)]>=0. Integrate with t and (5). This proves (6) even when norm and quadratic field are dependent; no incorrect independent normalization is used.

## 4. Weighted full same-band estimate and uniform optical production tail

Let b=Re[(I+w_0U)(I-w_0U)^-1]/N be the positive spectral multiplier at the reference probe. Its diagonal in the U eigenbasis consists of b_l uniformly comparable to q_l(Theta)=C/(1+(N dist(theta_l,Theta))²), with integrals O(1/N). Set Q0=Tr b, R_x=x*(N b)x. Then exact full Gaussian Wick gives

    E_x R_x² = (Tr((P/a)b))² + Tr((P/a)b(P/a)b).

The estimates from Wick338930 §5 work with the ratio damping itself instead of a fixed compact good event: let E=P/a-I, E_T=P_T/a-I. Diagonal Σ_l |E_ll|²<=N eta_N² and

    |Tr(E b)|² <= Q0 sum_l |E_ll|² b_l.
    
Because F0 Q0<=C, origin integration gives E_Theta F0 |Tr(E b)|²<=C eta_N². The base terms obey F0 Q0²<=C and F0 Tr b²<=C; the cross term is bounded by weighted Cauchy. For the connected trace, expand the two E insertions; linear terms are O(eta_N) by integrals of b_l² or weighted Cauchy. The quadratic term is bounded by sum_|E_lh|² q_l q_h. Split angular gaps at 1/(2T): on the near region the time multiplier has modulus >=1/2, so the exact QE norm and int q_l q_h<=C/N give O(eta_N²). On the far region at least one of the distances to Theta is >=1/(4T), hence q_l q_h<=C(T/N)²(q_l+q_h) and its integral <=CT²/N³. The true broad-aperture norm ||E||HS²<=CN/a yields O(T²/(aN²)). Since F0<=1, these two connected estimates hold with damping retained. Therefore

    E_(Theta,x) F0 R_x² <= C[1+eta_N+eta_N²+T²/(aN²)] <= C.

Apply (6) conditionally at Theta and use F0 determined by the unperturbed spectrum, independent of x, to obtain

    E_(Theta,v) F0 R_v² <= C.                                   (7)

This proves the same uniform expected optical production tail O(1/M) for the actual normalized broad physical Gaussian port as for Haar, with no count UI, no rank projection, and no higher polynomial moment assumption. Weighted linear drift also has uniformly integrable cutoff error E F0 R_v 1_(R_v>K)<=C/K.

## 5. Full integrated generator comparison, all fixed positive ratios

For completeness the remaining compact comparison does not interchange an unbounded derivative with a bounded local limit. Wick338930's actual full gauge-free bounded-field coupling applies to the unnormalized x, with normalized spectral fields at fixed heights/offsets. Its proof is the exact short-QE near-band Gaussian coupling plus first-moment integrable tails and common-origin count tightness (no UI). It yields comparison to isotropic Gaussian g/sqrt(N), at the same origin, against arbitrary bounded continuous functions of the finite centered-field list, retaining the actual F0 multiplier. More precisely one may couple the finite band by the common Gaussian coordinate vector as there, and extend each marginal to its remaining coordinates by its conditional Gaussian law; first-moment tails and Markov then make the full gauge-free field difference small in probability. For each fixed band, first restrict the rank by K, with bad origin probability O(L/K), and then let N grow, followed by K and band width L. Both unnormalized full centered fields are tight by their positive reference marked density, whose origin expectation is exactly one for any covariance of trace one (positive Poisson integral). Since S->1 in probability by its variance bound and the isotropic Gaussian norm also ->1, normalizing each vector changes these fields by o(1) in probability. The resulting comparison holds for normalized physical v and Haar, with all origin multipliers unchanged.

The compact-level production integrand is a bounded continuous **integrated** function of the centered fields, even if limiting poles approach the real axis. Indeed on a fixed real interval [-M,M] define

    Phi_M(Z)=int_-M^M min(C_q', |prod_j (u-Z_Cj)/(u-Z_Aj)-1|²) du

where C_q' exceeds the uniform actual interlacing bound for |R-1|². Set arbitrary clipped value at a real pole. For any convergent finite list Z (in the closed upper half-plane), the integrands converge for a.e. real u, excluding only the finitely many real denominator roots of the limiting list. Bounded convergence proves continuity of Phi_M, also when the limiting list is zero. It exactly equals the actual finite un-clipped integral on that interval for every normalized port. The field coupling and tightness, together with F0<=1, therefore imply that the two expected compact production terms differ by o_N(1) for every fixed M. The two tails are uniformly O(1/M) by (7) and the Haar estimate, so the full production terms agree up to o(1).

Similarly the drift is a finite linear combination of real marked fields bounded by C R_v. Its compact clipped comparison follows by the same bounded-field coupling, and weighted tails tend to zero uniformly by (7). Combining both terms in the exact optical Ward (3) gives the actual result

    J_N^broad(F0;U_N) - J_N^Haar(F0;U_N) -> 0                    (8)

for the FULL cot-level generator of every fixed positive ratio list. In particular the physical broad-port coherent drift has the same asymptotic mean as the deterministic radial derivative in (4), while the production is an actual nonnegative physical response. This is a new implementation at the original microscopic normalized detector scale using only the verified short-time relative QE and broad covariance, independent of the alternative short closed-design implementation in the registered generator theorem. It does NOT prove that either generator is zero.

## 6. Which exact local cancellations follow, and what remains

At operator level (I+(u-1)vv*) (I+(conjugate(u)-1)vv*)=I. Thus on any literally adjacent paired forward/backward physical branch with the SAME normalized port and identical chronology, all three nonempty insertion possibilities (first shore only, opposite only, both) cancel by the optical coefficient identity and vv* vv*=vv*. This is exact before Gaussian averaging; it cannot be applied to differently timed pulse insertions or to independent scalar traces. Equations (1)-(2) give the more general exact optical deletion of equal scattering-count Fourier channels after all contractions. The fixed-q geometric stationary sewing can reconstruct the complete Weyl contraction at such a channel, but a singled-out independent scalar projection is not a complete contraction; unequal scattering-count products in (2) remain. For multiple ratios these include products across distinct denominator poles, as the Cauchy Gram makes explicit. No replacement of those products by their mean or opposite orientation is allowed.

The first nontrivial unmatched condition is already q=1: stationarity after averaging requires the marked positive return |b_A-b_C|²/(1+2 Re b_A) to balance the coherent radial drift, not vanish. At a fixed origin with b_A,b_C real and b_C>b_A (e.g. a scalar unitary at its eigenphase, with h<H), R'(1)<0 and (1) is strictly positive. This refutes a termwise local optical cancellation at every origin, even when the exact rank-one and unitary identities hold. Such an example does not address the averaged native BGS target.

The new actual broad transfer (8) and exact all-q Ward isolate the generic unmatched signed optical balance with no local count UI or escaped gauge. Proving that balance for the actual frozen dynamics (or an equivalent native fixed-order signed character estimate) remains the fundamental missing input; neither the full geometric stationary sewing calculus, the Gaussian permutation identity, nor optical unitarity alone evaluates it. No J2 or weak Sine2 conclusion is made.
