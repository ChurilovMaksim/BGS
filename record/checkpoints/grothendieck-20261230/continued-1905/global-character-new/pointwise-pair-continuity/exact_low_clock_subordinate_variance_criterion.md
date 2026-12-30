# Exact all-low-frequency failure criterion for heated pair energy and an original Poisson sufficient condition

**Companion, same theorem family.** Arbitrary deterministic or random spectra with actual circular Dyson heat at one fixed microscopic s>0; no original weak-law hypothesis for this criterion. It characterizes possible nonvanishing ordinary low-clock energy not covered by the critical w(t)=O(t) continuity theorem. Original broad Poisson variance vanishing is a substantive sufficient condition, not implied by first-density L¹ or original weak Sine₂ alone, and not known for the literal fixed map.

Put k=2π²s, t_p=p/N, and fix any A>k (for low clock p/N≤η≤1). Use the exact finite heat identity (2) and b_p(k,a) of the main pointwise continuity proof, C_a the averaged Herglotz source. Define

 E_N(η)=N^-2 Σ_{1≤p≤ηN} E|Tr(B_{4π²s/N}U_N)^p|².

All expectations below average any initial spectral randomness as well. Let C_0=H_A and ψ_0 be the fixed-shape univalent subordination map, G_N=C_0(ψ_0)=1+Σ_{p≥1}g_p w^p. Lagrange gives b_p(k,0)=−k t_p g_p. Define low subordinate mass and broad subordinate real variance

 Q_N(η)=E Σ_{1≤p≤ηN}|g_p|²,
 W_N(b)=E∫[Re G_N(e^-b/N e^{iφ})−1]²dφ/(2π)
        =(1/2) E Σ_{p≥1}|g_p|²e^-2bt_p.                       (1)

The 1/2 factor is exact for an analytic function's nonconstant Fourier modes: its real part has half the positive coefficient plus its negative reflected conjugate. We have the equivalence

 lim_{η↓0}limsup_N E_N(η)=0  ⇔ lim_{η↓0}limsup_N Q_N(η)=0
                            ⇔ lim_{b→∞}limsup_N W_N(b)=0.      (2)

The statement also identifies the failure mode quantitatively in terms of hidden low subordinate variance rather than making an a.e.-time assertion.

### Exact moving-shape error at the stronger low-clock norm

The complete holomorphic subordination bound gives Σ|b_p(k,a)|²/t_p≤C over all complex a with |Re a|<A. By vector Cauchy, Σ|∂_a b_p(k,a)|²/t_p≤C' uniformly on real [0,kη] for η small (apply to finite truncations and then let the cutoff grow). The separate component fundamental theorem, integrating a from 0 to a_p=kt_p, yields

 Σ_{p≤ηN} |b_p(k,a_p)−b_p(k,0)|²/t_p²
   ≤ Σ_{p≤ηN} (k/t_p) ∫_0^{kt_p} |∂_a b_p(k,a)|² da
   ≤ k ∫_0^{kη} Σ_{p≥1}|∂_a b_p(k,a)|²/t_p da = O(η).        (3)

Uniform N and all spectra; no original moment bound. For the actual positive low-clock energy, square-root coefficients are

 β_p(a_p)/(2N sinh(kt_p/N))
  = unit-phase · e^{A t_p} [kt_p/(N sinh(kt_p/N))] b_p(k,a_p)/(2 k t_p).

The bracketed real radial factor times e^{A t_p} lies between 1−Cη and 1+Cη uniformly on 0<t_p≤η for small η and all N. The survival part of (2) has low-clock normalized sum ≤N^-1 Σ_{p≤ηN} t_p=O(η²) (empty bands omitted; for nonempty ones 1/N≤η). Hence by triangle inequality in ℓ² over p and initial randomness, for a constant independent of N,η,

 (1−Cη)(1/2) Q_N(η)^{1/2}−C√η ≤ E_N(η)^{1/2}
                               ≤ (1+Cη)(1/2) Q_N(η)^{1/2}+C√η.   (4)

The extra square root of the survival O(η²) is absorbed in C√η. This proves first equivalence in (2), and controls the discrepancy of the square roots even if the low masses themselves are large. It does NOT assert uniform O(√η) difference of un-squared energies without a bound on those energies.

### Broad variance and a sufficient unheated low-frequency condition

The weighted cap gives Σ|g_p|² t_p≤C/k² (since b_p=−k t_p g_p), hence for every η>0,b>0

 Σ_{t_p>η}|g_p|²e^-2bt_p ≤ (C/k²)e^-2bη/η.

On t_p≤η the exponential is at least e^-2bη and at most one. These two inequalities and (1) prove the second equivalence in (2): if Q low mass vanishes as η↓0, first choose η small then b large; in the other direction for fixed b bound Q_N(η)≤2e^{2bη}W_N(b), then η↓0 and b→∞. All limsups are over the same sequence.

Moreover η_b(w)=e^{b/N}ψ_0(e^-b/N w) is an analytic self-map of the unit disk fixing 0, by |ψ_0(z)|≤|z|. Then

 G_N(e^-b/N w)=C_0(e^-b/N η_b(w)).

Littlewood's classical H² subordination inequality for analytic self-map fixing 0, applied to C_0(e^-b/N w)−1, implies

 W_N(b) ≤ (1/2) E∫|C_0(e^-b/N e^{iθ})−1|²dθ/(2π)
        = (2/N²) Σ_{d≥1} e^-2(A+b)d/N E|Tr U_N^d|².          (5)

For clarity the inequality follows directly by taking the harmonic Poisson majorant of the squared modulus of the outer analytic function on the closed unit disk (it extends beyond that boundary for this positive damping); compose that harmonic majorant with η_b, which is still harmonic, apply the mean-value property on subdisks and let their radii increase to 1. This is the ordinary classical subordination theorem, not a new Herglotz inequality. The final Fourier expression follows from C_0=H_A and coefficient 2p_d e^{-(A+b)d/N}/N. Its value is exactly the variance of the original uniformly rooted Poisson-smoothed density at height A+b (mean one).

Consequently the substantive original broad condition

 lim_{B→∞} limsup_N (2/N²) Σ_{d≥1}e^-2Bd/N E|Tr U_N^d|² =0   (6)

suffices for vanishing full low-clock energy after this fixed positive microscopic heat. It concerns a SECOND moment, much stronger than convergence in L¹ of the broad source density to its mean or mere preservation of intensity. No such condition is asserted unconditionally for the actual native map. Neither a converse to (5)/(6) nor time-zero pair UI is claimed. In conjunction with the main theorem, if original weak Sine₂ AND (6) hold, every bounded continuous compact-upper-support weight (even nonvanishing at zero) has the pointwise heated CUE value: first truncate near zero and use weak→pair transfer away, then use (2),(5),(6) and the elementary Haar low-clock estimate. This additional hypothesis is not needed for weights w=O(t) at zero, already covered by the stronger main theorem without it.
