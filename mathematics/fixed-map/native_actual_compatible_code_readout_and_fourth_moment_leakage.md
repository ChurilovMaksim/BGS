# Actual Heisenberg-clock returns: polynomial cylinders, fourth moments and extensive decoding failures

Use the literal N=41^n, τ=10^-80 physical map and any fixed band
0<a≤m/N≤b. Uniformly for every such integer m, there is a subset of
genuine distinct m-compatible twists of logarithmic cardinality
$$\log M=H m-O_{a,b,D_0}(m\log\log N/\log N+\log N), \quad H=\log(3+2\sqrt2).$$
The following estimates hold for the actual charted return unitaries
V_ξ=T_ξ* V_{ξ,m} T_ξ on the common physical fibre, and **uniformly after
fixing every index but the very first**. Each such fibre of labels contains
exactly (2R+1)^2 distinct compatible twists, R=floor(BN^(1+10^-62)).
Choose the fixed inflation B of the broad ragged theorem. Neither the
number of code twists nor their entropy is a density assertion inside
all twists.

1. For arbitrary tracial mixed preparations, site-specific postmeasurement
one-way error with any apparatus satisfies e+η≥k_N−O(N^-D0), with
k_N=c(log N)^(-P) as in source 24fe0fb1, η=Σ_i(r_i−1/N)_+.
2. In particular for **any two orthonormal bases** (u_i),(v_j), varying
with clock, N and frozen labels but fixed on the current cell, set
T_{ij}(ξ)=|⟨v_j,V_ξ u_i⟩|². The actual averaged unoriented participation
defect has the following stronger two-direction bound:
$$
 \mathbb E_\xi\,\frac1N\sum_j(1-\max_i T_{ij})\ge k'_N,
 \qquad \mathbb E_\xi\,\frac1N\sum_i(1-\max_j T_{ij})\ge k'_N,
 \tag{1}
$$
where a smaller k′_N=c′(log N)^(-P′) is permitted. Consequently
$$\mathbb E_\xi\,\frac1N\sum_{ij}|\langle v_j,V_\xi u_i\rangle|^4
 \le 1-k'_N. \tag{2}$$
In normalized HS distance from the whole set of phase-permutation
unitaries between the prescribed bases,
$$
 \mathbb E_\xi\min_{M\ \mathrm{monomial}}\|V_\xi-M\|_{2,N}^2
       \ge k'_N.
 \tag{3}
$$
A proportion ≥k′_N/2 of the twists in **every** cylinder has participation
defect ≥k′_N/2 (after decreasing constants). No scalar coefficient or
measurement choice can alter these statements about the propagation
itself. Equation (2) is a summed, basis-dependent fourth-moment
obstruction to near-deterministic routing, not smallness of every entry,
Haar fourth moments, or a full 2-design.
3. Across any number of independent such charted returns (and independent
input symbols) the block and Hamming strong converse of
bd583d4ee7e271f2d7b86b2aceea3fc664eb5d8681006df17247289cabfdfe80 holds,
with local benchmarks at least (k_N−2η_a−O(N^-D0))_+/3. Across
arbitrarily correlated returns with those same marginals the distinct
mixed Shannon theorem of source 6651ffdf49e93479d12dc7a91dafb1693a32c5ebaae0f1e67e26f362a92c8c58
holds, with H(I|J,L)≥Σ_a (k_N−2η_a−O(N^-D0))_+/2 (subtract log d
when a d-dimensional register is read after the label). This includes
one shared actual physical clock/twist and bases of arbitrary tensor degree
in its **Shannon** conclusion, not in its block probability. The labels
in either assertion are freely sampled valid compatible returns, not a
randomization of the single original untwisted evolution. All constants
are uniform over the frozen cylinder, and hence hold for the full uniform
code; a different admissible clock, cylinder and alphabet may be used
at each site.

