# Mesoscopic entropy and Fisher defects of the frozen spectrum have matching orders, including after common rotation

Let X_N~Q_N select a CUE spectrum and then **freeze** it. Heat this fixed source by genuine unitary Brownian motion, with microscopic age s and physical t=4π²s/N. Write H_s(x), I_s(x) for full class entropy/Fisher relative to CUE, in spacing-one coordinates for Fisher; bars indicate an independent uniform output rotation. Every result below holds along **every** 1≪s=s_N≪N, including arbitrarily slowly diverging s or N/s. These are conditionally frozen spectra, not a resampled equilibrium source when computing H or I.

Set a=1/(4π²), b=1/12, L=b/a=π²/3. With probability tending to one over the source, in the usual liminf/limsup-in-probability sense,

    a−o_P(1) ≤ s bar H_s(X_N)/N ≤ s H_s(X_N)/N ≤ b+o_P(1),                       (1)
    2a/(√L+√(L−1))²−o_P(1) ≤ s² bar I_s(X_N)/N ≤ s² I_s(X_N)/N ≤ 8b+o_P(1).     (2)

The corresponding normalized means satisfy the same liminf/limsup inequalities. Thus neither the typical global **specific** Fisher s⁻² nor the specific entropy s⁻¹ of these genuine frozen-source laws can be improved in order. The constants bracket the scales; **no exact Shannon or Fisher asymptotic coefficient is claimed**. The first lower bound in (1) in fact survives *any sample-dependent or randomized common output rotation*, even one tailored to each heated spectrum and the frozen input. Such rotations need not preserve absolute continuity or admit a later-time heat evolution; no upper bound or de Bruijn derivative is asserted for them. The estimates transfer to the projective classes of genuine density-one compatible late returns at the same age; they do not prove a one-step BGS law.

## An invariant many-mode entropy test with only a logarithmic cost in the observed bandwidth

For an arbitrary law P on N-point circle spectra put h_k=E_P p_k, p_k=Tr U^k. For every integer M≥1, 0<δ≤1, and every ν obtained by rotating a P-sample by one arbitrary (possibly sample-dependent) common angle,

    D(ν||Q_N) ≥ Σ_{k=1}^M sinc²(kδ/M)|h_k|²/k − log(π M/δ).                      (3)

Without the unknown rotation the penalty and sinc factors can both be removed. This is purely finite dimensional and holds for singular P or ν as an extended entropy inequality.

First, for every complex finite vector c=(c₁,…,c_M), the CUE trace Laplace bound is

    E_Q exp[2 Re Σ c_k p_k] ≤ exp(Σ k|c_k|²).                                      (4)

For clarity, specialize the graded symmetric-function Hilbert space where the Schur basis is orthonormal and the monomial power sums p_λ have squared norm z_λ=Π_k k^{r_k}r_k!. Specialization to N unitary eigenvalues is a contraction into L²(Q_N): Schur functions of length>N vanish and the remaining unitary characters are orthonormal. This is just finite-dimensional Weyl/Schur orthogonality in each degree and scalar rotation between degrees. For the exponential of Σ c_k p_k, expand by multinomial coefficients: its squared unrestricted norm is Π_k Σ_{r≥0}(k|c_k|²)^r/r!. Polynomial truncations converge to the exponential on the finite torus (e.g. ordinary exponential partial sums converge uniformly at fixed N,M,c), and in the symmetric-function space by the positive convergent norm series. This proves (4), a standard strong Szegő upper bound; it does not assert Gaussianity of all traces when M grows.

Define F(U)=log∫ exp[2 Re Σ c_k e^{ikφ}p_k(U)]dφ/(2π). It is invariant under every common rotation; Q_N and (4) give log E_Q e^F≤Σ k|c_k|². In E_P F restrict the integral to |φ|≤δ/M, then apply Jensen *within this arc*. We obtain E_P F≥log(δ/(πM))+2Re Σ c_k h_k sinc(kδ/M). Since E_ν F=E_P F, the entropy variational inequality D≥E_ν F−log E_Q e^F, optimized at c_k=bar h_k sinc(kδ/M)/k, proves (3). There is no union bound over all N microscopic locations, no assumption of independence of the rotated output and its angle, and no loss of order log N when only M modes are tested.

## Many conditional means carry extensive information at the physical bandwidth 1/t

Now let h_k(x)=P_t p_k(x) denote the exact unnormalized heat expectation. For k≤N, the Weyl alternant identity p_k=Σ_{l=0}^{k−1}(−1)^l s_{(k−l,1^l)} and heat multipliers

    exp[−kt/2−t k(k−1−2l)/(2N)]

