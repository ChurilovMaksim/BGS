# The physical Schur-return rotation diagonal at each long clock

Use the original zero-character fixed-strength \(U=U_N\) on
\(N=41^n\) and a three-strip hidden aperture \(Q\) of
[TRACE-849](physical_native_port_clock_diagonal_and_reversal.md).
Put \(P=I-Q\), \(d=\mathrm{rank}(P)\), \(q=N-d\), \(K=QUQ|_Q\), and
\[
 \Phi(w)=wPUP+w^2PUQ(I-wK)^{-1}QUP=\sum_{j\ge1}w^j A_j .
\]
This theorem uses the return of the **uncut** original operator. Its
two-clock cyclic-rotation coefficient, with exact distinct-root
multiplicity, satisfies
\[
 D_{m,n}^{\rm ret}
   =m\,\mathbf1_{\{m=n\}}+O\!\left((m+n)^C e^{-c\max(m,n)}\right)
\]
for positive integers \(m,n\), with constants independent of sufficiently
large \(N\). In particular \(D_m^{\rm ret}=m+O(e^{-c_{a,b}N})\) when
\(aN\le m\le bN\), for each fixed \(0<a<b<\infty\).
Hidden trajectories are summed within each \(A_j\) first. There is
no statement about the signed noncyclic part.

## 1. Uniform aperiodicity of the two-time return matrix

For real \(\theta\) and complex \(z\), set
\[
 B_\theta(z)=\Phi(e^{i\theta}z)\circ\overline{\Phi(e^{i\theta})}.
\]
The bar denotes entrywise conjugation only on the second, fixed factor.
This is holomorphic on a fixed disk larger than the unit disk, with
bounded derivatives in operator norm on a smaller fixed disk, by the
uncut fixed-end bound \(C N^{-1/2}\rho^j\) in TRACE-849 §§1–2 and the
Schur row/column estimate. On the unit circle its norm is at most one
by compressing the tensor product of its two unitary factors to the
diagonal coordinate subspace. The Schwarz lemma applied to each scalar
matrix coefficient, with \(B_\theta(0)=0\), gives
\(\|B_\theta(z)\|\le |z|\) inside the unit disk.

We claim a strict uniform gap on the circle away from \(z=1\).
Write \(\Phi(e^{i\theta})=e^{i\theta}A_1+L_\theta\),
\(M_1=|A_1|^2\) entrywise. By TRACE-849 (4)–(6), the two mixed entrywise
cross terms in \(B_\theta(e^{is})\) have operator norm \(o(1)\),
uniformly in \((\theta,s)\). The row and column sums of
\(|L_\theta|^2\) are respectively \(1-\operatorname{row}(M_1)+o(1)\)
and \(1-\operatorname{col}(M_1)+o(1)\) uniformly in \(\theta\).
These estimates hold for the uncut return: (4) is proved first there by
fixed-length phase comparison, and the uncut entrywise exponential tail
summed by rows or columns gives (5) directly. FM-021 and the direct row and
column bounds of TRACE-849 (6) also concern \(U\) before the weak cut.

For unit vectors \(u,v\) let \(|\eta|=1\) rotate
\(\langle v,B_\theta(e^{is})u\rangle\) to a nonnegative real number.
Use \(2|zw|\le |z|^2+|w|^2\) on the tail bilinear form, followed by its
row and column identities. The direct term then gives
\[
 1-|\langle v,B_\theta(e^{is})u\rangle|+o(1)
 \ \ge\ \frac12\sum_{x,y}M_1(x,y)
                |v_x-\eta e^{is}u_y|^2 .
\]
The bipartite graph form on the right, before the factor \(1/2\),
has exact constant null vector \((\mathbf1,\mathbf1)\) and uniform
positive gap on its orthogonal complement. Indeed compare its matrix
against the complete bipartite form from \(p_NJ_d\), where \(p_N=d/N\).
Both forms annihilate the same constant exactly, and the diagonal
row/column bounds and (6) give an operator perturbation much smaller
than \(p_N/2\). Thus a sequence of near norm-attaining \(u,v\) for which
the norm tends to one must approach constant vectors up to phases,
with no fixed additive coupling error.

