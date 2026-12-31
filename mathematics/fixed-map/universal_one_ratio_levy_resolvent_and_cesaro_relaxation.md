# Universal one-ratio dynamics under the microscopic cot-level Lévy flow: exact real-shift resolvent and large-time mean relaxation

**Scope.** For any finite circle spectra with a realizable stationary rooted weak limit P (including lost first intensity, nonergodic laws and vacuum), the one-ratio expectation under the finite central cot-level rank-one Lévy flow has a unique dimension-first limit at each fixed microscopic time. Its Abel and Cesàro large-time means equal the one-ratio expectation for the mixture of sine processes whose intensities have the same ergodic-component density distribution as P. There is also a dimension-uniform broad-Poisson entropy estimate along the finite flow at arbitrary times. This is an exact real radial-variable resolvent, avoiding absolute character variation or simultaneously complex probes. It is not a full point-process limiting Lévy semigroup, a pointwise large-time relaxation theorem, or the native BGS pin.

## 1. Finite central flow and scalar wedge

For finite U(N), let J_N be the central gauge-free cot-level reflection generator of 0a9649e2. We use its actual compact-group Lévy flow P^N_t. It can be constructed without an unproved infinitesimal-domain assertion: truncate the symmetric cot variable to [-Z,Z], obtaining the bounded generator of a compound Poisson Markov process multiplying by independent central Haar-conjugated reflectors. On every irreducible matrix coefficient its scalar decay rate tends, as Z grows, to 2π E|W| by the elementary finite Fejér calculation. Thus the truncated semigroups converge on finite linear combinations of matrix coefficients at each t, uniformly on the compact group. The algebra of such coefficients is uniformly dense in continuous functions (the coordinate entries and their conjugates separate points, are closed under products via tensor representations, and decompose into finite irreducibles). Contractivity extends the convergence, positivity, preservation of constants and composition law to all continuous functions. Continuity at t=0 follows by the same uniform approximation. This constructs a central Markov semigroup with the stated rates.

For fixed real 0<a<b let W_N(U;a,b) be the complete exact two-hole signed wedge normalized by N²k_N, as in 2eb46312 and c8d8df16. Define it for all positive real a,b by antisymmetry and zero on the diagonal, as also given by its absolutely convergent character series; write W_N(t;a,b)=P^N_t W_N(U_N;a,b). In that series a wedge term has the form E_{M,n}/N² times the difference of two exponentials. With the two real complementary frequencies p=2n/N, q=2M/N, each exponential is a product e^{-pa-qb} or e^{-qa-pb}. Both have exact flow rate

    λ(p,q) = 2π pq/(p+q),

by the finite harmonic mean. For fixed N the character series and its termwise generator converge absolutely at all strictly positive a,b (respectively after multiplication by the displayed at-most-linear rate), so all subsequent fixed-N integrations against decaying radial factors or exponentially weighted time are justified. By positivity of the original normalized ratio, the Haar term, the exact hyperbolic reciprocal prefactor and Markov positivity, for all t≥0 and all N,

    |W_N(t;a,b)| ≤ C(a^{-2}+b^{-2})                         (1)

with an absolute constant; either order of the variables and diagonal included. For fixed a,b with a≠b, the all-spectrum uniform finite J residue estimate of 856bffd2 (or c8d8df16, real margins) gives

    |∂_t W_N(t;a,b)| ≤ C_{a,b}                             (2)

by the semigroup and termwise finite character generator. No assertion of uniform derivative near a=0, b=0 is required.

## 2. Exact resolvent as only ordinary radial shifts

Fix ω>0, c=ω/(2π). Define commuting positive contractions on real radial functions by

    K_a f(a,b) = c ∫_0^∞ e^{-cs} f(a+s,b) ds,
    K_b f(a,b) = c ∫_0^∞ e^{-cs} f(a,b+s) ds.

For the product exponential e^{-pa-qb}, K_a and K_b multiply respectively by α=c/(c+p), β=c/(c+q). A direct fraction computation gives

    (α+β−2αβ)/(1−αβ)
       = c(p+q)/(c(p+q)+pq) = ω/(ω+λ(p,q)).                (3)

Hence the exact normalized time resolvent, for every fixed N, is

    ω∫_0^∞ e^{-ω t} W_N(t) dt
       = Σ_{j=0}^∞ (K_a K_b)^j (K_a+K_b−2K_a K_b) W_N(0). (4)

