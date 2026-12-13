# Sharp pair-scale accuracy of the signed Weyl carrier array

**BGS-TRACE-679 (comparison theorem only).** The examples below are deterministic finite
unitary families, not the physical kicked map and not the 7-power tower.
They can have simple spectra, all fixed-power traces bounded independently of N
(unnormalized), and the full qualitative centered Clifford separation
of the physical family. Even with these constraints, uniform accuracy
of order 1/N on **every** Weyl echo throughout the interior of the
Heisenberg plateau does not in general determine its leading form factor.

## Exact transfer and the assertion

Let tr denote Tr/N, let T_v be the N-dimensional Weyl basis, and put
A=U^m. With the convention T_v T_w T_v^*=e_N(Ω(v,w))T_w,
define c_w=tr(T_w^* A) and E_v=tr(T_v A T_v^* A^*). Orthogonality gives
\[
 E_v=\sum_w |c_w|^2 e_N(\Omega(v,w)),\qquad
 K_U(m):=N|\operatorname{tr} U^m|^2
       ={1\over N}\sum_{v\bmod N} E_v .
\]
Thus mean absolute error o(1/N) over the N² carriers suffices for o(1)
error in K. The same holds after clock averaging with bounded weight
and total variation O(1), with the corresponding weighted mean absolute
error. Cancellations can of course make weaker control sufficient.

For each sufficiently large odd prime q take N=q²+q+1. There are two
unitaries U and V in this dimension such that on **every** compact
interval I inside (1,2), uniformly for m/N in I,
\[
 K_U(m)=1+O_I(N^{-1/2}),\qquad K_V(m)=O_I(N^{-1}),\qquad
 \max_v |E_v(U,m)-E_v(V,m)|\le (2+o(1))/N .
\]
The bound holds pointwise on the entire band, not just at a prescribed
clock. Consequently the little-o order is sharp even in sup norm, and
likewise in the normalized carrier L¹ and L² norms, since the signed
carrier mean discrepancy is (1+o(1))/N. No assertion is made for clocks
arbitrarily close to either endpoint, or for the full eigenphase law.

## One exceptional diagonal block

In the cyclic group of order N take a set S of r=q+1 positions meeting
each of its nontrivial translates exactly once. To see the construction,
identify that group with the multiplicative group of the field of q³
elements modulo the nonzero base scalars. Take the projective points
of a two-dimensional base-field subspace. A nonidentity multiplier has
degree three and cannot stabilize a plane: iterating it on any nonzero
vector spans the whole field. Two distinct planes in dimension three
meet in a line. This proves the claimed property, with N−r=L=q².

Enumerate S arbitrarily by j=0,...,r−1. Use diagonal entries 1 on S
for U and e_N(j) on S for V. On the common complement R use the same
unitary C for both. Let π be a cyclic permutation of the L coordinates
of R, D a diagonal unitary there, and take C=D f(π) D^* by the spectral
calculus, with J=floor(log N) and
\[
 f(e^{it})=\exp(i[t+g(t)]),\qquad
 g(t)={2r\over L}\sum_{j=1}^J{\sin(jt)\over j}.
\]
All diagonal entries of C^m equal d_m=Tr(C^m)/L, the average of
f(e^{it})^m over the L equally spaced roots. Indeed each eigenvector
of a full cycle has constant coordinate modulus, unchanged by D.

For every fixed integer p>0, the root average of e^{ipt} is zero and
that of e^{ipt} i p g(t) is −r/L for large N, by orthogonality.
The mean of g² is O((r/L)²) by the same orthogonality. Taylor's inequality
gives L d_p=−r+O_p(1). The S contributions are r and r+O_p(r²/N),
respectively. Hence Tr(U^p), Tr(V^p)=O_p(1) for every fixed nonzero
integer p, including negative p by conjugation.

For m/N in I and every A>0 we have d_m=O_{I,A}(N^{-A}).
Indeed, for each fixed j≥1 the jth derivative of g is
O_j((r/L)J^j), so the jth derivative of exp(i m g(t)) is bounded by
O_j((√N J)^j), by the product rule. The root average selects Fourier
modes kL−m, k integral. Their absolute frequencies are bounded below
by c_I N(1+|k|), since L/N tends to 1 and I avoids both adjacent
integers. Integrating by parts j>1 times and summing the absolutely
convergent aliases gives O_{I,j}((J/√N)^j), as required.
The S traces at m are r and a geometric sum of modulus at most
1/|sin(πm/N)| respectively. This proves the two form-factor assertions.

