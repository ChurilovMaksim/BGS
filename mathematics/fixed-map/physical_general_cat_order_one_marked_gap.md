# An explicit order-one marked gap response for analytically kicked hyperbolic cats

**BGS-TRACE-533 (scoped).**

This theorem concerns the genuine eigenphases and eigenvectors of the
**original kicked operator**, but with an explicitly prescribed matrix
mark. It does not assert that unweighted gaps depart from CUE. It
extends the native fixed-shift calculation to general polarizations
and gives a dimension-uniform finite error.

Let \(T=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)\in
SL_2(\mathbb Z)\) have \(L=a+d>2\), and let \(N\ge3\) be odd and coprime
to \(c\). In the polarized modular Weyl convention from the
[general Dirichlet theorem](physical_general_cat_dirichlet_sheet_dominance.md),
let \(M_N\) be its exact cat quantization. Let
\(U_N(t)=e^{iNt A_N}M_N\), where \(A_N\) is the Weyl quantization
of a real analytic symbol. We use ordinary midpoint Weyls \(W_{p,q}\)
for the symbol; their difference from modular Weyls is a unit scalar
sign, and only Fourier magnitudes enter the perturbation bound.

Set \(z=c\), \(k_1=1-d\), \(k_2=a-1\), and \(r=k_2-k_1=L-2\).
They satisfy
\[
                  T(k_1,z)=(k_2,z).
\]
Choose a unit-modulus periodic mark
\[
 b_N(v)=e^{\pi i(k_1+k_2)v}
  \operatorname{sgn}\!\cos\big(\pi r v-\pi r z/(2N)\big),\qquad
 (B_N\psi)(x)=b_N((x+z/2)/N)\psi(x+z).
\]
At a zero of cosine assign either sign; on the actual odd grid
there is no zero for this particular choice of phase. Periodicity
follows since the sign and the exponential acquire the same
parity factor when \(v\) increases by one. The total cyclic
variation of this mark is bounded by an absolute function of
\(|k_1+k_2|\) and \(r\), independent of \(N\).

In **any** orthonormal eigenbasis of \(U_N(t)\), including arbitrary
orthonormal bases in degenerate eigenspaces, let \(e^{2\pi i\phi_j}\)
be its eigenvalues and set
\[
  \nu_{B,N}=\frac1N\sum_{i,j}|(B_N)_{ij}|^2\,
                   \delta_{\phi_j-\phi_i\;{\rm mod}\;1}.
\]
This is a probability because \(B_N\) is a unitary. If \(M=N/\gcd(N,r)\),
then
\[
 \left|\left|\int e^{2\pi ix}\,d\nu_{B,N}(x)\right|
                  -\frac{1}{M^2\sin^2(\pi/(2M))}\right|
        \le C_{T,g}|t| .                                            \tag{1}
\]
Thus every sufficiently small fixed \(t\), independently of \(N\),
has a genuine order-one marked gap nonuniformity:
\[
  \liminf_N\|\nu_{B,N}-{\rm Haar}_{\mathbb T}\|_{\rm var}
       \ge 4/\pi^2-C_{T,g}|t| .
\]
Here \(\|\cdot\|_{\rm var}\) denotes the full variation norm.
Neither statement requires or evaluates an unweighted gap law,
or even asserts that the marked measures themselves converge.

## Exact bare optimization

Expand any displacement-\(z\) coordinate unitary in the orthonormal
modular Weyl basis \(W_{k,z}^{\rm mod}\). Its coefficients
\(\gamma_k\) are the finite Fourier transform of its midpoint
mark, up to unit scalar phases. Exact finite cat covariance
means that only the \(k_1\)-term can meet the same displacement
after conjugation: the lower-coordinate condition is
\(c k+d z=z\bmod N\), with unique solution \(k=k_1\).
The resulting frequency is \(k_2\). Thus the absolute marked
first moment at \(t=0\) is exactly \(|\gamma_{k_1}\gamma_{k_2}|\).

For any unit-modulus sampled mark, the sum of magnitudes of its
two selected Fourier coefficients is at most
\[
  \frac{2}{N}\max_\vartheta
  \sum_{x\bmod N}|\cos(\vartheta+\pi r x/N)|
    =\frac{2}{M\sin(\pi/(2M))}.
\]
For the inequality align their two phases before pairing with
the mark and bound each pointwise absolute value. For the
equality, the phases \(r x/N\bmod1\) form a uniform \(M\)-grid
with equal multiplicity. On each sign interval the sum of
absolute cosines is the projection onto a diameter of the
sum of \(M\) consecutive unit vectors spaced by \(\pi/M\).
This sum has magnitude \(1/\sin(\pi/(2M))\) by the finite
geometric series. When \(M\) is odd, at \(\vartheta=0\) the
signed vectors are symmetric about the real axis and achieve it
(the case \(M=1\) is immediate). The arithmetic-geometric mean
inequality now bounds the coefficient product by the right
side of (1)'s bare value.

