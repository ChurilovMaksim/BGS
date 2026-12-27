# Historical proof repair: direct paired effective-scale calculus for arbitrarily slow diverging product

**Placement:** append to tracked `native_relative_tensor_double_near_pair_rescaled_escape.md` (TRACE1263) as the direct compact-symbol no-alias replacement of §2, and cite this replacement from TRACE1272 §2. It supplies the operator-norm calculus used for *summed positive output operators*, not merely the reciprocal-swap comparison for a single shell. The source referred to `native_relative_tensor_both_near_effective_scale_escape.md` is absent in this checkout. The previously tracked §2 estimate imposed βN≥N^δ to absorb a crude CN times large-Fourier-tail estimate; that estimate alone cannot establish the arbitrary slow product case. The following is an exact localization of the historical paired commutator proof that removes that loss.

## Definitions and claims

Use the actual ordinary centered Weyl coordinates of TRACE1263, (w,u)=(v1+v2,v1) mod N, scales r, β, η=r/N, L=rβ, X=(W,A)=(w/L,u/r), θ periodic, B=b/β of period 1/β. Assume L→∞, 0<β≤β0 with β0 sufficiently small, r≤cN with fixed sufficiently small c depending on the fixed normalized symbol support below; r≥L and βN≥L/c. Neither N nor βN is assumed polynomially bounded in L. The actual two-layer kick is exp(iτL Ĥ) on the finite ordinary basis, with exact local combined symbol

 H=Σ_k e(kθ)[ C_k(X)+ A_k(X)(e(βkB)−1)/β ],

 A_k=2i g_k η^-1 sin(πη[k,A]), C_k=2iπ g_k[k,W]∫_0^1 cos(πη[k,−A+tβW])dt.

The elementary generator shifts are exactly p=(k,0) and p=(k,βk) in the effective Fourier coordinate, their ordinary label shifts (k,0),(k,k). This follows from the sine formula and skewness [k,k]=0 as in TRACE1263. For any fixed compact normalized X,B support and smooth θ-periodic s, let s̃_q(X)=s̃_{l,ζ}(X), q=(l,ζ), ζ=βj, denote its Fourier series/transform coefficients BEFORE the β² factor. For bounded families of such compact symbols, fixed X derivatives and first (or any fixed number of) continuous ζ derivative satisfy

 sup_X |∂_X^α ∂_ζ^γ s̃_q(X)| ≤ C_{α,γ,M}(1+|l|+|ζ|)^(-M),

by B-compactness and integration by parts. In particular β²Σ_{l,j}(1+|l|+|βj|)^(-d)≤C_d uniformly β∈(0,β0], for d>4, with tail |q|≥L c0 bounded by C_{d,K}L^-K on increasing d. All seminorm constants here depend on finitely many compact-symbol derivatives, so if each derivative is bounded by a fixed power of a parameter \mathfrak r, the constants are bounded by fixed powers of \mathfrak r. The claim is the direct compact-symbol fixed-time Egorov and AW comparisons in ordinary op norm, with errors O(L^-2) and O(L^-1/2), independent of N other than the stated small-chart constraints. The same proof allows the polynomial derivative losses used by TRACE1272.

## 1. Localize the quantization, not the generator

Choose a fixed smooth real cutoff χ on normalized X-space, equal to 1 on a fixed open neighborhood of the support of s, of its finitely many transported symbols throughout the fixed kick-time interval, and of their derivatives (enlarge one common compact support by a fixed positive distance d0). Require χ to have compact support in a still larger fixed X box. Take c,β0 sufficiently small that this larger box, under u=r A,w=L W, gives |u|∞, |w|∞ and |w-u|∞<N/10. Leave a fixed positive physical fraction of N of spare margin for all finite generator shifts. The χ choice is fixed throughout the Duhamel interval and chosen before N. For the true finite basis with centered start v=(w,u), let

  Op^χ(s) e_v = Σ_{l,j} β² s̃_{l,βj}(X+q/(2L)) χ(X) χ(X+q/L) e_{v+(l,j)}.

In this formula X is the normalized coordinate of the actual centered v; the two χ factors are evaluated on the *ordinary unwrapped* start and finish. The output e_{v+(l,j)} is the finite residue basis. Any nonzero summand has both ordinary labels in the central box (also v2=w-u); it therefore never wraps in any physical chord coordinate, and the ordinary product is exactly the native product convention. Equivalently its midpoint coefficient is

  t_q(Y)=χ(Y−q/(2L)) χ(Y+q/(2L)) s̃_q(Y).

Only the quantization is so localized, never the unitary or generator; generator commutators will be computed with the full actual generator.

