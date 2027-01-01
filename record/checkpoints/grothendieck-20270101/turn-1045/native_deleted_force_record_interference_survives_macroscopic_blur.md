# Actual deleted primitive force fibres retain large signed-record variation even after macroscopic/near-Haar position blurring

**Exact provenance and scope.** Main `fa83288b...`, TRACE2083,2100,2108,2109. BGS-publications exact pin `2ea30e24d7c2795061d1abf4c785f4fce9c734a5`, article 12m `papers/12m-primitive-force-histories/paper-arxiv.zip`, fetched blob `609775faa584c71c60ff730ffed5d5f219e8215b`, SHA256 `3fb62f9437be4d23e5c583a60a5aa9617b3c1e667b79b36d0bcedd4ffdcbb7c0`, exact `sections/07-blurred-cancellation.tex`, Theorem 12.1 pp.15–17. We independently audited its exact one-family combination of completed-force deletion, demodulated position-record variation and exceptional-lift transfer (not separately asserted in prior TRACE2108/2109). New here is arbitrary **much larger blur** (including diffusive macroscopic and polynomially near-uniform per-position observation) with explicit exponentially growing lower bound. This is a true unchanged physical fixed-τ U, original raw position history and same force family. It is an obstruction against deriving variation/subsum cancellation from completed signed-fibre deletion, NOT an assertion that the full signed trace is large, an evaluation of J₂, or a perturbation/noise on U.

## 1. Exact dictionary and selected common force family (publication audit PASS)

Use the unchanged literal odd-dimensional native map and any positive compact m/N band. On cyclic position words x let f(x)=∏_j U_{x_j,x_{j+1}}, d=y−x, L_m=6I−S−S^{-1}, and 

    Z(d)=Σ_x f(x) bar f(x+d),  B(r)=Σ_{L_m d=r} Z(d),
    M_{d,L}(z)=Σ_x f(x) bar f(x+d) ∏_j B_L(z_j−x_j),
    C_{r,L}(z)=Σ_{L_m d=r} M_{d,L}(z),

with B_L=(δ_{−1}/4+δ_0/2+δ_1/4)^{*L} on Z/N, the exact positive observation kernel of TRACE2109. This L is a blur length, not L_m. Row and column sums are one; summing z yields B(r) for every blur. All complete coefficients are exact, with no phase conditioning of U. The clean criterion and zero deck congruence are those of TRACE2064/2108, with ordinary centered reps. At G=ceil(10 log₂N) fix 2p isolated dates spaced G+2 apart in a short arc <m/3, p=floor(λ m/log N), λ>0 small constant. Pair consecutive selected dates. Independently each pair carries either zeros or one of (+1,−1), (−1,+1). Put s=(these entries), d=4s, r=L_m d; exclude all-zero. Let k be the number of active dates (twice active pairs).

All r entries are from {0, ±4, ±24} (disjoint isolated triples), centered sum zero, clean for large N, and zero deck because each integer is a multiple of 4. Distinct selected d's differ on ≤2p<m/2 sites; a nonzero homogeneous cyclic solution of L_m w=0 has no adjacent zeros and support≥m/2, so the force images are distinct. If a shift preserves r, difference of shifted d has support≤4p<m/2, hence preserves d too; d has a zero run longer than half the cycle so a nonzero such d cannot have a proper cyclic period. Thus all selected nonzero forces are primitive and there are exactly 3^p−1. Every one belongs to the single adaptive calendar allowing these five letters everywhere with zero misses, since 5≤N^(10^-12) eventually. TRACE2108 then gives exponentially small absolute sum of **complete** selected force coefficients,

    Σ_selected |B(r)| ≤ exp(−c₁ m).

No sum across unaccepted records or bound on individual raw path moduli is used. This confirms the first half of publication Thm12.1, including the complete-fiber saturation premise.

## 2. Simultaneous demodulated lower bound on precisely these offsets

For an active sign ε∈{−1,1}, define true central context (u,a,v) and four-entry product K(u,a,v)=U_{u,a} bar U_{u,a+4ε} U_{a,v} bar U_{a+4ε,v}. TRACE2100 five-residue source, Eq.(5), exact native four-shift identity and cancellation gives on nonwrapping +4 context

    Σ_{u,v}|K−e_N(6a+12−u−v) q_a(u,v)|<800τ,
    q_a=P_{u,a} P_{a,v}, Σ q_a=1,   Σ|K|≤1.

For −4 use conjugate +4 with first index a−4; its phase is e_N(−6a+12+u+v). Hence in both signs the demodulation multiplier e_N(−ε(6a−u−v)−12) yields local factor T_i whose comparison q has summed error<800τ on each nonwrapping a. At most four wrapping labels, each costing ≤2 by Cauchy and unit norms, give

    h_i=N⁻¹ Σ_{a,u,v} T_i,   |h_i−1|≤800τ+8/N,   N⁻¹ Σ |T_i|≤1.