Put \(e=d^{-1/2}\mathbf1\). Uniformly in \(\theta,s\),
\[
 \langle e,B_\theta(e^{is})e\rangle
       =\sum_{j\ge1}b_j e^{ijs}+o(1),\qquad
 b_j=d^{-1}\|A_j\|_F^2,\quad \sum_{j\ge1}b_j=1.
\]
To justify the diagonal in \(j\), for each fixed \(j\ne k\) soften all
position masks in \(A_j,A_k\) at normalized Hilbert--Schmidt cost
\(O_{j,k}(\sqrt\epsilon)\) by a finite telescope. Fixed-time Egorov then
reduces the normalized cross trace to that of a smooth mark times
\(U^{j-k}\) up to \(o(1)\). The [fixed-graph cutoff](physical_uniform_centered_all_clifford_2026-12-04.md) applies because
the fixed set of \(F^{j-k}\) has zero area. Take \(\epsilon\downarrow0\).
The exponential norm tail of the uncut \(A_j\) in normalized
Hilbert--Schmidt norm permits a fixed finite length cutoff before
\(N\to\infty\), and then its removal. Parseval and boundary unitarity
give the sum of the \(b_j\)'s exactly.

The direct row law gives \(b_1\ge.57\), for all large \(N\).
Write \(A_2=(PUQ)(QUP)\). Unitarity gives exactly
\[
 d b_2=\operatorname{Tr}_Q[(I-K^*K)(I-KK^*)]
            \ge q-2\|K\|_F^2 .
\]
FM-021 gives \(\|K\|_F^2\le q^2/N+10^{-63}q\) and hence
\(b_2\ge 3/28-10^{-62}-o(1)\). Therefore
\[
 \left|\sum_j b_j e^{ijs}\right|^2
       \le 1-2b_1b_2(1-\cos s).
\]
On every closed circle arc not containing \(1\), this excludes
near norm-one sequences and proves the claimed uniform gap.

## 2. A single pole gives the pointwise rotation weight

