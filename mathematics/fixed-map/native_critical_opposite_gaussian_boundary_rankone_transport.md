# Boundary real cot and actual rank-one interlacing transport at critical opposite width

**Candidate companion** to 986e8d9d (full off-real cot comparison). At each fixed unfolded real offset u, actual root-dependent opposite critical Gaussian probe v has complete real cot field asymptotically equal in probability to an independent normalized full Haar probe h on the *same* true U_N and same Θ. Jointly at any finite offsets; and consequently for any prescribed fixed nontrivial reflection phase φ (also deterministic φ_N, or independent random phases) the complete weak common-root local spectra of e^{iφ vv*}U_N and e^{iφ hh*}U_N are asymptotically identical in probability under a coupling, despite the first probe's dependence on Θ. This is not a stationarity claim. It is a genuine critical-width natural structured probe transport, including actual interlacing response rather than just positive covariance.

## 1. Uniform real-axis approximation away from the original poles

Use normalized h=G/||G|| as reference, as in 986e8d9d §5. For each fixed u, choose δ>0, 0<ε<δ/2. Under exact uniform origin, event Aδ that at least one true level x_j lies within circular unfolded distance δ of u has probability ≤2δ (multiplicity count expectation exact). No count UI. On its complement, from the exact cot difference, with w=u+iε,

    |k_N(w,x)−k_N(u,x)| ≤ C ε / dist_N(x,u)^2

for dist≥δ, uniformly N large, x in period N. On |x|≤c N separated from the opposite center, the standard uniform unit-bin expected mass bound in cc3466d5 includes also any subinterval via positive domination. It yields for the unnormalized positive Gaussian marks |z_j|², by summing unit bins outside the excluded pole interval (bound by δ^-2 on the two nearest bins),

    E Σ_{dist_N(x_j,u)≥δ} |z_j|² |k_N(u+iε,x_j)−k_N(u,x_j)|
                        ≤ C_u ε(δ^-2+1)+O(ε/N).

The distant macro portion uses EΣ|z|²=N and minimal distance cN. Identical bound for independent |G_j|² by exact intensity; using norm concentration Z→1 and ||G||²/N→1 transfers this to convergence in probability for true normalized marks, without asserting uniform mean tails of normalized marks. Thus first take N→∞ at fixed ε,δ using full off-real comparison, then ε→0 and δ→0, to obtain

    Σ_j (N|v_j|²−N|h_j|²)k_N(u,x_j) →0 in probability.

For finitely many offsets a union bound suffices. The construction permits a diagonal local coupling with R_N→∞ from cc3466d5; all off-real and real finite-dimensional statements apply in this same coupling. Poles exactly at a fixed offset have probability zero under uniform Θ, even with repeated eigenangles.

## 2. Bounded-Cauchy anti-concentration for the comparison threshold

For fixed weights p_j≥0 summing to one, and uniform Θ, the real periodic cot sum Σ p_j cot((Θ−θ_j)/2) has exactly standard Cauchy law. This identity is maintained in the project (same weighted Boole / Cot–Cauchy identity used in 77f805ca); for completeness an elementary analytic proof: for z in disk, A(z)=Σ p_j (1+z exp(−iθ_j))/(1−z exp(−iθ_j)) has Re A>0 and A(0)=1. Its Cayley transform (A−1)/(A+1) is analytic inner, vanishes at zero and its boundary argument is uniform by the vanishing positive moments (analytic mean value). Boundary A purely imaginary off poles, Cayley inverse maps unit-circle uniform to standard Cauchy imaginary coordinate. This proof includes atoms and coincident levels; no regularity of phase locations. Since reference h conditional Θ has full Haar law independent of Θ, its weighted cot at u, which equals π times the usual field with k_N normalization, has a fixed bounded Cauchy density, uniformly all spectra and u. Therefore for any predetermined real threshold b_N,

    P(sign(F_v(u)−b_N)≠sign(F_h(u)−b_N))
    ≤ P(|F_v−F_h|>η)+P(|F_h−b_N|≤η) →0

by N→∞ then η↓0, uniformly in b_N. Independent random thresholds follow by conditioning, not thresholds chosen using Θ or h.

## 3. Exact rank-one interval-count coupling

For any unit vector x and φ∈(0,2π), the circular rank-one spectral flow for e^{iφ xx*}U_N has count difference on an oriented interval with endpoints not eigenvalues of U_N or the perturbed map equal to the difference of two threshold indicators at its endpoints, with the same overall sign for both x. This follows by the determinant lemma (secular equation Σ |<e_j,x>|² cot((θ−θ_j)/2)=cot(φ/2), with sign fixed by the convention U phases and e^{iφ}; direct one-level check gives the threshold as written) and monotone decreasing real cot between poles. More explicitly each positive-residue pole interval carries one root, and all zero-weight eigenstates are inherited; within each segment the signed spectral shift is an indicator of the scalar cot above/below threshold (check for a single atom θ_j: root at θ_j+φ, and occupied shift strip 0<θ−θ_j<φ corresponds cot((θ−θ_j)/2)>cot(φ/2)). Constant choices at endpoints cancel in interval differences. Repeated phases reduce to single positive-residue poles and unchanged orthogonal eigenspaces; exact pole or root equality can be handled by the corresponding one-sided indicator, and equality of v to threshold has probability ≤P(reference near)+P(error), hence negligible. For phase φ=0 use identity map; phases φ_N→0 or 2π are allowed since Cauchy anti-concentration is uniform threshold. Thus on any finite collection of fixed unfolded intervals, the probability of any unequal output counts tends to zero by §2 and identical unperturbed counts. The two output local counting measures are therefore asymptotically identical in probability in the vague topology: choose countable rational endpoints, convergence of finite interval counts plus tightness of each output local count (bounded by original count+1 using rank-one interlacing). No convergence of counts in L² is asserted. For independent mixed phases use threshold conditioning and the same uniform bound.

This transports the full weak effect of a genuine rank-one phase perturbation with a Θ-dependent projected Gaussian covariance built from the actual opposite spectral strip of width a. The unmarked native spectrum still has the sole common-origin randomness; the probe is auxiliary. No premise or conclusion says that perturbation is isospectral, generator-stationary or leaves the original law unchanged. The majority flip near-resonance signed response requires o(a) accuracy or rare-strip conditional transfer, not merely this o(1) statement.
