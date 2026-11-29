# Exact and asymptotic obstructions to a CRT tensor for the fixed kick

Use the [ordinary midpoint Weyl convention at both parities](all_dimensions_midpoint_quantization_20261129.md)
and the [literal symbol](fixed_map_path_model.md).
For a proper coprime split \(N=dm\) with \(d,m>1\), identify the position
basis by the Chinese remainder theorem. The bare cat is a tensor, up to
a common phase. The kicked matrix is **not** a tensor in these coordinates
at any nonzero real algebraic coupling, in either dimension parity.
For \(N=2m\) with \(m\) odd its spectrum is not antipodally paired at
such a coupling, even after an arbitrary change of basis. These are
distinct assertions.

For fixed \(d>1\), as \(m\to\infty\) through coprime values, the normalized
squared operator Schmidt coefficients tend to \(1/d^2\) at each fixed
\(\tau\ne0\). Consequently the limiting lower bound on normalized
Hilbert–Schmidt distance from product unitaries in the same position
coordinates is \(\sqrt{2-2/d}\). This large-dimension assertion is an
operator comparison, not a local spacing law. The existing [FM-023 result](../spectral-obstructions/arithmetic_translation_exclusion.md)
already controls the translation compression in its stated odd-size and
small-coupling regime. The argument here covers both parities and all
fixed nonzero real couplings qualitatively, without claiming a uniform
rate. The growth condition fixes either CRT factor and lets the other
grow through values coprime to it.

## Exact splitting of the bare cat

Choose integer Bézout lifts \(r,s\) with \(mr+ds=1\).
A position labelled by \((j,k)\) is \(mrj+dsk\bmod N\).
The unreduced ordinary labels obey exactly
\[
 W_N(a,b)=W_d(a,rb)\otimes W_m(a,sb).
\]
Indeed the shifts are componentwise \(a\), and after clearing \(2dm\)
the difference of phase numerators is \(ab(mr+ds-1)\).
If arbitrary modular lifts satisfy \(mr+ds=1+uN\), this ratio
would be \((-1)^{uab}\) instead. See the [integer Lean checks](../../formalization/Bgs/EvenCRTMidpointArithmetic.lean)
for these numerator identities only.

The two local full matrix algebras are spanned by \(W_N(mw)\) and
\(W_N(dw)\), respectively; for example the first spans shifts and
primitive characters in the \(d\)-factor and no action in the \(m\)-factor.
They are invariant under exact cat covariance. Innerness of
automorphisms of a matrix algebra, followed by its commutant, gives
\(M_N=C_d\otimes D_m\) up to scalar. At \(d=2\) the signed Weyl
action on the two generators is \(X\mapsto-X,\ Z\mapsto Z\); hence
\(C_2\) is a scalar times \(Z\). Dropping the integer wrap signs
would give the wrong parity conclusion.

## Nonfactorization of the kicked operator

Write \(E(t)=\exp(itN A_N)\), so factorization of \(U_N(t)\) would
imply factorization of \(E(t)\). Normalize the Hilbert–Schmidt
inner products by the matrix dimensions. Take orthonormal local
Weyl bases with \(I\) and the two factors of \(W_N(0,1)\) as their
first two elements. Realignment of a tensor has rank one. The
minor on these two rows and columns has derivative \(iN c_N\)
at zero, where \(c_N\) is the coefficient of \(W_N(0,1)\) after
folding the Fourier support. Its real part is \(1/20\) if \(N>10\)
and also at \(N=10\), and \(1/2\) at \(N=6\), where the \(+7\)
coefficient aliases to \(+1\). These are the only proper coprime
splits at \(N\le10\); the momentum shifts \(\pm1\) cannot alias
to zero. The minor is therefore not identically zero.

