# Coherent amplitudes inside actual structural charge blocks: a simultaneous Schmidt budget

At the literal native N=41^n, τ=10^-80 use the true two-positive winding
square and the near-invariant equal-rank pair P,P′ of rank d, loss
ε=1−Tr(P′Ψ(P))/d, in the predecessor's exact structural charge theorem
2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24
(sections 1–3, theorem (1),(2)). At its true transported fibre take
the resulting E and charge blocks E_j; add as one extra block the
orthogonal remainder E−Σ E_j if nonzero. Discard zero blocks. Put
p_j=d_j/d with d_j=rank E_j, K=#blocks≤floor(N^(1/12))²+1,
and Δ=Σ_{a=1,2}||Tr_{other}(E/d)−I/N||_1=O(√ε). Let
F_r(ψ) denote the largest squared overlap with a unit vector of Schmidt
rank ≤r, with F_0=0: equivalently the sum of the r largest squared
Schmidt coefficients. In particular every finite superposition of r
product amplitudes has Schmidt rank ≤r, even with both sets of local
factors nonorthogonal and extremely ill-conditioned.

**Main result.** There is a pure orthonormal basis {ψ_{jβ}} of E made up
of bases inside the true charge blocks and the remainder. For the
*same* choice of basis, all integers 0≤r_{jβ}≤N, even chosen after examining
all vectors with all local factors and coefficients tailored separately,
satisfy
$$
 \frac1d\sum_{j,\beta} F_{r_{j\beta}}(\psi_{j\beta})
 \le \min\left(1,\Delta+2\sqrt{
       \frac1N\sum_j\frac1{d_j}\sum_\beta r_{j\beta}}\right).
 \tag{1}
$$
In particular at ε=o(1), for any fixed η>0 and any Schmidt-rank budget
r≤N^(5/6−η), the averaged best squared overlaps are o(1). A proportion
1−o(1) of all basis vectors from the genuine retained blocks, not merely
of hypothetical random states, is then asymptotically orthogonal to
*every* unit vector of rank ≤r (Markov with a vanishing threshold).
More precisely for arbitrary r the bound is Δ+2 sqrt(Kr/N).
For natural-log one-leg Schmidt entanglement entropy S(ψ),
$$
 \frac1d\sum_{j,\beta} S(\psi_{j\beta})
 \ge \log N-H(p)-4-\Delta\log N,
 \qquad H(p)=-\sum_j p_j\log p_j. \tag{2}
$$
As H(p)≤log K≤(1/6)log N+o(1), subtracting at most
e_N log N for the remainder of relative rank ≤e_N in 2f8b gives
the 5/6 leading coefficient on the retained true charge packets
(normalized here by d). For all allowed signed true clocks
|s|≤(log_λ N)/100, the simultaneously transported basis has the
*same* Schmidt coefficients, hence the identical (1),(2).
Moreover the original and transported charged-label leakage estimates
of 2f8b hold on average over exactly this basis: summing expectations
over a block basis gives its trace. This is a joint statement in the sense
of one common basis and uniform averaged bounds at each time, not an
individual simultaneous high-probability localization claim over all times.

**Independent arbitrary-basis constraint.** For *any* orthonormal basis
φ_1,…,φ_d of E (even mixing charges) and any adaptive individual rank
budgets R_h,
$$
 \frac1d\sum_h F_{R_h}(\phi_h)
 \le \min(1,\frac1N\sum_h R_h+\tfrac12\|\rho_1-I/N\|_1).
 \tag{3}
$$
Indeed take the union span of the leading left Schmidt spaces selected
for each φ_h, with projection T, rank T≤Σ_h R_h. The left side is ≤Tr(Tρ_1)
for ρ_1=Tr_2(E/d), and the bound follows by the positive-part trace
formula. In particular every basis has a lower entropy floor
(log(N/d))_+−1−(Δ/2)log N, by the rank-tail integral below with common
thresholds r=floor((N/d)e^(-s)) when d≤N. At d≥N one cannot infer
5/6 extensive entanglement in *every* basis merely from flat marginals;
the span of |i⟩⊗|i⟩ has an entirely product basis with both marginals
exactly flat. This abstract negative is not asserted invariant under the
physical channel.