Each elementary weighted residue permutation on the finite Hilbert space has norm equal to its maximal coefficient magnitude, hence the norm of the difference between this and the originally defined Op(s) (with any unit alias signs on tails) is bounded by the corresponding sum of coefficient sup norms. If either cutoff is not 1 while s̃_q(Y)≠0, distance from Y to complement of {χ=1}≥d0, so |q|≥2d0 L. The same is true for a shift whose ordinary lift would wrap: when |q|<2d0 L the endpoints are inside the central box (shrink d0 if needed). Therefore

  ||Op^χ(s)−Op(s)||≤ C_M β² Σ_{|q|≥ c0 L}(1+|q|)^(-M)=O_K(L^-K)

for every fixed K after taking M larger. This also absorbs possible residue duplicate Fourier shifts because the bound is on the sum of all ordinary shifts. The symbol family t_q has uniformly bounded X derivatives and ζ-derivatives with arbitrarily high decay in q; derivatives of χ arguments in ζ cost 1/L, not 1/β, while X derivatives cost fixed constants. The differences t_q−s̃_q and their fixed derivatives satisfy the same uniform estimates and are supported in |q|≥c0 L (possibly decrease c0 to allow bounded p shifts). The support of t in midpoint lies in the original compact support. These properties remain true if the coefficients are shifted by bounded p/2L in X or bounded βk in ζ, using the spare margins and sufficiently large L.

## 2. Exact commutator on the centralized support and grouped divided difference

Compute the actual full commutator with Op^χ(s). In either composition order a nonzero Op^χ term has two ordinary endpoints central; a neighboring native generator shift is bounded, so the third/intermediate endpoint is also central and all corresponding v1,v2 centered lifts are ordinary. Thus every nonzero summand in the exact commutator admits the ordinary midpoint product formula with no seam alias signs. Conversely the formula using t_q vanishes when those endpoints are outside the central box except for this fixed one-shift extension; choose χ support as above so all are still within the native central chart. This argument also handles a centered residue at the seam in the *other* product order: if the neighboring native shift lands in the central box, the original residue must itself be central for N large. The comparison involves no contribution from a global generator norm CN. The central shift index of any term is an actual ordinary difference of two central endpoint labels, so distinct represented shifts do not alias (sums over q may simply be kept as ordinary shifts and bounded by their coefficient-sup sums).

For generator harmonic with amplitude D(X) and effective frequency p (|p|≤C for bounded k), its commutator contribution at final midpoint Y before common β² is exactly

 i L [ D(Y+q/(2L)) t_q(Y−p/(2L)) − D(Y−q/(2L)) t_q(Y+p/(2L)) ].

The leading term is i(q·∂D t_q−p·∂t_q D). The odd Taylor residual R_D(p,l,ζ,Y), by the integral third-order remainder, is bounded together with its first derivatives in p and continuous ζ by

  |R_D|+|∂_p R_D|+|∂_ζ R_D| ≤ C_M L^-2 (1+|q|)^(-M).

Proof of this estimate: apply Taylor in the common plus/minus interpolation parameter. Third derivatives distribute over D and t, contracted with three vectors p or q, followed by the factor L^-2. Uniform derivatives of A_k,C_k grow at most polynomially on X with fixed exponent, because their exact sine/integral formulas have divided differences in η and compact k. In a nonzero interpolation term t_q or its derivatives are in the fixed compact midpoint support enlarged by bounded p/L; D is evaluated at distance at most |q|/L, so its derivatives grow at most polynomial in 1+|q|. Differentiation in p or continuous ζ either differentiates these polynomial contraction factors, the X arguments at cost 1/L, or the rapidly decreasing t coefficient (including cutoff derivatives at 1/L). Increase the fixed Fourier seminorm order M to absorb all polynomial factors. Hence all constants uniform in β,η,N; positive required L large. All terms may be regarded formally over real ordinary shifts for estimates; at actual integer l,j the finite shift matrices are exact on their nonzero central supports as just proved.

For C_k the residual is summed directly. For A_k divided pair, group at the same ordinary output Fourier index (l+k,ζ+β k), and **same final midpoint** Y:

 (β²/β) [ R_A((k,βk),l,ζ,Y) − R_A((k,0),l,ζ+βk,Y) ].

The mean value theorem over bounded p change and ζ change O(β) gives β² C_M L^-2(1+|q|)^(-M). This includes endpoint cutoff derivatives because they were incorporated into t_q before Taylor. There is no discontinuous cutoff in frequency or boundary-dependent phase. Sum coefficient sup norms with β²; all residual op norms O(L^-2). The same grouping applies to the leading bracket computed with t_q versus s̃_q: use t_q−s̃_q and its derivatives, which vanish for |q|<c0L; their leading expressions and first p,ζ derivatives are bounded by C_M(1+|q|)^(-M), with no L^-2 required, still supported |q|≥c0L after bounded shift. Mean value over O(β) again cancels the 1/β. Their weighted shift sum is O_K(L^-K) for any fixed K. The resulting ordinary leading series for s is exactly the actual rescaled Poisson bracket from (1) in TRACE1263, with the same state-vs-pullback sign. The bracket has compact X,B support and controlled seminorms (combined H smooth there). Applying the endpoint quantization to it changes its ordinary midpoint series by another O_K(L^-K), by §1. We conclude the exact finite commutator estimate

 || i[L Ĥ, Op^χ(s)] − Op^χ(leading bracket for generator division convention) || ≤ C_s L^-2.