For the specified \(b_N\), the midpoint samples cancel the
extra cosine phase, and the two Fourier coefficients arise
by multiplying the same real sign sequence by opposite
half-difference phases. They therefore have equal magnitudes,
with sum attaining this cosine optimum. Modular Weyl phases do
not affect either magnitude. This proves not just a bare limit
but the exact maximum among all unitary displacement-\(z\)
coordinate marks.

## Dimension-uniform Duhamel comparison with the actual kicked map

For an ordinary mode \(W_{p,q}\), the two products with \(B_N\)
share the same terminal shift. Comparing their diagonal
coefficients yields the elementary trace-norm inequality
\[
     \|[W_{p,q},B_N]\|_1
          \le |q|\,\operatorname{TV}_{\rm cyc}(b_N)+2\pi |p z|.
\]
Indeed the sampled differences of \(b_N\) telescope over
\(|q|\) neighboring shifts, whose total variation is at most its
cyclic variation. The remaining Weyl phase multiplies by
\(e^{2\pi i p z/N}\), costing at most \(2\pi|p z|\) after summing
the \(N\) rows. Each displacement is a permutation matrix
times one diagonal, whose trace norm is the sum of the
absolute diagonal coefficients. The bound also holds when
\(q\) traverses the cycle repeatedly.

The analytic Fourier summation of the displayed bound is a
constant \(C_{T,g}\) independent of \(N\), so
\(\|[A_N,B_N]\|_1\le C_{T,g}\). The actual Fourier coefficient
of the marked probability is the normalized trace
\(N^{-1}\operatorname{Tr}(B_N^*U_N(t)^*B_NU_N(t))\).
Duhamel, with the exponent \(Nt\), shows that its difference
from the bare coefficient is at most
\(|t|\|[A_N,B_N]\|_1\). This proves (1). In particular the
fixed explicit change from Haar has not been inferred from
classical approximation or from the spectrum of an
auxiliary evolution.

## Conditional eigenstate version under ordinary fixed-time Egorov

For completeness the order-one conclusion can be made density-one
per initial eigenstate under two usual hypotheses: fixed-time Egorov
for smooth symbols of this quantization, and ergodicity of its
classical invariant area. It does not require long-time operator
Egorov or simple quantum spectrum. The finite first-moment bound
(1) itself did not require these hypotheses.

Use the fixed limiting midpoint mark
\[
 b(v)=e^{\pi i(k_1+k_2)v}\operatorname{sgn}\cos(\pi r v)
\]
and include the unit-modulus momentum shift factor \(e^{2\pi i z p}\)
in its symbol \(b_\mathrm{full}\). The \(N\)-dependent phase adjustment
in \(b_N\) changes only boundedly many sampled positions within
\(O(1/N)\) of the fixed seams. The resulting difference of the
finite operators is \(o(1)\) in normalized Hilbert--Schmidt norm.
Smooth the fixed jump on strips and approximate it in \(L^2\);
bounded smooth approximants yield the same Hilbert--Schmidt
approximation by finite midpoint quantization. For each fixed \(h\)
the operator
\(Q_{h,N}=B_N U_N^h B_N^* U_N^{-h}\) therefore has symbol
\(b_\mathrm{full}(x)\overline{b_\mathrm{full}(F^{-h}x)}\) in
the same approximation sense, using only fixed-time Egorov and
bounded products. Here \(F\) is the map in the convention that
\(U_N^{-1}\operatorname{Op}_N(a)U_N\) pulls \(a\) back by \(F\).

Let \(\nu_{i,N}\) denote the row-wise marked probability for an
actual initial eigenstate \(i\) after applying the **adjoint mark**
\(B_N^*\): weights \(|(B_N)_{ij}|^2\) at the final-minus-initial
phase \(\phi_j-\phi_i\). Equivalently, applying \(B_N\) gives the
same aggregate law when it is recorded with initial-minus-final
orientation and the source and target indices interchanged. Its \(h\)-th Fourier coefficient is exactly
\(\langle i,Q_{h,N}i\rangle\). Center \(Q_{h,N}\) by the area
integral of its limiting symbol. In every actual eigenbasis its
diagonal entries are unchanged by finite averages of conjugation
by \(U_N\). The mean squared centered diagonal entry is bounded
by the normalized Hilbert--Schmidt norm squared of this finite
operator average. Taking \(N\to\infty\) for each fixed average
length, then the length to infinity, makes this bound zero by
the classical mean ergodic theorem. The smoothing error is
taken to zero separately; no rates of ergodicity enter.

