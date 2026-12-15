# The full position-diagonal frame at the literal kick

**BGS-TRACE-750.** Let V_N=Ad_{U_N} in normalized Hilbert--Schmidt space and P_N
be the orthogonal projection onto all traceless position-diagonal
operators. There is no spatial-frequency cutoff. All limits are along
odd N at the fixed kick τ=10^-80 and zero boundary phase.

**Theorem.** Uniformly in the center of every angular arc I_N with
width tending to zero, the adjoint spectral projector E_N(I_N)
satisfies
`||E_N(I_N) P_N||_(2→2) → 0`.
In particular the physical eigenbasis mixing matrix
B_N[x,j]=|ψ_j(x)|² obeys
`||B_N−J_N||_(ℓ²→ℓ²) → 0`,
where J_N has entries 1/N. The estimate is uniform over all choices
of eigenbasis, including exact degeneracies. It also holds for bases
obtained by arbitrary rotations inside spectral clusters contained
within arcs of width tending uniformly to zero.

For every growing interval length H_N, uniformly over starting clocks
and Hilbert--Schmidt unit outputs Y, the average of
`||P_N V_N^m Y||²` on any such interval tends to zero.
This means decorrelation, in the operator-norm sense, between an
arbitrary grid position test and an arbitrary labeled eigenstate test.
It does not give relative control of each eigenstate at each position,
total variation independence, a form-factor estimate, or Sine₂.

## Fixed-short-lag compressions
On position diagonals the compression of V_N^k is exactly the
matrix [|U_N^k(y,x)|²], so P_N V_N^k P_N is its mean-zero compression.
For each fixed k≥1, the stated fixed-gap input of [TRACE-481](physical_native_forward_position_distortion_20261211.md) gives
operator-norm convergence of this entire matrix to the sampled
kernel [k_k(y/N,x/N)/N]. This kernel describes the position
coordinate of the physical classical iterate with uniform initial
momentum. Momentum reflection used in TRACE-481 leaves position
unchanged. Embed the grid as step functions in L² of the circle.
Continuity of k_k gives operator-norm convergence of the sampled
kernel to its integral operator, because their step-kernel
difference tends uniformly to zero. The embedding preserves the
constant function and hence the centering. The Koopman or transfer
orientation affects only the adjoint, not the norm.

The exact same fixed F enters [TRACE-112 (2)–(5)](displacement_density_trace_bound.md). Its anisotropic
matrix R has weights w_(a,0)=1 for every horizontal Fourier label.
Hence the classical position transfer is the corresponding
horizontal compression of R_perp^k (or its adjoint), with
norm computed in the unweighted position L². To justify this
despite unbounded global weights, use finite compressions exactly
as in TRACE-112 (5): all intermediate ratios telescope, and the
two horizontal endpoint ratios equal one. On the weighted side
the powers converge in trace norm, on the Koopman side strongly,
giving equality of each horizontal matrix element and therefore
the compression. For the unperturbed cat R0,perp^k has zero
compression between nonzero horizontal modes, since (L^T)^k(a,0)
has nonzero vertical coordinate for every a≠0 and k≥1.
The trace-norm telescoping bound of TRACE-112 consequently gives
`limsup_N ||P_N V_N^k P_N|| ≤ ε_R kϑ^(k−1)`,
with ε_R<10^-56 and ϑ=1−1/8000. Negative k follow by adjoints.

## Block frame
For fixed integer L≥1, the block synthesis from the sum of L copies
of the range of P_N, sending (X_0,…,X_{L−1}) to
Σ_{s<L} V_N^{b+s} X_s, has Gram matrix with identity diagonal
blocks and off-diagonal blocks P_N V_N^{t−s} P_N. Its squared norm
is at most
`1 + 2 ε_R/(1−ϑ)^2 + o_L(1)`
by Schur and the fixed-lag bounds, uniformly in the integer b.
For any unit Y its adjoint yields the sum of the L squared
position-output norms for those consecutive clocks (replace b
by the corresponding reverse endpoint if needed). Split any
interval of length H_N into such blocks plus a shorter remainder,
take N→∞ and then L→∞ to obtain the asserted uniform interval mean.

For a moving spectral arc centered at angle θ, use
`A=(1/L) Σ_{s<L} e(−sθ) V_N^s P_N`.
The same synthesis bound gives
`||A||² ≤ (1+2 ε_R/(1−ϑ)^2+o_L(1))/L`.
The modulus of its scalar spectral multiplier is 1−o_L(1)
on the entire shrinking arc, uniformly in θ. Therefore
limsup ||E_N(I_N)P_N||² ≤ (1+2 ε_R/(1−ϑ)^2)/L; take L→∞.

To obtain B_N−J_N, synthesize diag_ψ(g) from a centered label
vector g. This is an isometry using normalized ℓ² and normalized
HS, and its image lies in the exact commutant. The readout P_N
is B_N g, giving the desired operator norm. For approximately
spectral bases let the clusters span mutually orthogonal spectral
subspaces, each in an arc of diameter ≤δ_N→0. All their block
diagonals lie in the adjoint spectral differences of radius δ_N
about zero, so the same reasoning applies. For a spectral projection
of rank r the normalized spatial variance around r/N is bounded
by o(1)(r/N)(1−r/N), not a pointwise small-rank comparison.

The finite replay `computations/verification/replay_native_full_position_frame.py` gives 8,186 exact rational checks (ordinary
and Python -OO agree) of the centered block identity using dense
rational orthogonal operators and the nonzero transverse bare
Fourier graph. This is a finite identity check, not a proof of
the asymptotic fixed-gap inputs or the spectral theorem.

## Scope and comparison

For centered real grid functions f and centered eigenstate-label functions g,
the comparison bounds the absolute joint correlation
`|N^-1 Σ_{x,j} (|ψ_j(x)|²−1/N) f_x g_j|` by
`o(1)||f||_(ℓ²_N)||g||_(ℓ²_N)`, simultaneously in f,g and in the
eigenbasis. This is maximal-correlation independence, not joint
total-variation or pointwise relative weights.

The older [TRACE-434](physical_single_state_spectral_measure.md) bound on
individual position probabilities does not bound this maximal correlation:
doubly stochastic matrices uniform within two disjoint growing diagonal
blocks have tiny entries and unit centered operator norm.
Earlier [centered Clifford spectral separation](physical_uniform_centered_all_clifford_2026-12-04.md)
concerns individual Clifford observables, not arbitrary superpositions in
a whole untruncated diagonal algebra. No literature-priority claim is made.
The theorem does not put the scalar direction into the
[TRACE-749 marked frame](physical_native_marked_log_frame.md) or bound
the unmarked form factor.
