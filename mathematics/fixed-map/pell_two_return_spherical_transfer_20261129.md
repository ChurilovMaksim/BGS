# Spherical transfer of a finite second-return certificate

This is an exact **transfer lemma** in normalized Hilbert–Schmidt norm.
The numerical corollary below explicitly states its finite inputs; there
is no extrapolation as \(N\to\infty\).

Let \(V,E\) be unitary \(N\times N\) matrices, \(P\) the off-diagonal
orthogonal projection in a fixed basis, and \(q=\|PE\|_{2,N}>0\).
If \(\|V-E\|_{2,N}\le d<\sqrt2\), then
\[
 \|PV\|_{2,N}\ge
 (1-d^2/2)q-d\sqrt{1-d^2/4}\sqrt{1-q^2}.
\]
The complex matrix space is regarded as a real Hilbert space. Put
\(T=PE/q\), so \(\langle T,E\rangle_{\mathbb R}=q\). Write
\(V=aE+v\), \(v\perp E\); then \(a\ge1-d^2/2>0\) and
\(\|v\|=\sqrt{1-a^2}\). Cauchy–Schwarz for the transverse component
of \(T\) gives the estimate, by monotonicity in \(a\). The result
retains the normalization \(\|V\|=\|E\|=1\), unlike the chord
subtraction \(q-d\). In particular the right side is increasing in
\(q\). Also \(\lvert\operatorname{tr}_N V\rvert\le
\sqrt{1-\|PV\|_{2,N}^2}\) by Cauchy–Schwarz on the diagonal.

The [Lean module](../../formalization/Bgs/PellSphericalTransfer.lean)
proves the underlying real-inner-product estimate for any self-adjoint
idempotent projection and the exact rational comparisons. It does not
instantiate the physical numerical premises.

## Original numerical corollary

The archived inputs in this subsection were stated conditionally. The
[follow-on finite certificate](pell_u207_spherical_certificate_20261129.md)
independently establishes the needed inputs at \(N=u_{207}\) and gives
the sharper bound \(\lvert\operatorname{tr}_N U_N^{414}
vert<0.689061\).
Neither statement gives an asymptotic second-return estimate.

Take \(N=u_{207}\), \(R=414\), \(\tau=10^{-80}\), and
\(V=\rho^{-2}U_N^{R}\) where \(M_N^{207}=\rho I\).
In the raw modular Weyl convention let \(B\) be the sum of the 207
linear Egorov transports of \(A_N\), and \(E=\exp(2i\tau NB)\).
Here \(P\) refers to the position basis. The two numerical inputs
for the transfer are
\[
 \|V-E\|_{2,N}<0.10732,\qquad
 \|PE\|_{2,N}^2>
 L=\frac{32}{33}\left(0.379\cdot3.90774-\frac{113}{6250}
                                             \cdot45.92526\right).
\]
They concern the order error and the finite commutator test, respectively.
The Weyl-moment replay accompanying this note checks integer labels
and recomputes the midpoint moments; it does not provide a new,
independent floating-point roundoff proof or reproduce the ordered
product bound. The derivation below uses only the two input inequalities as hypotheses;
the follow-on certificate supplies the separate end-to-end check.

Substituting outward rational enclosures
\(\sqrt L>0.7943465\), \(\sqrt{1-L}<0.607465\) and
\(\sqrt{1-d^2/4}<0.99856\) at \(d=0.10732\) gives
\(\|PV\|_{2,N}^2>0.52515\) and
\(\lvert\operatorname{tr}_N V\rvert<0.68910\). Then
\(\inf_{|\zeta|=1}\|V-\zeta I\|_{2,N}>0.7885\), by the exact
squared distance \(2-2|\operatorname{tr}_N V|\).
If a fraction \(f\) of the original phases is within \(16/N\)
turns of any rotated \(R\)-grid, their folded moment obeys
\(f(1+\cos(2\pi R\,16/N))-1\le
|\operatorname{tr}_N U_N^R|\). The elementary cosine bound and
\(\pi<22/7\) exclude \(f\ge0.8446\).
The [rational replay](../../computations/verification/pell_half_displacement_replay.py)
checks the transfer arithmetic separately from the Weyl moments.
