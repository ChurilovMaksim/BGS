# Macroscopic loss of fixed-depth Weyl color return

**BGS-TRACE-1020.** The original zero-character family is
$U_N=\exp(iN\tau A_N)M_N$, with $N=41^n$ and the literal
$\tau=10^{-80}$. We compare it with the unperturbed metaplectic
operator $M_N$. The comparison below concerns a quadratic
return observable for fixed finite Weyl color partitions, not the
unmarked form factor or a cubic trace asymptotic.

Write $p=41$, $G_N=(\mathbf Z/N\mathbf Z)^2$ and
$K_{d,N}=p^{n-d}G_N$ for fixed depth $d\ge1$. For $n\ge2d$ the Weyl
operators indexed by $K_{d,N}$ can be taken as an exact commuting
representation. Their joint character projections have equal rank
$N/p^{2d}$ by Weyl trace orthogonality. Let $\Pi_{d,N}$ be the
orthogonal projection in normalized Hilbert--Schmidt norm onto the
full block algebra of these subspaces (not just the span of their
scalar projections). Thus $\Pi_{d,N}$ is the average conjugation by
the $p^{2d}$ Weyl operators. Set
\[
 R_{d,N}(M)=\|\Pi_{d,N}(U_N^M)\|_{2,\mathrm{norm}}^2 .
\]
For every fixed $B<\infty$,
\[
 \frac1N\sum_{|M|\le BN}|R_{d,N}(M)-p^{-2d}|^2\ \longrightarrow\ 0.
 \tag{1}
\]
The same conclusion holds on any window of at most $BN$ consecutive
clocks, uniformly in its starting clock. No effective convergence
rate is asserted.

Let \(P_\chi\) denote a color projection and put \(\eta=p^{-2d}\).
The result in fact holds entrywise for the full stochastic matrix
\[
 {\cal P}_{\psi\chi}(M)=\eta^{-1}
       \operatorname{tr}_N(P_\psi U_N^M P_\chi U_N^{-M}).
 \tag{4}
\]
Every entry tends to \(\eta\) in the clock-averaged squared sense of
(1). Since the number of colors is fixed, this also holds for squared
Frobenius distance from the matrix with all entries \(\eta\).
By contrast the bare matrix is a permutation at every clock. These
are coarse transition probabilities, not eigenphase correlation functions.

## Classical torsion translations

Use [the fixed-map conventions](fixed_model_symmetry_theorem.md).
In these conventions the actual analytic map is the inverse of
$G_\kappa=S\circ\Phi_g^\kappa$, where
$S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$
and $\kappa=\tau/(2\pi)$. It is enough to prove that no nonzero
translation of order $p^d$ commutes with any nonzero iterate of
$G_\kappa$. Raising such a translation to a suitable power reduces
the question to order $p$.

Let $h$ be the degree-identity conjugacy from $S$ to $G_\kappa$.
If $t_\xi$ of order $p$ commutes with $G_\kappa^r$ for $r\ne0$,
then $h^{-1}t_\xi h$ commutes with $S^r$. For a degree-identity
homeomorphism commuting with $S^r$, the displacement of a lift is
bounded and periodic. The lift commutation relation gives
$d(S^r x)=S^r d(x)+\ell$ for one constant integer vector $\ell$.
Subtract the fixed point of this affine recurrence. Boundedness
in both time directions and hyperbolicity force the remaining
displacement to vanish, so the homeomorphism is a translation.
The particular lift $h^{-1}(h(x)+\xi)$ has its $p$-th power equal to
$x+p\xi$ because the lift of $h$ commutes with integer translations.
Its constant displacement is therefore exactly $\xi$.
The two eigenvalues of $S$ modulo $41$ are $37$ and $10$, each of order
$5$. Hence $5\mid r$ and the same translation commutes with $S^5$.
Conjugating back would force $t_\xi$ to commute with $G_\kappa^5$.