At \(z=1\), \(B_\theta(1)\) is bistochastic with the uniform constant
line and uniform gap on its orthogonal complement, by TRACE-849.
Its leading eigenvalue has a uniformly isolated holomorphic branch
\(\lambda_\theta(z)\) near \(1\), with
\[
 \lambda_\theta(1)=1,\qquad
 \lambda_\theta'(1)=d^{-1}\operatorname{Tr}\Gamma(e^{i\theta})
                    =N/d+O(d^{-1}).
\]
Here \(\Gamma=\Phi^*w\Phi'(w)\) on the circle. The delay determinant identity
of TRACE-849 applies directly to \(U\), with the original
\(\operatorname{Tr} K^j=O(\rho^j)\) from its open-channel contour.
All branch derivatives needed here are bounded on a fixed common
neighborhood by the analytic annulus and gap. Thus \(1\) is the
unique zero of \(1-\lambda_\theta(z)\) there, and it is simple.
The complementary inverse is uniformly bounded there by the
mean-zero gap and Riesz projection. Away from this neighborhood
the inside Schwarz estimate and outer extension of the uniform
circle gap show that \((I-B_\theta(z))^{-1}\) is uniformly bounded in
the rest of a fixed disk slightly larger than the unit disk. Therefore
\[
 \operatorname{Tr}\big[(I-B_\theta(z))^{-1}B_\theta'(z)\big]
                 -\frac1{1-z}
\]
is holomorphic and \(O(d)\) on a common disk of radius \(r_*>1\).
At \(z=1\), the holomorphic assertion follows by isolating
\(\lambda_\theta'(z)/(1-\lambda_\theta(z))\) and subtracting the
single pole. These conclusions are uniform in \(\theta\).

For a fixed outer circle strictly inside the domain just obtained,
the pole-subtracted derivative has a bound independent of \(d\).
Indeed \(B_\theta\) and \(B_\theta'\) have entrywise size \(O(N^{-1})\),
so both are \(O(1)\) in ordinary Frobenius norm and
\(|\mathrm{Tr}B_\theta'|=O(1)\). On this circle write
\[
 \operatorname{Tr}[(I-B_\theta)^{-1}B_\theta']
 =\operatorname{Tr}B_\theta'
    +\operatorname{Tr}[(I-B_\theta)^{-1}B_\theta B_\theta'].
\]
Use the uniform inverse bound there and Schatten Cauchy. The subtracted
pole term is bounded also; Cauchy's coefficient bound is \(O(r^{-m})\)
rather than \(O(d r^{-m})\).

For rooted port words \(C=(x_0,\dots,x_{k-1})\) put \(x_k=x_0\),
\(f_C(w)=\prod_i\Phi(w)_{x_i,x_{i+1}}\) and \(a_{C,m}=[w^m]f_C(w)\).
Exact angular Parseval, with the additional factor
\(e^{-i(m-n)\theta}\), gives
\[
 \sum_k\frac1k\sum_C a_{C,m}\overline{a_{C,n}}
    =[z^m]\int_0^{2\pi} e^{-i(m-n)\theta}
             [-\log\det(I-B_\theta(z))]\,\frac{d\theta}{2\pi}.
\]
The trace-log series is used only in the open unit disk where it
converges. Differentiate and apply Cauchy's estimate to the
pole-subtracted derivative. Its subtracted residue is independent of
\(\theta\); thus
\[
 m\sum_k\frac1k\sum_C a_{C,m}\overline{a_{C,n}}
        =\mathbf1_{\{m=n\}}+O(r^{-m}).
\]
By conjugation the error can use the longer of the two clocks.

The exact weight in the two-clock rotation expression is
\(mn\,\ell(C)/k^2\), with \(\ell(C)\) the word's number of distinct
rooted rotations. Full multiplicity \(k\) gives the preceding
formula multiplied by \(n\). To bound its error for proper-period words
write \(M=\max(m,n)\). For \(k\le c_0 M\), use radial Parseval for
the longer clock, Cauchy against unit-radius Parseval for the other
one, and a fixed radius \(r_1>1\).
The radial nonnegative matrix \(D=|\Phi(r_1 e^{i\theta})|^2\)
has entries \(O(N^{-1})\) and row sums bounded by a constant.
Thus \(\operatorname{Tr}D^k\le d(\max D) C^{k-1}=O(C^k)\);
the factor \(d\) need not be paid. This bounds the small-\(k\)
part exponentially in \(M\), with \(c_0\) small.
For \(k>c_0M\), at unit radius a proper period \(\ell\le k/2\)
has weight at most \(O((C/N)^{k-\ell})\):
remove the repeated \(k-\ell\) transitions via entrywise flatness,
then bound the remaining loop sum by
\(d\max|\Phi(e^{i\theta})|^2=O(1)\) using stochasticity.
Sum over \(\ell\), then use Parseval and Cauchy at both clocks.
Terms with \(k>\min(m,n)\) are zero. The polynomial weights in
\(m,n\) are the only prefactors and this proves the displayed
dimension-independent exponential error.

## 3. Congruence checks and residual scope

The earlier pointwise ramp of [FM-021](position_chain_mixing.md), §4,
concerns rotations of fully resolved coordinate paths, not the physical
Schur-return diagonal after summing hidden histories.

Any fixed clock progression of density \(\delta\) contributes
\(\delta\int t w(t)\,dt+o(1)\) after normalization by \(N^{-2}\)
for a fixed smooth or Lipschitz weight of compact support in
\((0,\infty)\). In fact the pointwise error is exponentially small
against every uniformly bounded choice of clock mask on this band.
The full Schur expansion represents
\(\mathrm{Tr}U^m-\mathrm{Tr}K^m\) precisely; the uncut hidden trace is
\(O(\rho^m)\). Hence its normalized trace-square band differs from the
full band by an exponentially small term at \(m\asymp N\), for the same
bounded masks. No comparison across different maps is used.
At \(5\mid m\) and the canonical squared tent this is \(4/5\).
For the same full unmarked band the ordinary spectral diagonal is
\(8/15\). Thus the signed noncyclic remainder in the physical Schur
expansion minus the ordinary spectral off-diagonal remainder
is \(-4/15+o(1)\). The two remainders are not individually evaluated.
In particular the other computation of the resonant cross-residue
spectral diagonal \(4592/8615\) is for a narrower observable than
this unmarked comparison.