**Proof of the simultaneous, rank-adaptive statement.** The following
argument is finite and applies to any decomposition E=⊕ E_j whose
normalized parent has the stated marginal errors. Write
G_a=1_[0,2/N](ρ_a) and G=G_1⊗G_2. On {x>2/N}, x≤2(x−1/N);
therefore Tr[(I−G)E/d]≤Δ. For
D_j=G E_j G/d_j with marginals D_{j,1},D_{j,2}, one has
0≤D_{j,a}≤2I/(Np_j), Tr D_j≤1. For example after projection on the
other subsystem and partial trace, positivity and cyclicity on that
subsystem give Tr_2(G E_j G)≤G_1 (Tr_2 E) G_1. It is not necessary
that the G E_j G remain projections or orthogonal.

Choose an auxiliary Haar-distributed basis of each E_j, solely as an
existence argument. For one of its columns ψ put v=Gψ (not renormalized),
ρ(v)=Tr_2 |v⟩⟨v|. The finite Haar sphere second moment on rank d_j is
(E_j⊗E_j)(I+Swap)/(d_j(d_j+1)). This identity follows by unitary invariance
on the symmetric square and normalization (or the elementary fourth
moments in any orthonormal coordinate basis). Applying G⊗G and contracting
with the first subsystem swap gives exactly
$$
 \mathbb E\operatorname{Tr}\rho(v)^2
    =\frac{d_j}{d_j+1}
       [\operatorname{Tr}D_{j,1}^2+\operatorname{Tr}D_{j,2}^2]
    \le \frac4{Np_j}.
$$
This remains valid for d_j=1 and singular G; there is no assumption of
randomness in the physical dynamics. Summing expectations fixes a
deterministic simultaneous choice of bases with
T=(1/d)Σ_{jβ} Np_j Trρ(Gψ_{jβ})²≤4. The averaged omitted norm
(1/d)Σ[1−||Gψ||²]≤Δ is independent of basis choice.
When a normalized vector ψ is identified with its coefficient matrix,
the projected v is left and right multiplication by contractions
(G_1 and the transpose of G_2). Its individual squared singular values
are consequently ≤the corresponding squared singular values of ψ,
by the elementary singular-value minimax formula. The loss of leading-r
mass F_r(ψ)−F_r(v) is therefore ≤their **total** mass difference
1−||v||², with no square-root or dimension loss. On the other hand
F_r(v)≤sqrt(r Trρ(v)²) by Cauchy. Averaging this over jβ with weights 1/d
and inserting Np_j in the two Cauchy factors gives (1). The basis was
fixed by T, independently of any rank budgets.

To deduce (2), for each basis vector sample an index i with probability
equal to its i-th squared Schmidt value λ_i in decreasing order. Then
λ_i≤1/i and S(ψ)≥E log i. With (j,β) uniform, integrate the positive
part of log(Np_j)−log i: at s≥0 the event log(Np_j)−log i>s has conditional
probability at most F_{floor(Np_j exp(−s))}. The bound (1) gives at most
Δ+2 exp(−s/2) after averaging, because Σ_j Np_j exp(−s)=N exp(−s).
It vanishes for s≥log N. The integral is at most Δ log N+4, whereas
E log(Np_j)=log N−H(p), proving (2). The analogue following (3) uses
Σ_h floor((N/d) exp(−s))/N≤exp(−s), whose integral is 1.

**Boundaries.** No high-rank subspace is presumed to exist except under
the hypotheses of the prior structural implication; E=I is allowed.
No hierarchy of product approximations to the original Floquet trace is
assumed. This addresses amplitudes of true charge-respecting bases and
their actual short-time propagation, not arbitrary superpositions inside
one packet, the unique eigenvectors of an unrelated operator, signed trace
cancellation, or a full BGS result.
