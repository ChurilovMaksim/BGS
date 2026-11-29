# A finite literal even Pell void certificate at \(8u_{203}\)

2026-11-29. For the canonical even midpoint quantization of the literal BGS symbol at \(\tau=10^{-80}\), take
\[
N=8u_{203}=2020803637316916437628158162040406612276920277177692529543677090022849174966712,\qquad T=1624.
\]
Then the random-origin unfolded unit window has void probability **\(>0.64267\)**. The [same-size Haar CUE benchmark](finite_cue_unit_window_enclosure_20261129.md) is below \(0.170217426\). The bounds at all three dimensions in this note hold uniformly for real \(|	au|\le10^{-80}\), since the return error bounds are monotone in the absolute coupling. The argument uses the odd-position cancellation to lower both the first-order term and the two largest tree commutators. A separate unsigned estimate by invariant classes gives \(>0.535\). [Pinned symbol](fixed_map_path_model.md) [Canonical even quantization](all_dimensions_midpoint_quantization_20261129.md) [Exact replays](../../computations/verification/even_pell_eightfold_grouped_replay.cjs)

## Signed reductions

Let \(r=203\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(S=P^2\) and \(P=\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)\). Since \(S^r-I=2u_r P^r\) and \(S^8\equiv I\bmod16\), the Chinese remainder theorem gives \(S^T\equiv I\bmod 2N\). Exact Egorov and Weyl irreducibility therefore give \(M_N^T=\rho I\). Let \(t=N/10^{80}\), \(A_j=M_N^j A_N M_N^{-j}\), \(B=\sum_{j<T}A_j\) and \(V=\rho^{-1}U_N^T=\prod_{j<T}e^{itA_j}\) in increasing time order. All norms and traces below are normalized.

Split \(A_j=E_j+O_j+P_j\) by the initial support class. \(E\) uses \(\ell=0\), even \(k\), \(O\) uses \(\ell=0\), odd \(k\), and \(P\) uses \(\ell=\pm1\). For Weyl labels \(w=(a,b)\), the reduction sign for \(w+Nz\) relative to \(w\) is \((-1)^{a z_2+b z_1}\). The support shifts give
\[
E_{j+2r}=E_j,\qquad O_{j+2r}=-O_j,\qquad P_{j+4r}=-P_j.
\]
These identities follow from the Pell shift and the stated sign, and the replay also verifies them separately for each of the 32 input labels. Consequently the signed first-order sums of the \(O\) and \(P\) classes vanish. With coefficients scaled by \(4000\), the nonzero part has squared sum \(394956800\), so that \(\|B\|_2^2=0.1216r=24.6848\) and \(t\|B\|_2<0.100402\). [Projection formula](even_pell_signed_first_order_projection_20261129.md)