Thus for each fixed \(h\) the Fourier coefficient of \(\nu_{i,N}\)
converges in eigenstate density to
\(\int \overline{b_\mathrm{full}(x)}\,b_\mathrm{full}(F^h x)\,dx\).
A diagonal choice of the finite set of tested harmonics gives a
density-one collection of eigenstates whose full marked measures
converge weakly. The limiting autocorrelation is positive
definite and hence defines a probability on the circle; compactness
and uniqueness of all Fourier moments also give this directly.
By (1) its first harmonic is bounded away from zero at sufficiently
small fixed coupling. This statement remains about the marked
quantities and cannot be substituted for an unweighted spacing law.

## The whole bare marked law and a stable half-circle contrast

The marked bare probabilities have a particularly simple weak
limit, for every \(T\) in the theorem. Let \(u_0=0,u_1=1\) and
\(u_{h+1}=Lu_h-u_{h-1}\), \(L=\operatorname{Tr}T>2\). Exact
\(T^h=u_h T-u_{h-1}I\) shows that a Fourier carrier \((k,c)\)
can retain its vertical displacement under a bare \(h\)-step
flight only if
\[
           k=(u_{h-1}+1)/u_h-d .
\]
At \(h=1\) this is the carrier \(k_1\) already used. At every
fixed \(h\ge2\) one has \(0<u_{h-1}+1<u_h\), so there is no
integer solution. For any fixed finite spatial Fourier
approximation to \(b\), the finite modular condition is then
also impossible for large enough \(N\), because all tested
carriers and \(T^h\) are fixed. The difference between the
actual sampled mark and the fixed Fourier approximation
can be made arbitrarily small in normalized Hilbert--Schmidt
norm; this follows by smoothing its finitely many jumps and
taking the Riemann sum. The traces paired with their conjugates
are continuous for these bounded HS approximations. It follows
that all higher bare harmonics vanish in the limit. The first
harmonic is \((-1)^{(k_1+k_2)c}4/\pi^2\) with the modular
Weyl convention above, up to complex conjugation which does
not change that real sign. Thus the bare limiting density is
\(1+(8/\pi^2)\cos(2\pi(x-x_0))\) for \(x_0=0\) or \(1/2\).

The half-circle centered at \(x_0\) has bare mass exactly
\(1/2+8/\pi^3>0.75\). A strict inequality such as \(>0.70\)
also holds at sufficiently small fixed \(|t|\) and sufficiently
large \(N\), with the threshold allowed to depend on \(T,g\).
For a proof independent of the existence of a marked limit,
choose a smooth lower approximation to that interval with
bare expectation \(>0.73\), and then a trigonometric lower
polynomial by uniform approximation followed by a small
constant subtraction. It has some fixed finite degree \(H\).
For every \(h\le H\), write \(U_N(t)^h M_N^{-h}\) as a product
of exponentials whose generators are \(M_N^j A_N M_N^{-j}\)
for \(0\le j<h\). Iterated unitary telescoping compares
conjugation of \(B_N\) by this product with the bare one,
using the commutator bound from (1) on each transformed
Fourier label \(T^j n\). Its sum is at most \(C_{T,g}\lambda^h|t|\)
since \(\|T^j n\|\le C_T\lambda^j\|n\|\). Thus for the finitely
many harmonics in the chosen lower polynomial, the physical
expectation stays within \(0.03\) of the bare limit after
decreasing \(|t|\) and increasing \(N\). This gives a physical
finite half-circle probability comparison, without using
ergodicity or the conditional eigenstate result above.

## The Haar matrix comparator is distinct from unweighted CUE

For \(N>|z|>0\) the mark \(B_N\) is traceless. If the entire
matrix \(V\) were Haar on \(U(N)\), its first marked gap harmonic
\(N^{-1}\operatorname{Tr}(B_N^*V^*B_NV)\) would have mean zero
and second absolute moment \(1/(N^2-1)\), by Schur
orthogonality of the adjoint action on traceless matrices;
the mark has normalized Hilbert--Schmidt norm one.
Thus (1) genuinely distinguishes the actual quantization from a
Haar-random matrix in this marked experiment. The conclusion
concerns the interplay between eigenvectors and eigenphases,
not the eigenphase marginal by itself.
