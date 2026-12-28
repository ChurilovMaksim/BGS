# The true zero-twist structural charge instrument shadows a single classical trajectory

Let U_N on the literal distinguished fibre, N=41^n, τ=10^-80, have the
genuine Gaussian anti-Wick positive charge POVM M obtained by h(z), and
let F be the underlying physical torus map, hF=Lh. Fix 0<a<K0 of
TRACE1308, 0<b<a/3, with b+a/8<1/2 (the given K0 is near 1/2).
Set T=floor((a/8)log_λ N), fine mesh η=1/floor(N^a) and coarse mesh
w=1/floor(N^b). There is **one translated coarse grid** of side w and
ν>0 independent of N, valid at every signed integer time |s|≤T and for
every schedule below. Use the actual Lüders instrument (one Kraus
sqrt(M(C)) per observed coarse cell C, not a reset instrument). In the
Heisenberg picture its isometry at s has Kraus
J_{C,s}=U_N^-s sqrt(M(C)) U_N^s. Sequential readings are equivalent
to true physical propagations by the signed time differences, undoing
the final physical propagation for an output-state comparison. There
is no randomization of U_N.

With maximally mixed physical input, for **every** finite query schedule
of length r (possibly choosing s∈[-T,T] as an arbitrary function of
all earlier observed cells), the total variation distance between the
whole actual record law and the following classical record law is ≤
C(r+1)N^-ν: draw **one** uniform continuous point x of the physical
phase torus and at each selected s report the coarse cell containing
h(F^s x)=L^s h(x). There is no independent resampling after a reading.
This controls all history events or bounded functions at once, not just
a fixed low-order correlation. In particular any shorter record or
different schedule is approximated with the same constants; for
r≤N^(ν/2) the error is inverse power. Repeated or reversed clocks
are allowed but their absolute dates stay inside the stated true
logarithmic corridor. For monotone physical observations one can simply
restrict to monotone schedules.

There is also a coherent finite implementation estimate: one common
orthogonal partition of the actual one-body Hilbert space, with
deterministic coarse cell labels at every time, approximates the whole
coherently recorded history isometry in normalized HS norm by
C r N^-ν, including coherent classically-controlled time choices.
This implies a purification-norm bound when the physical marginal is
I/N (or a further factor sqrt(C0) if it is bounded by C0 I/N).
It does not assert that a coherent purification of a classical record
is a separable state, that an arbitrary physical input has the uniform
classical law, or that all Kraus realizations of the same POVM have
the same backaction.

**A single good grid.** Use the actual one-body fine packets R_j from
0a5d61a46f5f8ae6747e426e8b83c51facdfd9d75bb2b88c3a06527a975bc643,
center t_j and fine charge cell C_j. Their ranks p_j=Tr R_j/N sum
to 1−O(N^-κ), and Σ_j |p_j−tr M(C_j)|=O(N^-κ). In its proof, every
unit vector in R_j, after any true |s|≤T, puts 1−O(N^-κ) of its actual
M-law in B(L^s t_j,d0), d0=N^(-a/3), before or after period-centre
deletion. An initially omitted or recurrent cell needs no assignment at
positive rank. Choose
D0=C(d0+λ^T η+λ^T N^-1/2).
A random translate of the *coarse* grid puts the point L^s t_j within
D0 of a cell boundary with probability O(D0/w). Sum over s and over j
with weights tr M(C_j), which sum to one: one fixed translate has total
weight of fine cells bad at **some** time ≤C(2T+1)D0/w=O(N^-κ′).
This also bounds their total p_j mass up to O(N^-κ). The last summand
of D0 is for coupling the native tracial mesh to physical area, using
the genuine forward 1/2-Hölder property of h. The assumptions on b
give an inverse power for all three terms. For all good j and all
s label f_s(j) the single coarse cell containing the ball about L^s t_j.
Put the sum of discarded and bad projections in a common remainder
R_*, trace fraction O(N^-κ′′), with any deterministic fallback cell label
per s. The good R_j and R_* form a complete orthogonal partition.
Comparing the random hidden fine label (drawn with probabilities p_j and
the leftover rank) to a uniform physical point costs O(N^-κ′′) TV for
the *entire* sequence of potential outputs at all s: couple the native
physical grid point z to a uniform point x of its equal-area square, and
let j be the fine bin of h(z). The law of this j is exactly tr M(C_j).
Whenever it is good, h(z) is within Cη of t_j, h(x) within CN^-1/2 of
h(z), and exact hyperbolic transport puts L^s h(x) in the selected label
simultaneously for all s. Coupling of the fine label by total variation
plus the bad-cell weight accounts for all exceptions at once. This
comparison is preserved under any record-dependent choice of times.

**Coherent measurements versus commuting histories.** Define
F_{C,s}=Σ_{j:f_s(j)=C}R_j with the remainder included according to
its fallback label, a complete PVM at every s, all commuting.
For positive E_{C,s}=U^-s M(C) U^s and tr=Tr/N,
Σ_C tr(F_{C,s}E_{C,s})≥1−u_N, u_N=O(N^-κ′′), because every vector in
each good R_j obeys the required actual local bound. For the coherent
label-writing isometries A_s=Σ_C |C⟩⊗sqrt(E_{C,s}) and
B_s=Σ_C |C⟩⊗F_{C,s},
$$\|A_s-B_s\|_{2,N}^2
  =2-2\sum_C\mathrm{tr}(F_{C,s}\sqrt{E_{C,s}})
  \le 2u_N.$$
For a fixed schedule telescope composed isometries, taking actual maps
after the replaced stage and **ideal** ones before it. The ideal
preceding branch maps F_H are mutually orthogonal projections, products
of labels selected adaptively, summing to I. For an adaptive selection
s_H the squared norm contribution at that replacement is
$$
 \sum_H\mathrm{tr}[F_H(A_{s_H}-B_{s_H})^*
                (A_{s_H}-B_{s_H})F_H]
 \le\sum_{s=-T}^T\|A_s-B_s\|_{2,N}^2\le 2(2T+1)u_N,
$$
by positivity and Σ_{H:s_H=s} F_H≤I. For nonadaptive choices the factor
2T+1 is unnecessary. The later controlled isometries preserve norm
and the entire telescope costs r times the square root (no factor in
the number of possible histories or outcomes). Choose smaller fixed ν
to absorb the logarithm and the classical grid-coupling budget.
The tracial input can be canonically purified; measuring its record
costs at most this vector-norm error in TV by trace-distance contractivity.
For the ideal commuting process the measured record is exactly the
sequence from the hidden projection label. Combining with the preceding
one-trajectory coupling proves the theorem.

**Interpretation.** This is an actual finite-resolution, finite-horizon
multi-time correspondence with quantified measurement invasiveness for a
specific native positive instrument. No arbitrary microscopic measurement
or Heisenberg-time propagation is simulated and no level-spacing law is
deduced.