Fix η=.99, so |h_i|≥η for large N. Define H_d=Σ_x f(x)bar f(x+d)e_N(−L_m s·x−12k). Symmetry of L_m separates the phase exactly into these local T_i multipliers. Disjoint separated active contexts leave positive transition bridges P^{g_i}, g_i≥G (correct context endpoints consume two internal steps). Actual FM021 position gap and one-step flatness give P^{g_i}=N⁻¹(1+E_i), |E_i|≤ε_G=5·2^{2−G}. Expand in the perturbed link subset. With j perturbed links at most 2j local factors lose their h_i product and each touched factor costs ≤1 by the integrated absolute bound. Thus

    |H_d−∏ h_i|≤|∏ h_i|[(1+η^-2 ε_G)^k−1],
    |H_d|≥η^k/2

uniformly (k≤2p≤m≤bN, k ε_G=o(1)). This verifies the actual signed demodulation and **relative** flat-bridge error in publication, not an absolute error that could dominate η^k.

## 3. New robust blur scale: L may be order N² or even β N² log N

The bounded Fourier character e_N(−L_m s·z−12k) against M_{d,L} is exactly H_d multiplied by ∏_j cos^{2L}(π(L_m s)_j/N), since the lazy observation multiplier is cos²(πj/N). Every active triple has frequencies (−ε,6ε,−ε) and disjoint support, so the exact squared-frequency sum is 38k. For all sufficiently large N and |j|≤6, log cos(π j/N)≥−(1+o(1))π² j²/(2N²) uniformly over these finitely many j. Thus for **every** nonnegative integer L (even growing arbitrarily quickly),

    ∏ cos^{2L}(π(L_ms)_j/N) ≥ exp(−400 L k/N²),

using 38π²<400. No remainder expansion multiplying an uncontrolled L is made: this follows from a pointwise finite-j lower inequality once N is large. It gives the explicit bound

\[
 \sum_z |M_{d,L}(z)|\ \ge \tfrac12\,[\eta e^{-400 L/N^2}]^k .       (A)
\]

At logarithmic base blur L0=ceil(C logN), TRACE2109's one-exception theorem gives, for each selected r, all nonexceptional d have total blurred variation ≤exp(−c₃m/logN). Our selected d has no macro dates (|d_i|≤4), hence is exactly that fibre's unique geometric exception. For every L≥L0, B_L=B_{L0}*B_{L−L0} (same convolution independently in every reported coordinate); the subsequent positive stochastic convolution contracts counting total variation of every complex signed M_{d,L0}. Therefore the *same* uniform one-exception upper bound holds for every later L, with no changed constants, even if L is macroscopic. Aggregate over the exact 3^p−1 selected fibres only. Choose λ small enough both to fit the dates and λ log3<c₃/2, so other lifts contribute ≤ exp(−c₃m/(2logN)). Summing (A) over paired choices and subtracting this total error by triangle yields the explicit actual force-record lower bound

\[
 \sum_{r\ \mathrm{selected}}\sum_z |C_{r,L}(z)|
 \ge \tfrac12\left[(1+2\eta^2e^{-800 L/N^2})^p-1\right]
                 -e^{-c_3 m/(2\log N)} .                            (B)
\]

All exact complete coefficients remain independent of L, hence their absolute sum stays ≤exp(−c₁m). At L=L0 this recovers Thm12.1 (and slightly different harmless constants). At L=ceil(T N²) for **any fixed T≥0** (max with L0), B grows at least exp(c_T m/logN), c_T>0. The position blur has diffusive scale √L/N≈sqrt(T), genuinely macroscopic. More strongly take L=ceil(β N² log N), fixed 0<β<1/800. Then p log(1+2η² exp(−800L/N²))≥c m N^-800β/logN, diverging by a positive power. Thus the record variation is at least exp(c' N^(1−800β)/logN), despite every single reported coordinate's blur tending to Haar:

    sup_z |N B_L(z)−1| ≤ Σ_{j=1}^{N−1} |cos(πj/N)|^{2L}
                        ≤ C exp(−c L/N²) ≤ C N^(−cβ).

The elementary second bound uses centered j distance to Nℤ, |cos(πj/N)|≤exp(−c |j|_N²/N²), then sums the Gaussian at L/N²≥1. So the per-position observation is polynomially near uniform even while the joint complex record retains superpolynomial variation on this explicit force library. No claim is made for faster β or arbitrary L beyond the lower bound (B), which remains true but may be too small to dominate other lift errors. The use of exact observation kernels, not native temporal noise, is essential.

**Credit and nonclaims.** Publication 12m Thm12.1 provides the logarithmic blur case and one-family combination of existing TRACE2100/2108/2109 with FM021, checked above. The new consequence (B) transports the exact demodulated Fourier lower bound and exceptional-lift deletion **through a genuine further positive convolution**, extending to diffusive macroscopic and near-Haar single-site observation. It is a variation obstruction for actual labeled records, not an estimate of the full unmarked signed sum. No forbidden complete-fibre-to-partial-record inference or independent physical leg model enters.