**Geometric justification.** TRACE2123, exact primary sources
1d143f1f149823af39a39b68b18d1be70621e918ec65875c641c0127bfd50ceb and
a1ee16f7e2a623c550066cbdd981fbe6b9aea5d0fb47f66e7ffc9780013d0860,
sections "Nonconstant spacing, and exact conditional prefixes of the
geometric loop" and "Exact channel transfer and cardinality".
Use its integer balanced label construction with k=1; this is its
geometric prefix approximation, not its k≈log N mixing consequence.
The geometry in 1d143 holds for every integer R≥2. With this fixed larger
B, set g=ceil(2log_λ R+10log_λ log(2N)+C0),
g*=ceil(2log_λ R+(2D0+10)log_λ(2N)+C0), and end guard
G=ceil(2log_λ R+(2D0+10)log_λ(2N)+C1). The first gap alone is g*;
later gaps stay at g. Take maximal span at most m−G. Integer injection,
middle-chart seam comparison, and cardinality of TRACE2123 use the
same enlarged R in both the integer pigeonhole and guard bounds and
are unchanged. More explicitly log M=s log((2R+1)^2),
gH=2log R+O(log log N), and the end guard, the single widened-gap
surcharge and last unused ordinary gap cost O_{D0}(log N). The
finite/infinite error in the original chart is O(N^-D0).
After the global time boost in the source, the first exact factor differs
from Q^{t1} W_h by O(R²(1+g*)λ^-g*), the stable tail costs
O(τR λ^-t1), and the entire exact suffix is a unitary independent of h.
Undo the common boost and include all exterior chart unitaries. Thus
for each frozen suffix one has **fixed** physical unitaries A,C with
$$\sup_{h\in Q_R}\|V_{\xi(h)}-A W_h C\|_{op} \le C_{D_0}N^{-D_0}. \tag{4}$$
The input and output conjugations A,C can be absorbed into the bases,
the positive preparations, and the detector apparatus. No assumption
of a joint law for the exact suffix factors is made; importantly no 1/8
mixing property for the enlarged square is needed in this construction.
Here and throughout D0 is an arbitrary fixed positive choice.

**Readout and fourth-moment transfer.** For every fixed label the trace
norm between either propagated normalized input state is ≤2 times the
op-norm error in (4), by the two-term unitary telescoping inequality.
Hence every fixed candidate decoder's success, including its label-dependent
classical decision rule, differs by O(N^-D0) uniformly; optimize and use the
native mixed-encoding one-way floor. For the first bound of (1) use
uniform basis encodings and measure the output basis. For a route proving
both directions without appealing to reversed dynamics, rank-one input
and output blocks yield a doubly stochastic T and
g=1−Σ_{ij}T_{ij}²/N. For each stochastic row (or column) x,
1−max x ≤1−Σx²≤2(1−max x), so its two averaged directional errors
are each at least g/2. Apply the genuine native ragged theorem, source
be02e65ee9952ae0f8c3d3fc01c7461e7d0fef53c70b708e4466bb8878ce841d,
to the rotated comparison bases. Uniformly per row or column the maximum
entry changes by at most 2||V−AW_h C||, hence (1), and (2) follows by
Σx²≤max x. Finally the best phase-matched permutation has squared
distance 2−(2/N)max_π Σ_i sqrt(T_{i,π(i)}); since 2(1−sqrt x)≥1−x
and permutation entries cannot exceed row maxima, (3) follows.
The bounded-variable proportion statement uses 0≤1−ΣT²/N≤1.

**Collective transfer without growing-degree losses.** In the elementary
local cap proof of bd583d4e, fix the first reference return completely.
Use the admissible fixed POVM consisting of that return's conjugated E_i.
For the second return, condition on its suffix (whether or not the first
reference used that cell); its physical one-way error is bounded below
by item 1 uniformly. Thus its actual overlap budget satisfies
A_a≤1−(k_N−2η_a−O(N^-D0))_+. These are exact local budgets of the
actual returns, so the abstract product/Hamming and Shannon theorems
apply directly. One does **not** approximate a global product of t
returns in operator norm (which would incorrectly incur a tN^-D0
error against an exponentially small probability). No conclusion on the
distinguished zero-twist trace, signed self-correlation or BGS is asserted.