Write $X_g=(g_p,-g_q)$. The symbol bounds in the fixed-map construction
give $\|X_g\|_\infty\le400$, $\|DX_g\|_\infty\le3000$ and
$\|S^{\pm1}\|\le7$. Uniformly in the lift coordinate,
\[
 G_\kappa^5(x)-S^5x
 =\kappa \sum_{j=0}^4 S^{5-j}X_g(S^j x)+E_\kappa(x),
 \qquad \|E_\kappa\|_\infty<10^{13}\kappa^2 .
 \tag{2}
\]
Indeed, with $B=\|X_g\|_\infty$ and $L=\|DX_g\|_\infty$, a single
flow step has linearization error at most $BL\kappa^2/2$. The
displacement after $j$ composed steps is at most
$(7/6)B7^j|\kappa|$. Applying one more step multiplies the old
linearization error by at most $7$ and adds at most
$7L|\kappa| (7/6)B7^j|\kappa|+7BL\kappa^2/2$. Summing these five
terms proves the displayed uniform bound.

The ordinary Hamiltonian symbol has Fourier coefficients of modulus
$1/800$ at $v=(9,0)$ and $v=(8,1)$, and has no support with
$|v_1|>9$ or $|v_2|>1$. At each frequency $(S^{\mathsf T})^4v$
only the $j=4$ term of the linear part in (2) contributes.
For an earlier $j$ a contributing raw vector would have to be
$(S^{\mathsf T})^{4-j}v$; already the first positive power lies
outside the support box and both coordinates thereafter increase.
The norm of the coefficient at each of these frequencies is at
least $2\pi |v|/(800\cdot7)>0.008$ before multiplication by
$\kappa$. The error in (2) therefore cannot kill either coefficient
at the literal coupling. The two frequencies are independent
modulo $41$, since the base vectors have determinant $9$.
A commutation with $t_\xi$ would make the periodic part of the
displacement in (2) invariant under $\xi$. To see the equality
rather than an equality up to an integer, write the commutation
of lifts with a constant lattice discrepancy and integrate the
periodic part over the torus. This invariance is incompatible
with the two nonzero Fourier coefficients. The claimed
translation exclusion follows.

## Fixed-time trace and shifted Gram

Fix a nonzero $p$-power torsion translation $\xi$ and its exact Weyl
label $b_N$ at each level. The adjoint action of that Weyl operator
on the torus symbol is precisely the translation, up to the
sign convention for the physical state action. A scalar phase
in the Weyl representative cancels in all expressions below.
For each fixed $r\ne0$, the normalized Hilbert--Schmidt correlation
\[
 c_{b,N}(r)=\langle W_{b_N},\operatorname{Ad}(U_N)^rW_{b_N}
                      \rangle_{2,\mathrm{norm}}
\]
is the normalized trace of a unitary quantizing a fixed classical
commutator of $t_\xi$ and the $r$-th iterate. The classical
commutator is analytic and is not the identity by the preceding
argument. Its fixed set has area zero, because the zero set of a
nonzero real-analytic function has measure zero, applied in local
lift charts to the displacement modulo the lattice.

For completeness, the trace estimate uses no long-time Egorov
theorem. Take a smooth real square partition of unity with one
part supported in a neighborhood of the fixed set of arbitrarily
small area, the other parts with supports disjoint from their
images. The ordinary Weyl product makes the sum of quantized
squares equal to $I+o_{\mathrm{op}}(1)$. Move one factor in each
trace by cyclicity and apply fixed-time Egorov for the commutator.
The disjoint-support terms are $o(1)$ in normalized trace.
The term next to the fixed set is bounded by the normalized trace
of the positive quantized square and hence by the area of its
support in the limit. Letting that area decrease proves
$c_{b,N}(r)\to0$.

For any fixed $H$ the vectors
$\operatorname{Ad}(U_N)^jW_{b_N}$, $1\le j\le H$, have normalized
Hilbert--Schmidt Gram matrix $I_H+o(1)$ in operator norm. Apply the Gram bound
to their inner products with the unit vector
$\operatorname{Ad}(U_N)^sW_{b_N}$. It follows that
\[
 \sum_{M\text{ in any consecutive block of length }H}
 |c_{b,N}(M)|^2\le1+o_N(1)
\]
uniformly in the block start. Subdivide the Heisenberg window into
such blocks and let $H$ grow after taking the large-$N$ limit.
Averaging conjugations over $K_{d,N}$ expresses $R_{d,N}$ as the
sum of the identity term $p^{-2d}$ and the finite set of nonzero
echoes, each with coefficient $p^{-2d}$. Cauchy--Schwarz gives (1).