One way to verify (4) is to multiply the fixed-N series on each exponential by (3), summing the geometric series; the absolute character series at the starting positive real margins and multipliers in [0,1] justify this (the individual geometric summands before the wedge have nonnegative scalar multiplier). There is also a uniform, signed convergence proof directly on the real functions: (K_aK_b)^j is a shift by two independent Gamma(j,c) variables S_j,T_j, and for j≥3 the exact negative moment E S_j^{-2}=c²/((j−1)(j−2)). By (1), including the extra K_a,K_b which only increase the positive coordinates, the absolute value of the j-th real summand is bounded by

    C' c²/((j−1)(j−2)),       j≥3,                        (5)

uniform N and spectra. The first three summands are bounded by (1). Thus no total variation of the signed amplitudes or joint complex shift bound is needed. In particular (4) is a stable real formula for arbitrary realizable weak P.

## 3. Existence and uniqueness of the dimension-first scalar flow

For any U_N whose uniform-origin rooted spectra converge weakly to a stationary law P of finite mean intensity ≤1, the positive one-ratio weak-continuity result gives W_N(0;a,b)→W_P(a,b) at all positive real a,b. Here W_P is the real line positive ratio difference from unit Sine, normalized by the limiting reciprocal (a^{-2}−b^{-2})/4, with antisymmetry and diagonal 0. This includes lost first intensity. The uniform bound (1) passes to W_P. For each fixed finite j, dominated integration under the positive shifts gives convergence of that summand in (4), and (5) allows j→∞ uniformly. Thus the normalized Laplace transform of W_N(t;a,b) converges to the right of (4) with W_P as initial input.

Fix a,b. By (1),(2) the real functions of t on any fixed compact interval are uniformly bounded and Lipschitz; diagonal compactness gives time-locally-uniform subsequential limits. Every such limit has the same transform for all ω>0 by dominated time integration and (4). Uniqueness of the Laplace transform for bounded continuous functions follows, for example, by the substitution y=e^{-t}: the integer positive ω tests give all polynomial moments of the finite signed measure with density f(-log y)dy on [0,1]; polynomial density in continuous functions forces its vanishing. Therefore the full sequence converges locally uniformly in t, at each fixed a,b, to a unique scalar flow W_P(t;a,b), determined by W_P alone. Its real-shift resolvent is (4), and (1),(2) survive. This does not claim that all positive multiproduct expectations or the complete law at fixed t are determined by one-ratio data.

## 4. Exact density seam and Abel relaxation

Let Λ be the random ergodic-component density of P. Define, for a>0,

    D_P(a) = [E exp(-2aΛ)−exp(-2a)]/(4a²).

The broad one-ratio theorem, or the unweighted density seam source 49e800cb, gives

    W_P(a,b) → D_P(a) as b→∞ at fixed a;
    W_P(a,b) → −D_P(b) as a→∞ at fixed b.                  (6)

Indeed for a real fixed contrast the broad normalized ratio converges boundedly to exp(-2aΛ), by the stationary ergodic Cauchy-density averaging; the unit sine comparison tends to exp(-2a) and the limiting radial reciprocal tends to 1/(4a²). Thus R_P(a,b)=W_P(a,b)-D_P(a)+D_P(b) tends to zero if either coordinate tends to infinity with the other fixed. It is bounded by C(a^{-2}+b^{-2}).

The seam D_P(a)−D_P(b) is fixed exactly by the normalized real-shift resolvent (4): on D(a), K_b is identity, so the sum is Σ_{j≥0} K_a^j(I−K_a)D = D, telescoping since K_a^j D→0 as the Gamma shifts drift to infinity. The same applies to −D(b). Thus the Abel time mean of the centered flow is the series (4) on R_P alone. As ω→0 (c→0), its j=0 terms K_a R_P and K_b R_P tend to zero by the one-sided vanishing (6), the exponential shift tending to infinity and bounded convergence. K_aK_b R_P→0 by the joint bound and the same principle. For j=1,2 every term has at least one shift on both coordinates, and both shifts tend in probability to infinity, so its expectation tends to zero using the joint bound and domination at the fixed initial margins. For j≥3 the total absolute tail is O(c²) by (5), now on R_P. We conclude

    lim_{ω↓0} ω∫_0^∞ e^{-ωt} W_P(t;a,b) dt
       = D_P(a)−D_P(b).                                   (7)