For T_(a,b) sending coordinate i to i+a with phase e_N(bi) up to
a common scalar, the echo times N is exactly
\[
 \sum_{i,j}e_N(b(i-j)) A_{ij}\overline{A_{i+a,j+a}}.
\]
Only i=j can contribute a difference, since both matrices have identical
off-diagonal entries. For a=0 the difference is zero. Otherwise exactly
one diagonal pair has both indices in S, contributing at most 2.
Each orientation of a mixed S,R pair occurs r−1 times and contributes
at most 2|d_m| per pair. Thus the exact uniform upper bound is
(2+4(r−1)|d_m|)/N, including **all** mixed terms. At an integer
nearest 3N/2 the shift matching labels j=0 and j=1 attains
(2−o(1))/N. This last assertion is about this construction, not an
optimal constant among all possible constructions.

Optional simplicity: for large N, |g'|≤2rJ/L<1, so f preserves distinct
points of the unit circle. Perturb the phases on S successively by less
than N^(-4), avoiding the finitely many coincidences for each matrix.
No fixed-power estimate changes, the band traces change by at most
O(rN^(-3)), and the displayed echo upper bound is unchanged.

## Full qualitative centered Clifford separation

One can choose a *single* common π,D per N making both families satisfy,
for every η_N tending to zero, uniformly in arc center θ and odd Clifford
observable X,
\[
 \|P_{\theta,\eta_N}^{\operatorname{Ad} U}
       (X-\operatorname{tr}(X)I)\|_{2,N}=o(1)
\]
and the same for V. Here the Hilbert–Schmidt norm is normalized.
This is the same qualitative property as in
[uniform centered Clifford separation](physical_uniform_centered_all_clifford_2026-12-04.md);
the following verifies it for these comparison examples independently.

First use the unwarped complement DπD^* and identity on S, denoting
this block unitary by W. Choose π by uniformly relabeling one L-cycle
and D by independent uniform cube-root phases. For 1≤p<L consider
tr(X^* W^p X W^(-p)). The part outside the R×R matrix block has
modulus at most 2r/N: conjugation preserves the four blocks and the
total unnormalized squared norm of X on rows or columns meeting S
is at most 2r. Averaging the R×R part over D leaves exactly
\[
 N^{-1}\sum_{i\in R} X_{ii}\overline{X_{\pi^p i,\pi^p i}} .
\]
Indeed π^p has no fixed points; for i≠j the product of the four diagonal
phases has at least one exponent not divisible by three. Under relabeling,
π^p i is uniform on R minus i. Thus the full expectation is
|tr X|²+O(r/N+1/N), uniformly in unitary X and p.

A transposition of the relabeling changes W^p by rank at most two,
as does altering a single phase, since each acts by conjugation with
a unitary differing from identity by rank at most one. The normalized
trace in question changes by at most 8/N by the trace norm inequality.
Expose the permutation one image at a time, then the phases. Completions
for two choices of the next image are coupled by a transposition, so
the conditional-expectation increments of either real component are
bounded by 8/N in at most 2L steps. The martingale tail is at most
2 exp(−cNt²) per real component (use the conditional bound
cosh(8s/N)≤exp(32s²/N²) for the exponential moment of an increment
at parameter s). Up to phase there are at most N^6 odd Cliffords,
since the symplectic matrix and the Weyl translate determine the operator
up to a scalar. A union bound over these and p gives a deterministic
choice with simultaneous error O(√(log N/N)+r/N) from |tr X|².

For fixed p, replacing W by U or V changes the autocorrelation by
O(r/N)+O_p(‖g‖_∞)=o(1): the change on S has rank at most r, and the
complement power differs in operator norm by ≤|p|‖g‖_∞. Consequently
all fixed nonzero lag autocorrelations of every centered Clifford
vanish uniformly. For fixed H, the modulated mean of the first H
adjoint powers on a centered Clifford has squared norm ≤1/H+o(1)
by expanding its square. Its multiplier on the indicated arc has
modulus ≥1−Hη_N. First let N tend to infinity, then H to infinity.
This proves the assertion, including the optional simple-spectrum case.

The random choice is used only to establish deterministic existence;
the echo and plateau estimates hold for **every** relabeling and choice
of phases. In particular qualitative separation of centered Clifford
observables and accurate fixed-lag traces alone cannot repair a carrier
error of order 1/N. None of this exhibits an obstruction for the actual
chronological quantum map.

Both comparison families also share the same weak random-origin local point-process limit: the uniformly translated unit lattice. The complement unfolded gaps are \(N/L\cdot(1+O(\|g'\|_\infty))=1+o(1)\) uniformly, while a bounded random observation window meets an exceptional state with probability \(O(r/N)\). This does not give a Sine₂ comparison; it shows that even equality of the weak local laws of these examples does not repair the pair-scale accuracy loss.
