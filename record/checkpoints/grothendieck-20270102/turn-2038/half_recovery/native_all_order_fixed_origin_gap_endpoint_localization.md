# Actual fixed-order shrinking gap endpoint Ward on common-origin compact events

This generalizes547d98c3 to any fixed number q of positive local Herglotz/resolvent fields, with arbitrary bounded products of other actual fields held as targets. It is an exact Fourier endpoint localization on the actual deterministic spectrum before any angular cutoff, using native short traces. It removes no microscopic same-band dynamical obstruction.

Let z_i=e^{-s_i/N}e^{-iΘ+ i b_i/N} (fixed positive heights and bounded microscopic offsets), B_i(θ)=z_i e^{iθ}/(1−z_i e^{iθ}), m_i=N^-1 Tr B_i. Let Ω be any common-origin event with |m_i|≤C for all active inputs and all target fields that will be multiplied. Fix q independent of N, δ=δ_N→0 with δ^-2=o(log N), and normalized Gaussian angular profile χδ(Δ)=Σ_k a_k e^{ikΔ}, a_k=e^{-δ²k²}/Σ e^{-δ²k²}. Define finite-spectrum star-gap product

    A_q[χδ]=N^-q Σ_(i_1,...,i_q) [∏_(j=1)^q B_j(θ_{i_j})] [∏_(j<q) χδ(θ_{i_j}−θ_{i_q})].

Multiplicity included. Expanding absolutely convergent Fourier series in the gap weights yields the exact product identity

    A_q[χδ] = Σ_(k_1,...,k_{q-1}) (∏_(j<q)a_{k_j}) ∏_(j=1)^q [N^-1 Tr(U^{k_j} B_j)],
    k_q=−Σ_(j<q)k_j.                                    (1)

The notation B_j in trace denotes z_jU(I−z_jU)^−1. For all integer k use the exact resolvent endpoint formulas:

    z_j^k N^-1 Tr(U^k B_j)= m_j + b(k) + E_{j,k},
    b(k)=1_{k<0},  E_{j,0}=0,
    E_{j,k}=−N^-1Σ_(l=1)^k z_j^l p_l for k>0,
    E_{j,k}=+N^-1Σ_(l=1+k)^(-1) z_j^l p_l for k<0.

The zero term N from p_0 is exactly the integer b(k), not an error. On |k|≤c log N the true native short trace bound gives |E_{j,k}|≤Cρ_1^|k|/N, uniform in Θ and fixed heights. Since Σ_j k_j=0, the common origin phases in ∏ z_j^-k_j cancel exactly; the remaining height/offset factor is 1+O(Σ|k_j|/N) for all these short modes. On Ω with bounded m_i, expanding the finite product in (1), the difference from ∏_j(m_j+b(k_j)) is bounded by a fixed finite sum of terms ≤C_q N^-s exp(C_q Σ|k_j|) with s≥1, plus the small height factor (absorbed by the same bound). The normalized Gaussian expectations of exp(C_q Σ|k_j|) are ≤exp(C'_q/δ²) by independent Gaussian sums and |k_q|≤Σ_(j<q)|k_j|. Hence low-mode total error o(1) uniformly pointwise on Ω. For modes with some |k_j|>c log N (including dependent k_q), at least one independent |k_l|>c logN/(q−1); their Gaussian tail is exp(−c'_q δ² log²N). Each normalized Tr(U^k B_j)≤C N for all signed k by resolvent op norm and dimension. Thus a fixed q polynomial factor N^q is safely paid by that tail. The comparison polynomial is bounded on Ω and its tail likewise negligible.

Therefore on Ω uniformly pointwise,

    A_q[χδ] = E_(k_1,...,k_{q-1} iid a)[∏_(j=1)^q (m_j+b(k_j))] + o(1).

The explicit polynomial on the right is monic in the full product ∏ m_j, with lower-order coefficients finite probabilities of prescribed integer sign patterns under the Gaussian law and k_q-dependent sum. No approximation of these coefficients is needed; they are COMPUTABLE scalar constants depending δ,q, not spectral data. In particular

    ∏ m_j = A_q[χδ] − Σ_(nonempty S⊂[q]) Pr{k_j<0 for all j∈S} ∏_(j∉S) m_j + o(1).   (2)

The all-S constant is zero because all k_j cannot be strictly negative under zero sum. For q=2 the two singleton probabilities both (1−a_0)/2, reproducing547d98c3. Centering via m+1/2 is handled by exact polynomial expansion, not silent removal of the zero-clock endpoint. All lower-degree terms cancel if each active variable is replaced by a difference of two heights at the same origin: apply finite differences separately in every input of (2), and any term missing that variable vanishes. This yields a pure shrinking gap localization for arbitrary fixed products of height differences, with no lower-degree correction.

Multiply (2) by any bounded product of opposite local fields on Ω, take real/imaginary part or arbitrary bounded Ω-supported multiplier, then average the actual uniform origin. This procedure never requires the cutoff to commute with Fourier clock balance: the endpoint identity is already exact at each origin. The all-order physical pulse tensor detector6863a9ce supplies independently a fixed-origin exact response representation of these monomials; (2) imposes a shrinking Gaussian angular band plus explicit lower-field subtractions. Neither theorem proves native microscopic same-band stationarity. Arbitrary q growth, hard microscopic cuts and Sine2/J2 closure remain absent.
