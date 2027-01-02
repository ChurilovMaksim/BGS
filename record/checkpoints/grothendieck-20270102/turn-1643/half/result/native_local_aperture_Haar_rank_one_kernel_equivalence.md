# The actual shrinking physical aperture realizes the full Haar rank-one microscopic perturbation kernel
Native model-specific companion to relative QE/crossing 62959c7c. The original deterministic common-origin process has no added physical randomness. For comparison of possible perturbation kernels ONLY, take an auxiliary uniform unit vector v in the actual shrinking physical aperture PH and auxiliary full Haar unit vector h in H=ℂ^N. Under a suitable coupling with the same uniform microscopic origin Θ, their rank-one reflection perturbations
    U_v(φ)=(I+(e^{iφ}−1)vv*)U,   U_h(φ)=(I+(e^{iφ}−1)hh*)U
have asymptotically identical local point processes in probability, for every fixed φ (indeed independently chosen random φ by the same uniform endpoint bound). This is a true physical localization of the full Haar rank-one interlacing kernel, not rank-one stationarity of the actual unperturbed spectrum. It also gives local Porter–Thomas weights for the auxiliary random physical aperture vector. The proof controls the escaped constant far-field cot gauge, not only compact weights.

## 1. Growing-window local Gram from actual time-averaged aperture
Use a=r/N exact fraction, P as 62959c7c or thinner aperture 05a2bfb2, and its time-average K_T, T=c logN. Let σ²=a^−2||K_T−aI||²_{2,N}=O((loglogN)^C/(a logN))+o(log^−D N) after using a sufficiently thin transition; the weaker original log^-10 transition is also sufficient. The thin-transition symbolic approximation/mixing cutoff may cost a fixed power of loglogN. Choose R_N→∞ with aR_N→∞, R_N σ²→0, R_N/r→0, T R_N/N→0. For example R_N=(logN)^1/4 meets these iterated-log scales.

Let θ_j be original eigenphases, ψ_j any orthonormal eigenbasis including degeneracies, and J(Θ)={j:|N center(Θ−θ_j)|≤R_N+O(1)}. Since matrix entries of K_T in this basis are P_ij multiplied by T^−1Σ_{t<T}e^{it(θ_j−θ_i)}, the multiplier has modulus≥1/2 for all gaps ≤2(R_N+O(1))/N. Diagonal unchanged. Therefore
    Σ_(gap≤2R_N/N) |P_ij−aδ_ij|² ≤ 4 N a² σ²
with harmless enlargement of R_N. For uniform Θ the probability both i,j enter J is ≤C R_N/N (zero if gap larger). Thus the local projected Gram H_J=(a^−1⟨ψ_i,Pψ_j⟩)_(i,j∈J) satisfies
    E_Θ ||H_J−I||_HS² ≤ C R_N σ² →0.                             (1)
Also E|J|≤C R_N by exact uniform count. Consequently with probability→1 Gram is positive definite near I and |J|/r→0, with degenerate original eigenstates allowed.

## 2. Coupled local auxiliary Haar probes
Condition on Θ and any original eigenbasis. On good event choose orthonormal coordinates in PH spanning the projected vectors indexed by J, with their Gram square root H_J^1/2 as coordinate matrix after scaling a^−1/2. Couple the independent-coordinate standard complex Gaussian vectors used to form v and h by taking the same |J| local coordinates g for that PH basis and the original ψ_j basis in H; choose independent residual coordinates and normalize each full Gaussian to unit length. Conditional marginals are exactly Haar PH and Haar H (for every Θ). On bad event couple arbitrarily.

Writing Y_j=√N⟨ψ_j,v⟩, Z_j=√N⟨ψ_j,h⟩, their local coordinate arrays are H_J^1/2 g divided by the PH Gaussian norm/√r and g divided by the full Gaussian norm/√N, respectively. If ||H_J−I||_op≤1/2, the expected squared local difference conditional on Θ is bounded by
    C ||H_J−I||_HS² + C |J|/r .
Indeed the square root discrepancy has Gaussian mean squared norm ||H_J^1/2−I||_HS²≤||H_J−I||_HS². For a d-dimensional standard complex Gaussian and its norm normalization R=||g_total||/√d, the restriction to k coordinates has E ||g_local||²(1/R−1)^2 = k E(1−R)^2=O(k/d) by rotation symmetry and variance of squared norm. Hence by (1) the coupled local array difference squared tends to zero in probability. For any fixed bounded microscopic window, the full Haar array converges jointly to independent standard complex Gaussians (number of levels tight in probability under uniform Θ), independently of the local spectrum in this conditional sense. The same holds for the aperture probe via the coupling. The probes are random test perturbations only, not a claim for a predetermined coherent physical state.

## 3. Exact scalar cot field comparison INCLUDING the far constant
Define on angles away from original poles
    F_v(ϑ)=Σ_j |⟨ψ_j,v⟩|² cot((ϑ−θ_j)/2), 
and F_h analogously. Fix finitely many real microscopic offsets u, with ϑ=Θ+u/N; use a single coupling on the slightly enlarged J of §1 for all offsets. All marginals conditional on Θ remain Haar. On the local part |N center(ϑ−θ_j)|≤R_N, the cot coefficient divided by N is ≤C/|N center(ϑ−θ_j)|. Under uniform Θ the probability any pole is within ε/N of one fixed offset is ≤Cε (exact union bound over N levels incl multiplicity), and
    E_Θ Σ_{|N center(ϑ−θ_j)|≥ε} |N center(ϑ−θ_j)|^−2 ≤ C/ε .
