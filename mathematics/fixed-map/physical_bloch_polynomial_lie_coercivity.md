# A polynomial Lie coercivity estimate for the native Weyl kick

**BGS-TRACE-528 (scoped).**

This is a finite-dimensional estimate uniform in the degree of the
tensor representation. It replaces a long chain of iterated Lie
brackets or large Vandermonde interpolation by a polynomial-time
one-parameter control. Its application is to the compatible-Bloch
cocycle and uses the separately proved relative-error Fermi golden rule;
it does not give a pinned, fixed-coupling Heisenberg estimate.

Let \(N\ge3\) be odd and use the standard finite Weyl clock \(Z=W_{1,0}\)
and shift \(S=W_{0,1}\). Let \(\rho\) be the unitary representation
\(\operatorname{Ad}^{\otimes s}\) on \(s\) matrix slots, \(s\ge1\),
or any reducing subrepresentation. Denote by \(D_X\) the complex-linear
Lie differential in the convention that \(D_H\) is self-adjoint
for Hermitian \(H\) and \(\rho(e^{itH})=e^{itD_H}\). Then
\(\|D_X\|\le2s\|X\|\). Write \(P_{\rm Haar}\) for the invariant
projection, and for a vector \(g\) let
\[
  \epsilon(g)=\max\{\|D_Zg\|,\|D_{Z^*}g\|,\|D_Sg\|,\|D_{S^*}g\|\}.
\]
There is an absolute constant \(C\) such that
\[
      \|g-P_{\rm Haar}g\| \le C s N^6 \epsilon(g).                 \tag{1}
\]
For the native cocycle score \(Kg\), defined by multiplication by
the Lie differential of the analytic native Hamiltonian on its
base circle, Parseval and the four nonzero native Fourier
coefficients give \(\epsilon(g)\le C_0\|Kg\|_{L^2}\), on every
base-constant vector. This is a fixed physical list of coefficients.

## Resolve all adjacent generators by a stable Gram matrix

Use centered coordinates only as needed for modular labels. As
ordinary matrix entries, \(Z\) is diagonal with entries
\(e^{2\pi i j/N}\); up to relabeling orientation, \(S=\sum_j E_{j+1,j}\)
with cyclic subscripts. Put
\[
  \theta=\pi/2+\pi/(2N),\qquad H=\tfrac12(e^{i\theta}Z+e^{-i\theta}Z^*).
\]
Its adjacent gaps are
\[
 \delta_j=H_{j+1,j+1}-H_{jj}
       =-2\sin(\pi/N)\sin(\theta+2\pi(j+1/2)/N).
\]
They are all distinct, including the cyclic pair. Indeed for
\(j\ne k\bmod N\),
\[
 |\delta_j-\delta_k|
   =4\sin(\pi/N)|\sin(\pi(j-k)/N)|
            |\cos(\theta+\pi(j+k+1)/N)|\ge16/N^3 .
\]
The two sine factors are at least \(2/N\). In the cosine
factor the argument is a midpoint between the possible zero
locations on the \(\pi/N\)-grid, so its modulus is at least
\(\sin(\pi/(2N))\ge1/N\). All endpoints are included.

For \(T=N^4\), the Gram matrix of the \(N\) functions
\(e^{iu\delta_j}\) in the unit-normalized \(L^2[0,T]\) has
ones on its diagonal and off-diagonal row sum at most
\[
   \frac{2(N-1)}{T\min_{j\ne k}|\delta_j-\delta_k|}\le \frac18 .
\]
The same lower bound \(7/8\) for its quadratic form holds on
Hilbert-space-valued coefficients. Therefore
\[
  \tfrac78\sum_j \|D_{E_{j+1,j}}g\|^2
   \le \frac1T\int_0^T
       \|D_{\operatorname{Ad}(e^{iuH})S}g\|^2\,du .
\]
Unitary covariance of \(D\) and
\(\|(\rho(e^{-iuH})-I)g\|\le u\|D_Hg\|\) show that the
integrand's square root is at most \((1+2sT)\epsilon(g)\).
Apply the same argument to \(S^*\), with the negative gaps.
Hence **every** adjacent off-diagonal matrix unit in both
directions has Lie score at most \(2(1+2sN^4)\epsilon(g)\).
The proof is uniform in \(s\); it does not invert a
Vandermonde with growing tensor degree.

## Average an adjacent-control path to Haar

For each adjacent pair let
\(X=i(E_{j+1,j}+E_{j,j+1})\) and
\(Y=E_{j+1,j}-E_{j,j+1}\) be skew-Hermitian generators.
The corresponding group flows have speed on \(g\) at most
\(4(1+2sN^4)\epsilon(g)\). Every element of the corresponding
two-dimensional \(SU(2)\) has a three-factor Euler
decomposition around these two axes with times bounded by a
fixed multiple of \(\pi\).

Every \(U\in SU(N)\) is a product of \(O(N^2)\) such adjacent
\(SU(2)\) operations. One concrete algorithm clears the
entries below the diagonal of each successive column
from bottom to top using adjacent row rotations. The
cleared columns remain cleared during later steps. The
triangular unitary left over is diagonal, with entries of
modulus one and product one; implement it by \(N-1\)
adjacent determinant-one diagonal rotations, reducing their
angles modulo \(2\pi\). This gives an absolute bound on the
word length. Exact telescoping on the *original* vector,
\[
  \rho(U_L\cdots U_1)g-g
      =\sum_{j=1}^L \rho(U_L\cdots U_{j+1})(\rho(U_j)-I)g ,
\]
then bounds \(\|\rho(U)g-g\|\) by
\(C'N^2(1+sN^4)\epsilon(g)\) uniformly over all \(U\).
Averaging over Haar gives (1), since \(N,s\ge1\). This does
not assume any primeness of \(N\) or any simple spectrum
of the native Floquet map.

## Consequence for a quantitative compatible-boundary theorem

In the separate relative-error Schur argument, a near-peripheral
mode has a second-order loss comparable to \(\|Kg\|^2\)
after the actual native paired Fourier seed phases have been
aligned. Combined with (1), this gives a gap of the form
\(c\beta^2/(s^2N^{12})\) whenever the constants in that
argument are uniform under \(s|\beta|\ll1\), \(\beta=Nt\).
This final paragraph spells out the implication, not a
substitute for the relative-error proof. At \(t_N=N^{-3}\)
and \(s=O_k(N)\) the resulting gap is bounded below by
\(c_k N^{-18}\). A compatible return clock of order \(N^{20}\)
then yields exponentially small balanced mixed moment errors,
even after paying the \(N^{2s}\) trace dimension and summing
the polynomially many fixed-order microscopic Fourier
modes. Passing to the usual CUE local limit additionally
requires the signed permutation insertions, an independent
uniform spectral origin, and approximation of factorial
tests. The resulting ensemble is not the original
fixed-kick, fixed-twist Heisenberg family.
