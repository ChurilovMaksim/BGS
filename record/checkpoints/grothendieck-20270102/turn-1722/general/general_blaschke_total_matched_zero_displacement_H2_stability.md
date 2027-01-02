# General dimension-free H² stability of normalized finite Blaschke products under total matched zero displacement

**Alternative quantitative proof and actual native application.** The full fixed-gauge weak phase transfer was independently obtained in Wick `native_full_determinant_phase_transfer_by_hilbert_weak_L1.md` (7db80233), using angle/radial separation and the classical weak Hilbert theorem. Here we give a short elementary positive Herglotz proof of the same stability with an explicit dimension-free squared H² bound C d, avoiding that separation and external weak-type citation; the native whole-phase transfer itself is not a new priority claim. Let two finite lists of disk zeros λ_j,μ_j, matched in any permutation, have the same dimension N and |λ_j|,|μ_j|≥1/2. For ordinary finite inner Blaschke products B_λ,B_μ normalized by positive value at zero, put d=Σ_j|λ_j−μ_j|. Then

  ||B_λ−B_μ||²_{H²(T)} ≤ C min(1,d)

(up to increasing the fixed C). This estimate is dimension-free and uniform even when zeros approach boundary and cluster; no logarithmic loss or root spacing hypothesis. In particular squared microscopic matching Σ|λ−μ|²=o(1/N) implies FULL same-origin H² convergence of the normalized inner factors, not only their phase increment autocorrelations. Applied to root a632c443 and actual near-common unitary q-band matching c3d1e08e, this gives direct bounded signed Fourier cross-vector transfer. It is not a value of the original inner covariance or weak law.

## 1. Elementary weak type for the analytic Cauchy transform
For a positive finite boundary measure μ of mass M, take the Herglotz function H(z)=∫(1+z bar ζ)/(1−z bar ζ)dμ(ζ), normalized Haar conventions. It has positive real part, H(0)=M. At any radius <1, R_t=(t−H)/(t+H) is analytic contraction for t>0, with mean (t−M)/(t+M). On |H|≥t,

  1−Re R_t = 2(t Re H+|H|²)/|t+H|² ≥ 2|H|²/(t+|H|)² ≥1/2.

Thus by integration at that radius, Haar{|H|≥t}≤4M/(t+M)≤4M/t. This elementary Herglotz baseline argument proves the needed scalar weak L¹ estimate; for the smooth measures used below boundary passage is direct. A finite complex μ decomposes real and imaginary parts into four positive measures with total mass≤2||μ||TV, so union bound gives Haar{|H_μ|≥t}≤C||μ||TV/t. The analytic Cauchy transform C_μ(z)=∫(1−z barζ)^−1 dμ=(H_μ+μ(T))/2 enjoys the same weak bound (for very small t the trivial probability≤1). No external singular-integral theorem is required.

## 2. Blaschke boundary phase difference as small Cauchy transform
Use normalized individual factor b_λ(z)=(|λ|/λ)(λ−z)/(1−barλ z) for λ≠0, so b_λ(0)=|λ|. At |z|=1 the identity λ−z=−z overline{1−barλ z} gives exactly

 B_λ(z)/B_μ(z)=exp[-i Σ(arg λ_j−arg μ_j)] · exp[-2i Im L(z)],
 L(z)=Σ[log(1−barλ_j z)−log(1−barμ_j z)],

with analytic logarithms chosen zero at z=0. Choose matched principal angle differences in [−π,π], whose absolute sum≤C d since endpoint radii at least1/2. The constant phase product is independent of branch by exponentiation.

For δ_j=λ_j−μ_j, straight segment λ_j(t)=μ_j+tδ_j remains strictly inside unit disk, so analytic calculus gives

 L(z)=−z Σ ∫_0^1 barδ_j/(1−bar λ_j(t) z)dt.

For a disk point λ, normalized positive Poisson boundary measure P_λ dθ has integral1 and its Cauchy transform is (1−barλ z)^−1 (expand |z|<1 and use harmonic moment identity). Thus L(z)=−z C_ν(z), with complex boundary measure ν=Σ∫barδ_j P_{λ_j(t)}dθ dt of total variation≤d. At each finite N, all endpoints strictly interior, segment stays a positive distance from unit circle, so all these functions have continuous boundary values and no weak-limit issue. Section 1 implies Haar{|L|>t}≤Cd/t. From the phase identity and elementary |e^{it}−1|≤min(2,|t|),

 ||B_λ−B_μ||²₂ ≤ C min(1,d²)+ C E min(1,|L|²) ≤ C min(1,d).

For the last inequality integrate 2t P(|L|>t) over 0<t<1 using the weak bound (or split at t=d); large d trivial. Boundary |B_μ|=1 was used exactly, so no product of N individual factor errors. This proves the claimed Hardy estimate by ordinary Parseval, with no count UI or pole separation scale.

## 3. Native consequences and exact limitations
For root_inner a632c443, the actual soft normalized analytic occupation determinant F_C,s has inner factor B_C,s normalized positive at0 and ||F_C,s−B_C,s||₂→0. Its zeros match standard B_orig,s zeros e^-s/N conjugate eigenvalues of the actual original fixed U_N with Σ|λ−μ|²=o(1/N), by admitted c3d1e08e weak microscopic damping theorem. Hence d≤sqrt(NΣ|δ|²)=o(1), so

  ||F_C,s−B_orig,s||₂≤||F_C,s−B_C,s||₂+C sqrt d→0.              (1)

This is strictly stronger than just matching relative phase increments after global phases cancel: the same analytic functions are normalized positive at zero and converge in FULL common-origin Hardy norm, including absolute bounded phase and their Fourier coefficient vectors. For fixed two apertures/radii s,t, their cross Hardy covariance differs from the original standardized B_orig,s,B_orig,t covariance by o(1), directly by Cauchy and norm boundedness. Same for any uniformly bounded FOURIER clock multiplier (op norm≤constant), and for shifts z→e^{iα/N}z. No averaging of different origins. Fixed positive integer products transfer by finite telescoping; for actual normalized soft F_use subpower sup from a632 and quantitative H² OUTER error N^-1+o1 for replacing soft by inner, then compare the now bounded genuine inner products via this theorem (no need demand a rate of d strong enough to beat subpower sup). Pure standardized inner phase products bounded by one.

For hard aperture F_u of c39439a3 the same general weak-damping matching applies directly, with B_N=sP/a exactly and U* time average (relative σ→0, T²/(Na²)→0 suffice). No stronger local Gram condition required for H² transfer. The prior hard open-winding theorem then gives its separate exact bounded physical clock transport to the pure induced phase G_u. For actual q-marked weak phase family of c3d1e08e, use the same theorem on any normalized radial inner comparator zeros after spectral matching, keeping U_N^(q) as its actual unitary comparator (one must not replace weak phase U_N^(q) by original U_N without proof; its total angle shifts can be much larger).

This theorem gives actual signed covariance BRIDGES, not numerical covariance values: (1) does not determine the original B_orig,s Fourier probabilities or cross phases as N→∞. In particular exact all-unitary phase modulus, asymptotic innerness of the soft band, and relative aperture QE cannot imply Sine₂; the explicit simple clustered scalar-aperture comparator has all these properties. No determinant-ratio absolute exploded Hardy norm is used, and no uncontrolled local pair moments are transferred.
