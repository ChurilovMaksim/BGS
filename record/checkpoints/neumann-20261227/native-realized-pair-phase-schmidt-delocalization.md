# Deterministic phase-window control of operator-Schmidt concentration and its actual nonpair near-mode consequence

**Short companion, no new spectral gap.** The actual four-distinct near-common-charge vectors of `native-quantum-nonpair-joining-near-charge-realization.md` SHA256 `7ec1ecb221aae7e91ace4aa955be359abb5e6e2688f2463bfd645b243f130cc2` have diffuse paired-clock angle law. An elementary deterministic phase-window inequality shows this implies vanishing largest operator-Schmidt coefficient, without assuming any logarithmic/polynomial decay of their common residual, common frame estimates, or a full collective gap. It is not a replacement of TRACE1302's delocalization theorem under different hypotheses (that source does not assume an already diffuse individual paired-clock phase law).

Let A,C be any opposite-sign pairing of the true four endpoint legs into two one-copy adjoint factors. More generally consider arbitrary finite Hilbert spaces K_A,K_C, unitary Q_A,Q_C, a unit X∈K_A⊗K_C and arbitrary unit phase z. Put r=||(Q_A⊗Q_C−z)X|| and ρ=Tr_C |X><X|. Choose H≥1 integer and partition the circle into H equal half-open arcs of width 2π/H. Let P_b be the spectral projections of Q_A into these arcs and p_H=max_b Tr(P_bρ). Then with numerical absolute C,

    ||ρ||_op ≤ C p_H + 2H r.                                (1)

The bound is uniform in both Hilbert dimensions, in phase z, in arc offset (choose any partition), and in multiplicities of Q_A.

Proof. Let the bilateral triangular dephasing channel at length H be

    M_H(ρ)=∑_{j=−H+1}^{H−1} (H−|j|)/H² · Q_A^j ρ Q_A^{−j}.

Unitary telescope and pure state trace difference ≤2 vector difference, followed by partial trace, give ||Q_A^jρQ_A^{−j}−ρ||_1≤2|j|r for both signed j (spectator conjugation cancels and phase ignored). Thus ||M_H(ρ)−ρ||_op≤||M_H(ρ)−ρ||_1≤2Hr. In eigenbasis of Q_A, with phases θ_u, the dephasing matrix entries are

    M_H(ρ)_{uv}=K_H(θ_u−θ_v) ρ_{uv},
    K_H(t)=|H^-1 ∑_{a=0}^{H−1} e^{iat}|².

This is the normalized positive Fejer kernel of bilaterally triangular coefficient weights. For bins b,c of circular index distance m=min(|b−c|,H−|b−c|), all phase differences have circular distance at least 2π(m−1)/H when m≥2. The elementary geometric sum and |sin(t/2)|≥dist_circle(t,0)/π imply K_H(t)≤C/(1+m)² (use trivial ≤1 when m=0,1). Positivity of ρ gives |ρ_{uv}|²≤ρ_{uu}ρ_{vv}. Therefore the bin block P_b M_H(ρ) P_c has squared HS norm ≤C²/(1+m)^4 · Tr(P_b ρ)Tr(P_cρ), hence op norm≤C p_H/(1+m)². Schur test on the matrix of block norms (at most two bins at each circular distance m>0) gives ||M_H(ρ)||_op≤C' p_H. This proves (1), including H=1. No random signs, scalar phase quotient, or spectral separation is needed.

For the actual X_N or either separate projected Y_N (near-zero four-distinct nonzero charges) or Z_N (true zero-centered broad complement), the full Floquet angle law Haar({θ_1+θ_2−θ_3−θ_4=0}) implies the single-pair clock Q_A angle distribution Haar circle, by the nontrivial character θ_out−θ_in on this additive subgroup. Thus for each fixed H all H spectral bin probabilities converge to exactly 1/H (boundary has Haar mass zero), including arbitrary shifted fixed bins. Their common-clock residual r_N→0 by the actual construction. Apply (1) with H fixed first, take N→∞ and then H→∞. It follows

    λ_max(ρ_{A,N}) → 0,

for each of the two opposite-sign pairings. Equivalently the squared largest operator-Schmidt coefficient vanishes, and Schmidt rank tends to infinity (as trace ρ=1). Even more, every subspace of rank ≤K fixed in the one-pair operator space has marginal mass ≤K λ_max→0, independently of how that subspace is chosen with N. This is actual native spreading in both operator-Schmidt groupings, not simply one-leg marginal flatness or repeated-label elimination. It strengthens the description of those qualitative near-modes and confirms they cannot be caught by fixed bounded-rank coercive statements. It gives no quantitative uniform entanglement rate for these constructed sequences, no gap for arbitrary phase-diffuse vectors, no full growing-winding frame control, and no pin/BGS inference.
