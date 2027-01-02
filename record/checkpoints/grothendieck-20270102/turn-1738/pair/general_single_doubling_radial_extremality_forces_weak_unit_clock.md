# One bounded mixed radial extremizer already forces the weak unit clock

Fix one α>0. For arbitrary deterministic unitary spectra of dimension N (with multiplicity), B_{s,N}(z)=det(e^{-s/N}I−zU_N)/det(I−e^{-s/N}zU_N), with a single common uniform angle Θ. Assume only the single real bounded equality limit

    Re E B_{α,N}(e^{iΘ}) overline{B_{2α,N}(e^{iΘ})}
      → 1−(e^{-α}−e^{-2α})²/(1−e^{-3α}).                      (1)

Then the common-origin microscopic point process (angular micro units, spacing 2π) converges weakly to the uniformly shifted unit clock. No moment UI, spectral simplicity, density-one premise, or other radii are needed. This strictly strengthens the all-radii criterion 3cb84536. It does NOT prove that (1) holds or fails for the native BGS spectrum.

## Boundary inner identity and exact two-height cancellation

Use the joint local-limit construction in 3cb84536 §1 for these two radii. Any weak subsequence has a further joint subsequence with a stationary locally finite limit Ξ, intensity ≤1/(2π), and continuous limiting boundary paths b_s(t), s=α,2α, of the original microscopic Blaschke functions. Their phase derivatives are the exact Poisson fields X_s(t)=Σ_{x∈Ξ}2s/(s²+(t−x)²), with multiplicity. The uniform far-field expectation O(s/R) and local cutoff argument justify this without UI. Schwarz–Pick stability 7292d859 makes normalized paths equal: b_α=φ_A(h), b_{2α}=φ_B(h), with A=e^{-α}, B=e^{-2α}, φ_r(z)=(r+z)/(1+rz), and marginal h(0) Haar. Equality holds at all real t by stationarity and path continuity.

The b_s extend to analytic functions in the upper half-plane H. For completeness, on the finite level use b_{s,N}(z)=B_{s,N}(e^{iΘ+iz/N}), analytic bounded by one on H. Their interior values are the upper-half-plane Poisson extensions of their continuous periodic boundary values: either apply Fourier expansion of the original analytic disk function, or the bounded harmonic Poisson formula. The kernel tail outside |t−Re z|≤R has mass O(Im z/R), so local uniform convergence in distribution of the boundary paths along the joint subsequence gives interior compact convergence in distribution jointly, by Montel (equivalently, on a Skorokhod boundary coupling). Bounded holomorphic uniqueness now gives on H

    b_{2α}=φ_B∘φ_A^{-1}(b_α).                              (2)

The zeros of b_s in H are exactly x+is for x∈Ξ, with corresponding multiplicity. Here is a direct modulus argument also used below. Each finite factor at z=t+iy, y>0, has absolute square

    [cosh((s−y)/N)−cos((t−x_j)/N)]/[cosh((s+y)/N)−cos((t−x_j)/N)].

Use the principal period for x_j. For |t−x_j|≥R with fixed s,y,t on compact sets, the absolute log modulus is bounded by C_{s,y}/|t−x_j|². Uniform finite-origin intensity gives expected sum O(1/R). The finite local factors converge to ((t−x)^2+(s−y)^2)/((t−x)^2+(s+y)^2), and far tails vanish in probability. On compact sets away from the limit point zeros this yields the convergent product and nonzero modulus (limiting stationary intensity finite). At any limit zero, choose an enclosing small circle in H whose boundary avoids all zeros; convergence of the local product modulus and Rouché/Hurwitz under analytic compact convergence give the exact multiplicity. This argument also prevents the limit from being identically zero. One may use the full-probability countable compact exhaustion and subsequence truncations to pass all these properties simultaneously.

There is an exact finite two-height cancellation identity, not an approximate phase-integral relation:

    b_{α,N}(z+2iα) / b_{2α,N}(z+iα) = 1/b_{α,N}(z),          (3)

for real z and analytically in a strip where denominators are nonzero. Indeed each factor ratio is (A^{1/N}−B^{1/N}e^{id})/(B^{1/N}−A^{1/N}e^{id})=(1−A^{1/N}e^{id})/(A^{1/N}−e^{id}), with identical product denominators. The identity extends to the limit at real z by convergence of the two interior paths plus the boundary paths. In a neighborhood of a real point it also extends analytically: the left side has nonzero numerator and denominator at any real point by the preceding zero locations; the right side is initially the boundary value of 1/b_α, which extends through this neighborhood by Schwarz reflection (unit modulus on the real axis), or directly by the identity. Thus derivatives and orders of zeros can be used there.

At x∈Ξ, let c=(A−B)/(1−AB)>0. By (2), b_{2α}(x+iα)=−c and b_α(x+2iα)=c. Equation (3) then gives

    b_α(x)=−1.                                                (4)

Multiplicity q at x would imply both interior values equal their specified ±c up to holomorphic terms O((z−x)^q) near z=x after vertical shifts, by (2) and the original zero order. Then (3) gives b_α(z)+1=O((z−x)^q). But its real-axis derivative at x is i b_α(x) X_α(x)≠0, since the self Poisson field contribution is positive. Consequently q=1: the nonempty limit is simple.

## Exact one crossing per gap via stationary mass transport