hold in L²(Q_N); derive them by lifting one of the k possible edge columns through k Fourier levels and reordering the new alternant. Equivalently these are the known character/first-mean formula of [TRACE2488](../../mathematics/fixed-map/registration_trace_2488.md); we do not claim a new scalar trace identity. Character orthogonality therefore gives the dimensionwise estimate

    E_Q |h_k(X)−e^(−kt/2)p_k(X)|²/k ≤ e^(−kt) [exp(t k²/(2N))−1]².              (5)

Take A_N→∞ slowly enough that A_N²/(Nt)→0 and log A_N=o(1/t). Such a choice always exists since t→0 and Nt=4π²s→∞ (for example min((Nt)^{1/4},exp(1/√t))). Put M=floor(A_N/t); then 2M≤N eventually, and all errors in (5) have a common multiplicative o(1) bound over k≤M. The exact low-degree Haar moment identities imply E|p_k|²=k, Var(|p_k|²/k)=1 and Cov(|p_k|²/k,|p_l|²/l)=0 for k≠l, k,l≤M: the degree in a product p_k p_l of two positive powers is at most 2M≤N, so its Schur norm is its unrestricted power-sum norm. Consequently

    t Σ_{k≤M} e^(−kt)|p_k(X)|²/k → 1 in L²(Q_N).

Its mean is tΣe^(−kt)→1 and its variance is ≤t²Σe^(−2kt)=O(t). By (5), the expected squared norm of the difference between the two weighted vectors (h_k/√k)_{k≤M} and (e^(−kt/2)p_k/√k)_{k≤M}, multiplied by t, is o(1). Cauchy–Schwarz and the uniformly bounded expected scaled norms then give

    t Σ_{k≤M} |h_k(X)|²/k → 1 in L¹(Q_N).                                      (6)

This is an estimate on *conditional* means of true heat in many modes simultaneously. It is not the scalar compensation (1) of a single zero-prefix comparator.

Choose e.g. δ=√t for small t. All sinc² factors in (3) are then ≥1−O(t), and t log(πM/δ)→0. By (6), the right side of (3) times t converges to one in L¹, giving the in-probability and expectation lower in (1), even for the adversarial rotations stated there. The upper uses exp H_s(x)≤f_{2s}(x,x) and its Q_N-mean Z_N(2s) from the [canonical heat trace theorem](fermion_heat_trace_two_quenched_relaxation_scales.md). There log Z_N(2s)∼N/(12s); use Markov with exponent r_N→∞ but r_N=o(N/s) for the probabilistic bound, and Jensen for the mean. This gives (1).

## From the entropy scale to pointwise-in-age Fisher lower bounds

The true radial entropy satisfies dH_u/du=−I_u/2 in microscopic time, with I_u nonincreasing (also after uniform common rotation, since this commutes with the semigroup). For any fixed B>b/a,

    I_s ≥ 2[H_s−H_{Bs}]/[(B−1)s].

Apply (1) at both ages (still mesoscopic) with the same frozen source, and likewise after the rotation. The constant in front of N/s² is at least 2(a−b/B)/(B−1). Maximizing over B gives B=L+√(L(L−1)) and the first constant of (2). For the upper use I_s≤4H_{s/2}/s, giving 8b; convexity of Fisher under scalar-rotation mixture gives the middle ordering. The same inequalities under expectation use (1)'s mean bounds directly, without inferring expectation convergence from a probability estimate. In this regime H→∞ while H/N→0 and I/N→0 in probability, even after uniform root mixing. The high-entropy defect is not an entropy per particle bounded below at fixed positive scale.

## Native compatible spectra

At each fixed N positive-time relative H,I of a frozen spectrum and their common-rotation versions are continuous functions on projective class space (Haar-relative smooth positive class heat and bounded derivatives on compact tori). The invariant-test RHS of (3), with h_k=P_t p_k, is likewise a continuous scalar-invariant function. Transfer continuous cutoffs between the good bounds in (1)–(2) and slightly enlarged tolerances by the literal [TRACE536](../../mathematics/fixed-map/physical_native_bloch_algebraic_literal_haar.md) joint equidistribution of actual (twist,return class) as the clock→∞ at each fixed N. Dividing the base torus into a fine finite grid bracket yields uniformity over rectangles with arbitrarily prescribed positive minimum width as in the two-scale companion. Therefore the same probability inequalities and the simultaneous adaptive-rotation lower witness hold for the frozen returns at every sufficiently late clock. Thresholds depend on N and widths, not polynomial-time bounds. No transfer of the unbounded means over arbitrary twist rectangles without extra care, and no conclusion for the original one-step/no-heat problem.