The physical U*Obs U convention uses minus this bracket, as in the established original proof. **No large-alias estimate is multiplied by N or 1/β at any step**: the operator is centralized *before* taking the exact paired commutator; the error in its leading bracket is grouped before summing. We never differentiate a sharp spatial or spectral projection.

## 3. Duhamel and AW comparison, including growing seminorms

Flow of the true combined smooth rescaled H on the compact supports is uniformly smooth, as in TRACE1263 (local ODE continuation over fixed tiny τ). Take transported compact symbols s_t=s∘actual rescaled flow, use the same χ equal one on an enlarged common X support and fixed chart. Differentiate Op^χ(s_t) by linearity, integrate exact unitary Duhamel with the above commutator residual; this gives

 ||T_K* Op^χ(s) T_K − Op^χ(s∘C_{η,β})|| ≤ C_s L^-2.

Uniform O_K(L^-K) equivalence to original ordinary midpoint symbol quantization at the two endpoints transfers this result there. This is valid in both orientations, and for any sufficiently small fixed maximal η,β, not solely sequences tending to zero, by choosing compact support guards for those parameters. It uses the full physical exact kick throughout. If needed, choose fixed upper small constants depending on the compact supports; the macro center or macro relative regions use their separately proved one-scale/physical calculus.

The direct Gaussian AW proof of TRACE1263 does not require βN polynomial in N: ordinary-vs-discrete coefficient alias tails O_M((βN)^-M) are ≤C_M L^-M because βN=L/η≥L/c. They are NOT multiplied by the generator norm in this AW comparison. Gaussian widths σ_w=√L, σ_u=r/√L, mean scaled deviations L^-1/2, overlaps cost C(|l|+|βj|)/√L. Sum β² weighted Fourier bounds. Normalized Gaussian tails outside central chart cost O(exp(-c N²/σ_u²)+exp(-c N²/σ_w²))≤O(exp(-c'L)), using normalized tail sums and Cauchy–Schwarz, not dimension factor. Thus ||AW(s)−Op(s)||≤C_s L^-1/2 with arbitrary slowly growing L, and the same for Op^χ by §1. Diagonal q(W) AW comparison remains Gaussian convolution, no aliases/generator.

For growing symbol families with compact supports fixed and derivatives bounded by powers of \mathfrak r, the entire proof uses a finite list of derivatives/Fourier moments chosen before scaling; constants therefore polynomial in \mathfrak r. In detail, choose a fixed sufficiently high decay order (e.g. >10 plus the finite polynomial degree in the Taylor terms, and high enough for the tail target L^-3). Endpoint cutoff, its derivative, integral Taylor and mean-value estimates add only finitely many orders. Thus L^-2 and L^-1/2 errors are multiplied by at most \mathfrak r^{C_*} with one fixed exponent, and choosing small γ_* with γ_* C_*<1/4 gives required O(L^-1/4) loss error for R≤L^γ_* exactly as in TRACE1272. Fixed compact sets are not enlarged by growing R; narrower output cutoffs have only polynomial derivative cost. Positivity of the **original** AW output symbols and exact operator comparison is preserved; endpoint quantization is auxiliary and need not itself be positive. Consequently sums of localized AW losses at different scales are compared as in TRACE1276 without any common change of orientation or output swap. This completes the missing uniform no-alias input for the historical slow L argument. No new full canonical estimate is obtained.

## Scope and downstream consequence

The original polynomial cases of TRACE1278/1279/1282, and TRACE1283 Parts I–II direct fixed block gap, already had safe βN≥N^δ for their both-near shells (r_H≤N^(1−σ), β≥N^e/r_H, or reference r=N^.53 and β≥cr/N so βN≥cN^.53). They do not depend on this repair. The extra *polylogarithmic* count in TRACE1279 §4 and *arbitrarily slow supercritical alternate proof* in TRACE1283 Part III do need no-alias uniformity; this repair provides the exact missing compact-symbol estimate, conditional only on the same literal finite generator and compact rescaled symbol flow already verified in TRACE1263 (no separate untracked analytic source). TRACE1273 constant annulus estimates at slowly growing scales and later radial sum assertions invoking 1272 also benefit. The stronger polynomial total micro norm theorem TRACE1282 and direct fixed-band theorem TRACE1283 prove actual full micro renewal TRACE1284 independently of the two optional slow-scale statements; registry direct descendants 1281, 1284, 1338, 1341, 1344, 1350 need not fail on this missing proof alone. No full original canonical problem is asserted by any of these results.