This seam is exactly the one-ratio wedge for the same-density Sine mixture, by the prior exact scalar harmonic-mean stationarity identity and broad boundary comparison, or by applying that identity at each intensity and integrating. In particular the assertion concerns the complete scalar wedge, not individual character coefficients.

The Cesàro conclusion follows directly, without a positivity Tauberian assumption. For bounded continuous f(t)=W_P(t;a,b)−D_P(a)+D_P(b), (7) for ω=k/T gives ∫_0^∞ e^{-kx} f(Tx)dx→0 for every integer k≥1. Finite linear combinations of e^{-kx} approximate 1_{[0,1]} in L¹(dx) on the positive half-line: substitute y=e^{-x}, approximate the bounded integrable function 1_{[e^{-1},1]}(y)/y by a polynomial in L¹(dy) on [0,1] (first smooth the jump, then uniform polynomial approximation), and multiply by y. Uniform boundedness of f gives

    lim_{T→∞} (1/T)∫_0^T W_P(t;a,b) dt = D_P(a)−D_P(b).    (8)

At diagonal it is immediate. No pointwise t→∞ conclusion follows merely from (7),(8).

## 5. Dimension-uniform broad entropy transport at arbitrary Lévy times

The exact finite positive Poisson density X_h at microscopic height h has mean one in the common origin, including repeated labels. Write f_N(t,h)=P^N_t E_X Φ(X_h), for Φ(x)=e^{-D x}, D>0 (or a bounded smooth convex test on x≥0 with bounded second derivative). By the finite jump entropy identity in the gauge-free generator source, for every N,t,h>0,

    ∂_t f_N(t,h)=2π ∂_h f_N(t,h)+r_N(t,h),
    0 ≤ r_N(t,h) ≤ π ||Φ''||_∞/h².                        (9)

For precision, in a reflection of cot level z the density change is ΔR=2[(∂_h Y)(z-a)+b∂_h b]/[(z-a)²+b²] after its real gauge translation. The exact PV and square integrals are 2π∂_h b and 2π |∂_h H_v|²/b respectively. Integrating the signed linear term against the mean Haar marks gives 2π ∂_h f_N; the convex remainder is nonnegative, bounded by ||Φ''||∞ times half the square integral. The per-label exact derivative bound |∂_h H_v|≤b/h and E_X b=1 gives (9). At each finite dimension all functions at h>0 are smooth and bounded on the compact group; to justify differentiation in t directly, the symmetric level generator on these smooth functions converges uniformly under the cot truncation with the O_N(z^-2) symmetric tail. The compound Poisson semigroup identity P^N_t f−f=∫_0^t P^N_s J_N f ds follows by uniform approximation and gives the stated derivative. Radial differentiation commutes with the bounded semigroup at fixed h by compact-group smoothness. Thus this step needs no spectral derivative of the positive Laplace test.

Integrate (9) exactly along h(s)=h+2π(t−s):

    f_N(0,h+2πt) ≤ f_N(t,h)
       ≤ f_N(0,h+2πt)+||Φ''||∞/(2h).                        (10)

The sharper constant subtracts ||Φ''||∞/[2(h+2πt)]. In particular the error does not grow with t. For fixed h,t then dimension→∞, any rooted weak limit of the finite random spectra has the same bounds with initial P (all the Laplace probes are bounded and first-intensity tails integrable). For P, stationary Poisson convolution is a positive normalized averaging kernel, so its convex expectation is nonincreasing with h by the semigroup of line Cauchy kernels and Jensen. It converges as h→∞ to E Φ(Λ) by the ergodic dilation theorem. Hence for all scalar limiting times, or all weak time-averaged law limits, the broad Laplace values are trapped between E Φ(Λ) and E_P Φ(X_h)+||Φ''||∞/(2h). Sending h→∞ proves preservation of the component-density distribution even under further large-time weak or time-averaged subsequences (the bounds are uniform after dimension-first passage). This is an independent broad conservation principle; the scalar mean relaxation in §§3–4 did not assume any count uniform integrability or this additional entropy argument.

**Boundary.** The exact semigroup on the finite matrices has been used solely as an auxiliary flow, never as a replacement for the literal fixed BGS spectrum. The above gives unique weakly continuous scalar time evolution and exact mean relaxation for all realizable input laws; full weak-law uniqueness at fixed Lévy time and pointwise large-time convergence are not asserted. In particular it does not prove that the original physical U_N is stationary under J, that its Λ=1, that the actual compact signed residue vanishes, or J₂=-4/3.