Use the balanced contiguous partition, splitting \(8r,4r,2r\) at their midpoints, \(r\) at 101, 101 at 50, and 102 at 51. At a node let \(X,Y\) be the sums over its left and right intervals. At the top, write \(E,P\) for the sums over its first half. The commutator is \(-2[E,P]\). In the next layer write \(E,O,P\) for the first half of that node and \(P'\) for the \(P\) part of the second half. Then
\[
[X,Y]=-2[E,O]+[E,P'-P]+[O,P'+P]+[P,P'].
\]
In particular, the dominant odd position part never meets itself in either of these layers. Conjugation by \(M_N\) makes each node norm depend only on the interval sizes and its split.

## Exact commutator bounds

Two-factor unitary Duhamel and telescoping give
\[
\|V-e^{itB}\|_2\le \tfrac12t^2 \sum_{\text{nodes}}\|[X,Y]\|_2.
\]
For a pair of labels at lag \(d\), use the integer determinant \(D=\det(w,S^d z)\) and the coefficient multiplier \(2i\sin(\pi D/N)\), with one overall commutator sign chosen consistently. Reduce the output label \(S^i(w+S^dz)\) modulo \(N\) with the midpoint sign, and sum its signed Gaussian integer coefficient before taking a norm.

Use sine scale \(Q=10^6\). Reduce \(D\bmod 2N\) and reflect so the nonnegative argument is at most \(\pi/2\). Approximate the argument by flooring \(10^{18} (3141592653589793/10^{15})|D|/N\) and dividing by \(10^{18}\). Evaluate the degree-19 sine polynomial by flooring each term magnitude on the \(10^{-18}\) grid before applying its sign. The term error contracts by a factor smaller than \(1/2\). The Taylor remainder is less than \((8/5)^{21}/21!<4\cdot10^{-16}\). Machin's identity and alternating rational arctangent bounds bracket the chosen value of \(\pi\) within \(10^{-15}\). After multiplication by two and rounding to the \(1/Q\) grid the error is less than \(1.001/Q\). Entries with \(7Q|D|<N\) are set to zero by \(2\pi<7\).

The table gives the squared Gaussian integer sums in units of \((4000^2Q)^{-2}\).

| Node length | Multiplicity | Squared integer sum |
| ---: | ---: | ---: |
| 1624 | 1 | 377578467853223996572697600 |
| 812 | 2 | 13699583016752472215681193312 |
| 406 | 4 | 11499920352385366168953481825104 |
| 203 | 8 | 887575792032427130511855764512 |
| 101 | 8 | 186685247393097865248258204 |
| 102 | 8 | 514045106205582874738935384 |

The multiplicity-weighted sum of upward integer roots is \(21645720832948966\). One calculation uses orbits modulo \(u_r\) and signed CRT coordinates modulo 16. The direct replay adds the actual two coordinates modulo \(N\) with the lift parities, using the invariant \(x^2-2y^2\bmod u_r\) only to shard the accumulation. It reproduced all six exact squares and all six nonzero output counts. Its largest invariant bucket had absolute coefficient sum bounded by \(5300532390596896<2^{53}\), which certifies exact integer accumulation for its Number arrays.

The Fourier masses of \(E,O,P\) are bounded by \(0.106,1.006,0.040\), and the total by \(1.151\). For the phase rounding error, weight every term in the two top identities by the product of its class masses and its multiplicity. Weight ordinary commutator terms by \(1.151^2\). The resulting weighted number of time pairs is at most \(487908.236684\), so the total rounding error is below \(0.489\). The unlisted nodes only contain ordinary lags at most 50. Their contribution is at most \(2000\binom{T}{2}6^{50}/N<10^{-12}\), since the support has radius less than 10 and \(\|S^d\|\le\sqrt 2(3+2\sqrt 2)^{d}\). Hence the commutator norm sum is below \(1353.348\), giving a chord bound \(\|V-e^{itB}\|_2<0.27633\).

A numerically looser independent method takes triangle inequalities within classes of the preserved invariant \(x^2-2y^2\bmod u_r\). For a fixed pair of initial modes and lag, let \(p\mid r\) be the period of the output residue modulo \(u_r\). Across \(k=ap+b\) consecutive starts, distinct orbit positions are orthogonal and have multiplicities \(a\) or \(a+1\). The norm of that term is bounded by its coefficient modulus times \(\sqrt{pa^2+(2a+1)b}\). The periods can be read from fixed-point tests at 1, 7 and 29. The rational sine upper bound is \(\min(2,44|D_0|/(7N))\) with \(D_0\) the centered determinant modulo \(N\). This gives a commutator norm sum below \(2170.133\) and \(\|V-I\|_2<0.54352\).

## From return to void

In the real Hilbert space of matrices with inner product \(\Re\operatorname{tr}_N(X^*Y)\), the angle from \(I\) to \(e^{itB}\) is at most its path length \(t\|B\|_2<0.100402\). The angle from \(e^{itB}\) to \(V\) is below \(0.277220\), since \(2\sin(0.138610)>0.27633\) by the cubic lower bound. Thus \(\Re\operatorname{tr}_N V>\cos(0.377622)\).

Let \(C_1(x)\) count eigenphases in the forward unit unfolded interval at a uniform origin \(x\), and let \(p=\mathbb P(C_1>0)\). Set \(\phi(x)=2\pi T(x+1/2)/N-\arg\rho\). Integrating over the interval of origins contributing each individual eigenphase gives
\[
\mathbb E\big[C_1(x)(1-\cos\phi(x))\big]
=1-\operatorname{sinc}(\pi T/N)\Re\operatorname{tr}_N V.
\]
Among origin sets of mass \(p\), the integral of \(1-\cos\phi\) is minimized by the sublevel set with \(\phi\) within \(\pi p\) of zero modulo \(2\pi\), since \(\phi\) is uniform modulo \(2\pi\). As the occupied set has mass \(p\) and \(C_1\ge1\) there,
\[
p-\frac{\sin(\pi p)}{\pi}\le 1-\operatorname{sinc}(\pi T/N)\Re\operatorname{tr}_N V.
\]
The left side is strictly increasing for \(0<p<1\). At \(p=0.35733\), the degree-nine upper Taylor polynomial for sine gives a lower bound greater than \(0.07046149\), while the degree-six lower cosine bound and \(\operatorname{sinc}(\pi T/N)>1-10^{-8}\) give a right side below \(0.07045597\). This proves the stated void bound. The same comparison with \(p=0.465\) and the independent chord estimate above gives void \(>0.535\).

For finite Haar CUE, the variance formula at unit unfolded length is
\[
\operatorname{Var}(C_1)=1-2\int_0^1(1-s)\left[\frac{\sin(\pi s)}{N\sin(\pi s/N)}\right]^2ds.
\]
On \([0,3/5]\) the ratio is at least \(1-5s^2/3>0\). Substitution and exact integration give \(\operatorname{Var}(C_1)\le238/625\). Integer-valued \(C_1\) of mean one satisfies \(2\mathbb P(C_1=0)=\mathbb E|C_1-1|\le\operatorname{Var}(C_1)\). [Finite CUE kernel](https://arxiv.org/pdf/1604.08399)

## Short independent finite certificates at \(8u_{199}\) and \(8u_{201}\)

For \(r=199,201\), the same literal symbol and coupling give strict
unit-window void lower bounds \(0.8933\) and \(0.6463\), respectively,
against the same finite Haar enclosure below \(0.170217426\).
No grouping across blocks is required. The exact modular replay checks
\(S^{8r}=I\bmod 2N\), \(N=8u_r\), hence \(M_N^{8r}\) is a scalar.
Partition the return into contiguous blocks, whose generator sums
are conjugate to the corresponding block at time zero. For a block
of size \(\ell\), let \(B_\ell=\sum_{j<\ell}A_j\). Repeated two-factor
Duhamel and the triangle inequality bound its chord distance to the
identity by
\[
 t\|B_\ell\|_2+
 \tfrac12t^2\binom{\ell}{2}\frac{2000(583/100)^{\ell-1}}{N}.
\]
The commutator estimate is the same literal-support estimate used
above and does not require keeping a signed sum for the remainder.
Adding the chord bounds is valid by telescoping the unitary product.

| \(r\) | Block sizes and multiplicities | Signed squares of the corresponding generator norms, at scale \(4000^2\) | Return chord bound |
|---:|---|---|---:|
| 199 | six \(93\), eleven \(94\) | \(614096596,\ 620699784\) | \(0.063\) |
| 201 | seven \(94\), ten \(95\) | \(620699784,\ 627302972\) | \(0.3699\) |

The [short replay](../../computations/verification/even_pell_eightfold_short_replay.py)
checks the residues and lift signs, rounds each square root up,
checks the sum of block costs, and runs the exact [folded rearrangement](folded_return_void_20261129.md)
threshold. These are three separate finite dimensions at one coupling,
not a conclusion on a sequence tending to infinity at fixed coupling.