On any nonempty stationary component, Ξ is bi-infinite almost surely. Indeed the conditional intensity on any invariant zero-intensity component vanishes, and stationary positive-intensity components have infinite point counts in each direction by the ergodic theorem. Write its ordered points as x_j, j∈Z, under its point Palm measure. Each consecutive gap carries at least one full positive winding by (4) and X_α>0:

    ∫_{x_j}^{x_{j+1}} X_α(t)dt≥2π,

an integer multiple of 2π. Point-to-line transport assigns the finite expected X_α(t)dt mass in each consecutive interval to its left endpoint. Campbell's formula yields intensity times E^Palm[gap integral]=E X_α(0)=2π intensity. (The empty components contribute zero on each side.) Thus every gap carries exactly one winding almost surely, first under Palm, then at every point by Campbell. This does not assume density one or an upper gap bound.

## Symmetric positive conductance maximum principle, with no moment requirement on gaps

Put F(u)=2 arctan(u/α), a_j=x_{j+1}−x_j>0. The exact one-winding statement is

    Σ_k [F(x_{j+1}−x_k)−F(x_j−x_k)]=2π.                      (5)

All summands are nonnegative, by differentiation of F. Reindex one endpoint:

    Σ_k [F(x_{j+1}−x_{k+1})−F(x_j−x_k)]=0.                  (6)

To justify absolutely: decompose each difference at F(x_j−x_{k+1}). The first part is nonnegative, with sum 2π by (5); the second nonpositive with sum −2π by the exact telescoping limits F(±∞)=±π. Thus absolute sum ≤4π, **uniformly** in the configuration and j.

Define w_jk=∫_0^1 F'((1−u)(x_j−x_k)+u(x_{j+1}−x_{k+1}))du. Then w_jk=w_kj>0, since F' is even strictly positive. Equation (6) is the exact discrete harmonic equation Σ_k w_jk(a_j−a_k)=0, with Σ_k w_jk|a_j−a_k|≤4π. Multiply at j=0 by any bounded strictly increasing f(a_0), e.g. arctan(a_0), and take Palm expectation. The Palm point-shift mass-transport identity (sum over all k with exchange of sender and receiver) applies absolutely using 4π. Symmetrizing yields

    E^Palm Σ_k w_0k(a_0−a_k)(f(a_0)−f(a_k))=0.

Every summand is nonnegative, and w>0 and f strictly increasing. Hence all gaps equal a common random d>0 under Palm, and at every nonempty component by Campbell. This is a deterministic stationarity argument on the actual local limit, no unproved finite comparison to a regular clock and no use of unbounded second moments.

## Absolute spacing and removal of empty components

For the resulting d-clock, the exact interior modulus product established above gives at any x∈Ξ

    |b_{2α}(x+iα)| = ∏_{n∈Z} [((nd)^2+α²)/((nd)^2+9α²)]^{1/2}
                    = sinh(πα/d)/sinh(3πα/d).

The product follows from the elementary Euler product for sinh (or logarithmic derivative and Poisson summation). Equation (2) fixes this modulus to c=sinh(α/2)/sinh(3α/2). Since sinh(t)/sinh(3t)=1/(3+4 sinh² t) is strictly decreasing for t>0, d=2π. The empty event is excluded exactly by 3cb84536 §3: on an empty local component the odd log-factor Taylor bound with far-field mean O(R^-2) gives b_{2α}(0)=b_α(0)^2, whereas (2) makes this the finite set identity φ_B(h(0))=φ_A(h(0))²; its solutions have zero probability since the unconditional h(0) is Haar. All nonempty stationary components are unit clocks and hence their shift modulo 2π is uniform by stationarity. Every subsequence has the same limit, proving (1)'s conclusion.

**Native scope.** The proof is one-pair, bounded-data rigidity, without any UI or multiple-scale premise. It identifies exactly what a native nonvanishing deficit would rule out. Actual native finite Lindemann–Weierstrass nonattainment does not imply a nonvanishing deficit; previously maintained native-prefix clock comparators show even exact logarithmic traces and determinant can coexist with the limiting extremizer. The genuine fixed native mixed mean is still not evaluated.

## Converse: weak unit clock gives the bounded mixed extremizer, without a gauge premise

The criterion is actually an equivalence. If the original point processes converge weakly to the uniform unit clock, take any joint subsequential limit of the two boundary phase paths and the process as above, initially without a saturation premise. On the limiting unit clock Ξ=x_0+2πZ, the exact Poisson Fourier expansion gives X_s(t)=P_{−R_s}(-e^{i(t−x_0)}), R_s=e^{-s}. Therefore integration of the phase derivative gives b_s(t)=κ_s φ_{R_s}(-e^{i(t−x_0)}) for a constant modulus-one factor κ_s (possibly depending on the sample and s). This factor is not silently discarded: the joint path limit is stationary because the original finite origin was uniform; exact mean E b_s(0)=R_s passes to the limit by boundedness from the analytic finite Blaschke mean. Averaging over one full clock period and using stationarity,

    R_s = E[(2π)^−1 ∫_0^{2π} b_s(t)dt] = R_s E κ_s.

Since R_s>0 and |κ_s|=1, this forces κ_s=1 almost surely. Thus both radial paths are the same Möbius transforms of the common unit-circle clock path, whose value at zero is Haar. Their mixed mean is exactly the upper Schwarz–Pick extremizer. Every subsequence has that same bounded mixed mean. In particular (1) is necessary as well as sufficient for weak unit clock; there is no extra escaped radial gauge assumption in the converse.
