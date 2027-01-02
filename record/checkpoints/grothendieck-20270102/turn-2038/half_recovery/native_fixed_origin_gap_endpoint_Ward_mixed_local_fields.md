# Fixed-origin gap endpoint Ward on arbitrary compact good events

This strengthens the balanced full-origin gap localization of Wick62d6 by proving the exact signed local-field analogue BEFORE any angular averaging or good-event cutoff. It uses actual native short scalar trace bound TRACE113/374f7e, not pair UI, macro gap force singularity or HS frame. It reduces mixed cubic local fields to a shrinking angular gap profile plus an explicit lower-degree correction; the microscopic same-band term is not estimated.

## 1. Exact local resolvent endpoint identities

For the fixed U_N and |z|<1 let B_z=zU(I−zU)^−1, p_z=Tr B_z, m_z=p_z/N. Use local spectral variables z=e^{-s/N}e^{-iΘ}, v=e^{-t/N}e^{-iΘ}, w=e^{-r/N}e^{-iΘ}, with fixed positive heights in a compact subset of (0,∞); fixed microscopic real offsets of the origins are allowed (then v/z=1+O(N^-1)). Native scalar traces p_j=Tr U^j include all integer powers p_0=N. For k≥1 define E_k(z)=Σ_{j=1}^k z^j p_j, F'_k(z)=Σ_{j=1-k}^{-1} z^j p_j (empty if k=1). The exact absolutely convergent resolvent series gives

    Tr(U^k B_z)=z^-k(p_z−E_k(z)),
    Tr(U^-k B_z)=z^k(p_z+N+F'_k(z)).                  (1)

For χ(Δ)=Σ_k a_k e^{ikΔ} the finite eigenpair filtered local product is exactly

    A_{z,v}[χ] = Σ_(i,j) χ(θ_i−θ_j) B_z(θ_i) B_v(θ_j)
                = Σ_k a_k Tr(U^k B_z)Tr(U^-k B_v),     (2)

where B_z(θ)=z e^{iθ}/(1−z e^{iθ}). This is a fixed-origin identity, no balanced-clock projection. For identical input z=v, every opposite k product equals

    p_z²+N p_z + p_z(F'_k−E_k)−E_k(N+F'_k).

For two distinct local heights the additional prefactor (v/z)^k or its inverse is exact; it will be controlled below, not silently discarded.

## 2. Actual pointwise error on compact good event

Use the nonnegative normalized periodic Gaussian heat gap profile

    χδ(Δ) = Σ_k a_k e^{ikΔ},   a_k=e^{-δ²k²}/Σ_j e^{-δ² j²},

with δ→0 and δ^-2=o(log N). It is nonnegative, bounded by one, χδ(0)=1 and width O(δ) by Gaussian periodization. Let Ω be ANY common-origin event where |p_z|,|p_v|,|p_w|≤C N (fixed C); no assumption of Ω being translation-invariant or Fourier-diagonal. For |k|≤K0=c log N, use the actual native short trace |p_j|≤Cρ^{|j|} for 0<|j|≤K0, and |z^j|,|v^j|≤C for such j. Thus |E_k|+|F'_k|≤Cρ_1^k for fixed enlarged ρ_1>1. Moreover (v/z)^±k=1+O(k/N) uniformly. On Ω, expanding the exact products (1) yields for k>0, after pairing ±k,

    Tr(U^k B_z)Tr(U^-k B_v)+Tr(U^-k B_z)Tr(U^k B_v)
     = 2 p_z p_v + N(p_z+p_v) + O_C(Nρ_2^k + ρ_2^{2k}),

with enlarged fixed ρ_2 absorbing k-dependent errors. In particular on Ω the weighted low-k aggregate, after dividing N², is bounded by C[N^-1 exp(C'/δ²)+N^-2 exp(C'/δ²)] = o(1) by Gaussian completion, since δ^-2=o(log N). This is a pointwise uniform error in Θ satisfying Ω, not just an unsigned bound after integrating clocks. For the omitted |k|>K0 use ||B_z||op,||B_v||op≤C N, hence |Tr(U^k B_z)|≤C N² for all integer k. Dividing product by N² costs O(N²); Gaussian normalized tail exp(−cδ² log²N) beats it because δ^-2=o(log N). Similarly the main product p_zp_v and lower-degree term are bounded O(N²) on Ω, so replacing their truncated Gaussian coefficient sums by the actual ones costs o(1) normalized. Thus uniformly pointwise ON Ω,

    N^-2 A_{z,v}[χδ] = m_z m_v + (1−a_0)(m_z+m_v)/2 + o(1).   (3)

For identical z=v the lower-degree term is (1−a_0)m_z. Multiplying by the bounded actual normalized opposite field conjugate m_w and taking imaginary or real part preserves the o(1) error pointwise on Ω. After averaging over Θ with 1_Ω, or any uniformly bounded prescribed real multiplier supported on Ω, this is a genuine mixed local-field signed gap localization valid BEFORE any angular cutoff:

    Im(m_z m_v overline(m_w))
      = Im[N^-2 A_{z,v}[χδ] overline(m_w)]
        − (1−a_0)/2 Im[(m_z+m_v) overline(m_w)] + o(1).        (4)

When z=v=w the lower-degree imaginary term is EXACTLY zero pointwise. For distinct heights it is explicitly retained (for real part it may remain nonzero even at equal heights). Centered Herglotz conventions are handled by exact lower-degree expansion, not silent removal of the p_0 term. No upper bound or chirality cancellation for the remaining same-gap-band cubic is inferred from positivity of χδ.

## 3. Physical fixed-origin delayed detector interpretation

For the high-rank two-port tensor contrast of 165b1327, conjugating one insertion by U^k and pairing ±k gives precisely the gap factors e^{±ik(θ_i−θ_j)} in the physical trace Tr(Q B_z Q B_v). Inserting the positive delay weights a_k therefore yields (2) for the exceptional Swap component with the same exact lower-degree endpoint terms. Single-cycle and same-site contributions must remain subtracted exactly as in the logdet detector. This is a spectral/physical auxiliary probe delay, not a random clock inside the source root reindex. The true pulse perturbation is still evaluated at the same fixed U and the same common angular origin; Ω need not be smoothed or preserved by any new random dynamics.

This reduces the fixed-origin opposite-field mixed cubic to the Gaussian shrinking angular near-band profile at δ=(log N)^−b for any fixed b<1/2, plus explicit lower-degree mixed quantities. It is not a hard micro gap cutoff or a bound at δ≈1/N (which the actual short moment estimate cannot reach). A commutator with U has small factor on this shrinking strip, but microscopic resolvents amplify precisely the gaps Δ≈1/N, so the remaining coherent near-band current is the missing native phase-sensitive estimate. No BGS universality or J2 value follows.