The same Gram controls transitions between different Weyl labels:
apply it to the unit vector
\(\operatorname{Ad}(U_N)^{-s}W_{a_N}\), for an arbitrary Weyl
label \(a_N\), instead of the shifted copy of \(W_{b_N}\).
The block bound for
\(\langle W_{a_N},\operatorname{Ad}(U_N)^M W_{b_N}\rangle_{2,\mathrm{norm}}\)
is unchanged; only the **source** label \(b_N\) must be a fixed nonzero
torsion label. Expand both \(P_\chi\) and \(P_\psi\) in the finite
character basis. The identity term contributes exactly \(\eta\)
after the normalization in (4); terms with exactly one identity
vanish by trace preservation. Each remaining term has the
established clock-averaged squared bound, giving (4).
Also \(R_{d,N}(M)=\eta\sum_\chi {\cal P}_{\chi\chi}(M)\).
For the bare map, precise metaplectic covariance permutes the
characters and thus the projections, so (4) has permutation
rows and columns in that case.
The same Gram argument, applied to the invariant vector $U_N^j$,
shows that a fixed nonzero torsion-marked normalized trace tends
to zero uniformly over integer $j$. This alone gives no bound on
a dense signed sum of products of marked traces.

The invariant projection of \(W_{b_N}\) is also \(o(1)\) in normalized
Hilbert--Schmidt norm. Indeed, apply the same \(H\)-vector Gram bound
to its normalized invariant projection: every inner product equals
the norm of that projection, so its squared norm is at most
\((1+o_N(1))/H\), and then let \(H\) grow. If \(\psi_j\) is any
orthonormal eigenbasis of \(U_N\), its diagonal matrices lie in the
invariant subspace, even for multiple eigenvalues. Expanding the color
projections in the finite Weyl character basis therefore gives
\[
  \frac1N\sum_{j=1}^N\sum_\chi
     \big|\langle\psi_j,P_\chi\psi_j\rangle-\eta\big|^2
       \longrightarrow0 .
\]
This statement concerns mean eigenstate color weights, not a bound for
each individual eigenstate. For a uniform random spectral origin, fixed
bounded unfolded interval \(I\) and sufficiently large \(N\), each
label enters the interval with probability \(|I|/N\). By
Cauchy--Schwarz the expected sum over labels in \(I\) of the absolute
deviations from the uniform color weights is \(o(1)\). No estimate of
unweighted local count moments is used. It neither gives the uncolored
point-process law nor controls an unbounded statistic of additional
phase correlations.

## Bare comparison in the compressed canonical clock

At depth one [exact metaplectic Egorov](physical_native_41power_two_clock_weights.md) gives
$R_{1,N}^{\mathrm{bare}}(M)=p^{-2}+(1-p^{-2})\mathbf 1_{5\mid M}$
from the order computation modulo $41$. With
$f(t)=t^2 w(t)$ for the canonical squared tent $w(t)=(4-16|t-3/2|)_+^2$ and
$W_M=(100/79)f((100/79)M/N)$,
\[
 \frac1{N^2}\sum_M M W_M
        \big(R_{1,N}(M)-R_{1,N}^{\mathrm{bare}}(M)\big)
 \longrightarrow
 -\frac{1-p^{-2}}{5}\frac{79}{100}\frac{363}{40}
 =-\frac{602217}{420250}.
 \tag{3}
\]
Here (1) controls the native difference from $p^{-2}$; the
weighted residue class of bare clocks has density $1/5$, and
$\int t^3w(t)\,dt=363/40$. In particular this is a strict quadratic
native-versus-bare distinction at fixed coupling. It is not a
sign for the third-order covariance or for the unmarked
two-point statistic.