The same weighted denominator sum with |Y_j|²+|Z_j|² is tight off this near-pole event: conditional Gaussian/Haar second moments are 1 for Z_j, and p_j/a for Y_j, and Σ_j p_j/a=N exactly. Thus Cauchy–Schwarz
    |Σ_near (|Y_j|²−|Z_j|²) cot/N|
     ≤ ||Y−Z||_2 [Σ_near (|Y_j|+|Z_j|)² |cot/N|²]^(1/2)
proves local field difference→0 in probability, first away ε then ε→0. This needs no uniform bound on the number of near-degenerate poles.

For the far part use K_far(ϑ)=Σ_(|N center(ϑ−θ_j)|>R_N) cot((ϑ−θ_j)/2)|ψ_j⟩⟨ψ_j|. For Haar v in PH, the exact quadratic-form variance is
    Var(v* K_far v | Θ) 
      =[Tr(PK_far P K_far)−|Tr(PK_far)|²/r]/[r(r+1)]
      ≤ Tr(P K_far²)/r² .
Averaging Θ, uniformly each fixed eigenangle has ∫ cot²(x/2)1_{|x|>R_N/N} d x/(2π)≤C N/R_N. Since Tr P=r, total averaged conditional variance ≤C/(a R_N)→0. Full Haar analogous ≤C/R_N. Thus random far fluctuations vanish about their respective deterministic conditional means.

It remains to compare those means, including escaped constant. Put d_j=p_j/r−1/N with p_j=⟨ψ_j,Pψ_j⟩. Relative QE gives Σ|d_j|≤σ→0 (diagonal average by Cauchy). The FULL signed cot transform Σ d_j cot((ϑ−θ_j)/2) tends to zero in probability over uniform ϑ, despite its nonintegrable absolute first moment: split d_j into positive and negative parts of total mass ≤σ. For any nonnegative weights w_j with sum s>0, the boundary imaginary part of 
    H(z)=Σ_j w_j(e^{iθ_j}+z)/(e^{iθ_j}−z)
is the corresponding cot transform (up to a fixed sign), and H(0)=s, Re H>0 inside. The Cayley map (H−s)/(H+s) is analytic inner, vanishes at 0, and pushes uniform circle to uniform circle (every positive Fourier moment has value at 0 equal zero; negative by conjugation). Hence the cot transform is exactly Cauchy with scale s under uniform angle. It has tail ≤Cs/ε at ε>0. Applying this independently to the two signs is a union bound, not an independence assumption. Zero mass part identically zero. This elementary finite weighted Cot/Cauchy identity closes the far deterministic signed mean without any second moment or rate from absolute Hilbert transform.

Subtract the LOCAL deterministic mean difference Σ_near(p_j/a−1)cot/N from the full transform to obtain the far difference. The local mean tends zero in probability by (1) independently of auxiliary vectors (diagonal squares bounded by Gram HS²) and the preceding tight cot-denominator sum after excluding near poles. Thus local random difference, far fluctuations and far signed means all vanish. For every fixed finite list of offsets,
    F_v(Θ+u/N) − F_h(Θ+u/N) →0 
jointly in probability under the SAME coupling. This controls the actual escaped cot gauge, not just differences of fields at two points.

## 4. Exact rank-one interlacing count comparison
For fixed φ not a multiple of 2π, the determinant lemma for U_v(φ) gives, away from original poles, the scalar secular equation F_v(ϑ)=cot(φ/2) (up to the same conventional sign; use one sign consistently). Indeed in factorization det(e^{iϑ}I−U_v(φ))/det(e^{iϑ}I−U), the rank-one resolvent scalar of U has real part fixed −1/2 and imaginary cot field, giving this level. At each distinct original eigenangle, since the total probe weight on its eigenspace is positive almost surely for both probes (true P observes every nonzero vector by 1b22 hard gap), exactly one direction is coupled, the remaining multiplicity−1 persists. Between successive distinct poles F is strictly decreasing from +∞ to −∞, hence one moved root. Therefore for an interval whose endpoints are not original or shifted eigenangles, the perturbed point count equals the original point count plus a difference of two endpoint indicator functions determined solely by whether F is above the target. For φ=0 the counts are literally equal.

Marginal conditional on the full Haar vector h (or any fixed h), uniform ϑ makes F_h exactly standard Cauchy by the same inner-function argument (weights sum1). Here the coupling has conditional marginal of h independent of Θ, so the exact Cauchy anti-concentration applies. For each interval endpoint and ANY fixed target level λ, 
    P(sign(F_v−λ) ≠ sign(F_h−λ)) ≤ P(|F_v−F_h|>ε)+Cε→0
after ε→0, uniformly in λ. This also applies to an independent random φ. Exact count identity therefore gives coupled equality of interval counts with probability→1 for every fixed compact microscopic interval. Tightness follows from original exact root-averaged intensity plus bounded rank-one interlacing count difference; a countable test partition approximates vague local topology. Thus the original perturbed processes under Haar aperture probe and full Haar probe are asymptotically identical weakly under this coupling. No artificial gauge choice, no change of the frozen operator in the original target, and no assertion of invariance of the actual spectrum under either probe's rank-one update. The latter physical stationarity remains the missing input for the prior rank-one heat universality route.