The generator, the ordinary Weyl matrices, and its orthogonal
spectral projectors have algebraic entries. In the projector
expansion each realignment entry is a finite sum of
\(e^{itN\lambda}\) with algebraic coefficients and real
algebraic \(\lambda\). The minor is an exponential polynomial
of the same type. Group its equal frequencies. At nonzero
algebraic \(t\), the resulting exponentials of distinct algebraic
numbers are linearly independent over the algebraic numbers by
[Lindemann–Weierstrass](https://arxiv.org/abs/2306.14352).
Hence the minor cannot vanish there. This extends the earlier
[odd-dimension minor obstruction](../spectral_research/proofs/research_continuation_2026_10_20/affine_reversal_and_crt_obstructions.md)
to the canonical even continuation.

### Quantitative comparison near zero and the general real parameter

In fact the same minor gives a uniform finite lower bound for product
unitaries in the perturbative regime:
\[
  \inf_{V,W\ {\rm unitary}}
     \| U_N(t)-V\otimes W\|_2
      \ge \frac{N|t|}{40},\qquad 0< N|t|\le\frac1{60}.
\]
Here the norm is normalized Hilbert–Schmidt. Let \(C(t)\) be the
two-by-two realigned submatrix and \(F(t)=\det C(t)\), with
\(F(0)=0\) and \(|F'(0)|\ge N/20\) as above. The coefficient
coordinate map is a contraction into Frobenius norm, so along real
\(t\), \(\|C\|_F\le1\),
\(\|C'\|_F\le N f\), and \(\|C''\|_F\le N^2f^2\), with
\(f=1.151\) an upper bound on the absolute Fourier mass (e.g. the
integer square-root bound in the index-seven replay).
The two-by-two cofactor map is linear and preserves Frobenius norm.
Differentiating the determinant gives
\(|F''|\le\|C'\|_F^2+\|C\|_F\|C''\|_F\le2N^2f^2\).
Therefore \(|F(t)|\ge N|t|(1/20-f^2N|t|)\ge N|t|/40\),
because \(f^2/60<1/40\). For any normalized product unitary
\(P\), the same submatrix for \(P\) has determinant zero.
On the line segment from \(E(t)\) to \(P\), the realigned
submatrix norm is at most one, and the determinant has derivative
at most the Frobenius norm of the submatrix displacement. Thus
\(|F(t)|\le\|E(t)-P\|_2\). Multiplication by the tensor bare
cat preserves both the norm and the set of product unitaries.

For each fixed coprime split the witnessing minor is a nonzero
entire function (its derivative at zero is nonzero). Thus even
without the algebraicity hypothesis the real set where the map
factors is contained in a discrete zero set. Taking the union
over the countably many splits and adjoining zero yields a
countable exceptional set, of measure zero, outside which the
nonfactorization holds simultaneously for all proper coprime
splits. This countability statement is independent of the
Lindemann–Weierstrass exclusion of all nonzero algebraic couplings.
It does not assert the union is discrete or that any nonzero
exception actually exists.

## Antipodal spectral obstruction at \(N=2m\)

The periodic chirp word fixes a cat phase with algebraic entries;
multiplication by a scalar does not affect antipodal pairing.
With \(C_2\) as above, the bare first trace vanishes. Its kicked
derivative at \(t=0\) is \(iN\operatorname{Tr}(A_NM_N)\).
The local trace in dimension two forces even shift and odd
position frequency. Thus the shift is zero. The twisted modular
half convention in dimension \(m\) uses multiplier
\(s=2^{-1}\bmod m\). Since \(\det(I-S)=-4\) is a unit there,
conjugation by the preimage of \((0,k)\) under \(I-S\) gives
the odd insertion phase \(e_m(4^{-1}k^2)\) times \(\operatorname{Tr}D_m\).
For clarity, the preimage is \((-k,k/2)\) in modular coordinates,
and \(\omega(z,Sz)=k^2\), with
\(\omega(z,w)=z_1w_2-z_2w_1\). Conjugating the odd cat by the twisted modular Weyl operator at \(z\)
produces its insertion at \((I-S)z\) multiplied by \(e_m(-s\omega(z,Sz)/2)\).
Taking traces, the insertion trace ratio is \(e_m(s\omega(z,Sz)/2)\). The unsigned bare adjoint fixed-label
count gives \(|\operatorname{Tr}D_m|=1\). When \(m=1\), interpret
the odd factor and its phase as trivial.

The \(\pm k\) phases are equal, and opposite imaginary Fourier
coefficients cancel. The sums of real coefficients at
\(\pm1,\pm7\) are \(1/10,9/10\). The derivative modulus is
therefore
\[
 2N\left|\tfrac1{10}e_m(4^{-1})+
             \tfrac9{10}e_m(49\cdot4^{-1})\right|
 \ge \tfrac85 N.
\]
The spectral-projector expansion and the same algebraic linear
independence show that the first kicked trace cannot vanish
at a nonzero algebraic \(t\). An antipodally paired spectrum
would have vanishing first trace. No uniform-in-\(N\) lower
bound at the literal coupling follows from this derivative.

## The literal Hamiltonian flow commutes with no nontrivial translation at any nonzero time

Write \(g(q,p)=G(q)+R(q)\cos(2\pi p-\alpha)/100\), where
\(R(q)=r(q+1/2)\) and \(G\) is the \(p\)-independent part of the
literal symbol. Use the Hamiltonian vector field
\(X_g=(g_p,-g_q)\). For a nonzero real time \(a\), let
\(\Phi_a\) be its torus flow. If
\(\Phi_a T_v\Phi_a^{-1}=T_w\), write its lift as
\(\Phi_a(x)=x+D_a(x)\). The identity on the torus says that
\(D_a(x+v)-D_a(x)\) is a constant real vector, by continuity
and periodicity; its integral is zero. Thus \(w=v\) on the torus
and the translation \(T_v\) commutes with \(\Phi_a\). We prove
this forces \(v=0\).

The vertical circle \(q=0\) is a line of equilibria:
\(G'(0)=R(0)=R'(0)=0\). Its derivatives are
\[
 D\Phi_a(0,p)=
 \begin{pmatrix}1&0\\-a\,g_{qq}(0,p)&1\end{pmatrix}.
\]
The lower off-diagonal entry has a nonzero first \(p\)-harmonic,
of amplitude \(|a|R''(0)/100\). In fact
\(R''(0)=r''(1/2)=8\pi^2\).
A translation commuting with \(\Phi_a\) takes this vertical
circle to another vertical circle \(q=q_*\) of time-\(a\)
fixed points, with the same derivative at corresponding points.
Where the shear is nonzero, the fixed space of that derivative is
the vertical tangent. At every time-\(a\) fixed point, the vector
field lies in that fixed space because
\(D\Phi_a(x)X_g(x)=X_g(\Phi_a(x))\). The shear on the source
circle has only finitely many zeros. We infer \(g_p(q_*,p)=0\)
on a dense set, hence on the entire target circle. Thus \(R(q_*)=0\).
As \(R\ge0\), also \(R'(q_*)=0\).

On a circle where \(R=R'=0\), the flow is uniform vertical drift
\(p(s)=p-sG'(q_*)\), and its full derivative is the same shear
matrix with off-diagonal entry
\[
 -\int_0^a\left(G''(q_*)+
                 R''(q_*)\cos(2\pi p(s)-\alpha)/100\right)ds .
\]
This follows by solving the linear variational system, whose
coefficient matrices all have only a lower-left entry. If
\(G'(q_*)\ne0\), time-\(a\) fixation forces
\(aG'(q_*)\) to be a nonzero integer (either sign allowed).
The cosine then integrates to zero, so the derivative is constant
along the target circle. That contradicts the first harmonic
on the source circle. Hence \(G'(q_*)=0\).

The zeros of \(R\) are \(q=0\) and \(q=j/7-1/2\bmod1\),
\(j=0,\ldots,6\). At the latter points, put
\(c=\cos(2\pi q)\), \(s=\sin(2\pi q)\). Expansion of the literal
trigonometric polynomial gives
\[
 \frac{100}{2\pi}G'(q)=-20s+4c^2+2c-2 .
\]
For \(j\ne0\), \(|s|\ge\sin(\pi/7)\ge2/7\), while
\(|4c^2+2c-2|\le4\) for \(|c|\le1\). Thus only \(q=1/2\)
(the case \(j=0\)) and \(q=0\) are possible equilibrium circles.
But \(R''(1/2)=r''(0)=392\pi^2\). The first-harmonic amplitude
of the shear there is therefore 49 times the amplitude at \(q=0\),
which cannot be corrected by translating \(p\). We must have
\(q_*=0\). Finally translation in \(p\) preserves the nonzero first
harmonic on that circle only if the \(p\)-shift is zero modulo one.
This proves the assertion for every real \(a\ne0\), without a
small-coupling or nonresonance assumption. The
[Lean polynomial arithmetic](../../formalization/Bgs/AllTimeTranslationArithmetic.lean)
and [symbolic check](../../computations/verification/linear_translation_rigidity_replay.py)
are not formalizations of the dynamical argument.

## Depolarization and Schmidt distance

Fix \(d>1\) and view the reduced channel as
\[
 {\cal C}_N(B)=\frac1m\operatorname{Tr}_m
     [U_N(B\otimes I)U_N^*].
\]
In the local normalized Weyl basis \(W_N(mz)\), its nonidentity
entries are overlaps between Weyl translations and their
kick-conjugated images; the bare cat only permutes the basis
with scalar phases. The classical translations are by
\((z_1,-z_2)/d\) in the convention \(W\,\operatorname{Op}(a)W^*\).
In the opposite Egorov convention the sign is reversed on both
sides. The two exact Weyl factors and the fixed-time Egorov
estimate thus compare classical maps of the form
\(\Phi T_v\Phi^{-1}\) and \(T_w\), where
\(\Phi=\Phi_g^{\tau/(2\pi)}\) or its inverse. The Egorov hypotheses can be checked directly in either parity.
For each finite set of ordinary Weyl labels, the exact product
multiplier tends to one and distinct labels have distinct residues
for all sufficiently large \(N\). Norms of smooth Fourier tails
are bounded by their absolute coefficient sums. This gives both
the product and normalized Hilbert–Schmidt laws. In the scaled
commutator the error after replacing \(2\sin(\pi D/N)\) by
\(2\pi D/N\) is bounded in operator norm by a constant times
\(N^{-2}\sum_{v,w}|c_v(a)c_w(g)|\,|\det(v,w)|^3\).
Here we used \(N|\sin x-x|\le N|x|^3/6\); the weighted sums
are finite. Applying Duhamel while the smooth test symbol is
transported by the fixed-time Hamiltonian flow gives an operator
norm Egorov remainder tending uniformly to zero on that time
interval. For the translations the Weyl covariance is exact,
since the labels are \(mz\) and \(m/N=1/d\). No odd-dimensional
kernel or even alias estimate is needed for this qualitative argument.
The [fixed-time overlap lemma](egorov_overlap_rigidity.md) now applies
if the classical maps differ outside an area-zero set.

The preceding translation-rigidity proof applies at every fixed real
\(\tau\ne0\), because \(a=\tau/(2\pi)\) or its negative is nonzero.
Distinct real-analytic maps have a coincidence set of area
zero, by applying the zero-set property to their squared
difference in the usual torus embedding. Every nonidentity
entry tends to zero. Unitality and trace preservation handle
the identity row and column, so \({\cal C}_N\) tends to
\(B\mapsto\operatorname{Tr}(B)I/d\) in fixed finite dimension.

The normalized vectorization of \(U_N\) has components
\(U_{ia,jb}/\sqrt{dm}\). Its reduced density after tracing the
\(m\)-side indices is
\[
 \rho_{ij,k\ell}=d^{-1}{\cal C}_N(E_{j\ell})_{ik}.
\]
Thus \(\rho\to I/d^2\). The largest product-vector overlap is
\(\sqrt{\lambda_{\max}(\rho)}\to1/d\); in particular local
unitary pairs have no larger overlap. The normalized squared
distance of two unit vectors is twice one minus their real
overlap, proving the bound stated at the beginning. The [phase diagnostic](../../computations/verification/even_crt_phase_replay.py)
and [dense minor diagnostic](../../computations/verification/even_crt_minor_replay.py)
check finite subclaims, not this convergence. Neither this nor the
antipodal comparison decides weak Sine₂ for the original full spectrum.
