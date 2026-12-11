# Removing arbitrary weak coordinate defects of the original kick

**BGS-TRACE-545 (scoped).**

This is a fixed-coupling pinned theorem. Write \(E_u=\exp(iu\tau N A_N)\),
\(U=E_1M_N\), \(\tau=10^{-80}\), with the original generator and
metaplectic step. The proof in fact applies uniformly to every real
\(0<|\tau|\le10^{-25}\), with the same matrix model and both signs.
We first prove the *dressed* short clock estimate
\[
  \sup_{u,v\in[0,1]}\max_{x,y}|(E_{-u} U^r E_v)_{xy}|
      \le 200^r/\sqrt N,\qquad r\ge1,
\tag{1}
\]
for all sufficiently large odd \(N\), with the threshold independent of
\(r,u,v,\tau\) on that interval. The useful clocks are only up to a small multiple of \(\log N\).
The plain short-clock estimate does not by itself imply (1).

Let \(R=\lfloor\log N/(8\log(400))\rfloor\), and let \(P\) be the
orthogonal projection on any \(d\le N^{1/4}\) distinct coordinate sites.
No location, separation or relation to a zero of a Jacobi bond is
assumed. Take any Hermitian dimensionless addition \(W=PWP\) to the
true kick exponent, with \(\epsilon=\|W\|\le R/N\); it changes the
generator by \(W/(\tau N)\). Define the exact mark and its coefficients
\[
 V(z)=e^{i(\tau N A_N+(z-1)W)}M_N,\qquad
 C_{m,k}=[z^k]V(z)^m,\qquad a_{m,k}=\operatorname{Tr}C_{m,k}.
\]
Thus \(V(1)=U\) and \(V(0)\) deletes \(W\) in the appropriate comparison
direction. This represents deletion of an actual defect whenever \(W\)
is the chosen component of the original generator; no locality
assumption is made on the complement.

For each fixed \(b>0\) and all \(1\le m\le bN\),
\[
 \sum_{k\ge2}\|C_{m,k}\|_1\le C_b\,d(N\epsilon)^2/R.       \tag{2}
\]
For \(C=\int_0^1 iE_u W E_{-u}\,du\), both
\(a_{m,1}\) and \(\operatorname{Tr}U^m-\operatorname{Tr}V(0)^m\)
equal \(m\operatorname{Tr}(CU^m)\) up to the error in (2). On any
consecutive \(H\)-clock window in \([1,bN]\) the root mean square of the
latter raw trace difference is at most
\[
 C_b\left[dN\epsilon\sqrt{H^{-1}+R^{-1}}
               +d(N\epsilon)^2/R\right].                       \tag{3}
\]
A circle matching moves every phase in turns by at most
\(C\epsilon/R\). In particular all these effects vanish on their
indicated scales for fixed \(d\) and \(\epsilon=O(N^{-1})\) as
\(H\to\infty\); the weak local point-process law after uniform
origin is then invariant under the change. The theorem does not show
such a law for either map. Nuclear convergence is for the internally
coherent marked coefficients, not for individual word absolute values.

## Dressed short-clock kernel

Use the physical comb representation
\(h=(2\pi N)^{-1}\), \(L=S^{-1}\). Integer symplectic Egorov is exact
for Weyl shifts on the plane, so moving a periodic kick across \(\mu_L\)
only changes its finite symbol to \(a\circ L^{-1}\), an integer linear substitution.
In
\(E_{-u}U^r E_v=E_{1-u}M_N(E_1M_N)^{r-1}E_v\),
move the final kick through the last \(M_N\). Thus there are exactly
\(r\) metaplectic links. Each is preceded by one native kick except
possibly the first and last; a link can have two consecutive kicks
when they coincide. The symbol of the transported kick has total
frequency radius at most \(7\cdot9<80\), with the same coefficient
absolute sum \(<2\). The sum of absolute Hamiltonian times for any
one link is less than \(3|\tau|/(2\pi)<10^{-24}\).
The same statement holds on the plane and commutes with the literal
odd-dimensional comb quotient.

For clarity, the exact one-link construction needed for this
nonautonomous endpoint extension follows from the
[analytic amplitude proof](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md)
as follows. Treat the two kicks (in their actual chronological order)
as one piecewise-constant finite Fourier generator with signs in its
coefficients if needed. No time derivatives of that generator occur.
On the phase-space tube of width .01 the symbol has sup norm
\(<400\) from \(2\exp(2\pi\cdot.01\cdot80)\); its vector field and
Jacobian have norms \(<10^6,10^{10}\), respectively, by multiplying
each differentiated coefficient by \(2\pi\cdot80\).
On total time \(<10^{-24}\), the characteristic displacement is
\(<10^{-18}\) and its derivative differs from identity by
\(<2\cdot10^{-14}\). The graph \(P_0=-3Q_0/4+q/4\) evolves piecewise
and has the same unique holomorphic inversion \(Q_0\mapsto Q\)
on the product spatial strip .004 by the contraction proof for the
plain link. The action correction \(G=F-F_0\) obeys
\(\|G\|_{.003}<10^{-21}\), integrating its time derivative at fixed
spatial endpoints across the two segments. Cauchy gives
\(\|G_Q\|_{.002}<10^{-18}\) and
\(\|G_{QQ}\|_{.002}<2\cdot10^{-15}\), and the corresponding mixed
Hessian bound. These estimates are uniform in the segment lengths
and in the real parts of both endpoints.

For the exact amplitude, (7)--(10) of that proof apply on both
segments with the **current** action and Fourier table, without
resetting the amplitude at the join. Here \(|c|=2\pi|l|<503\),
\(|\kappa|<10^6\), the conjugated Weyl multiplier has modulus \(<3\)
on .002 (its phase's imaginary part is
\(\le2\pi\cdot80\cdot .002+503\|G_Q\|\)), and the avoidable
\(h^{-1}\) second term is bounded by
\(3(10^6+503^2\|G_{QQ}\|/2)<4\cdot10^6\).
Consequently the uniform first spatial-strip loss constant
is \(D_0=10^5\). Across the piecewise time interval the ordered
Dyson series with fixed strip reserve .001 has its \(j\)-th
term bounded by \((eD_0 |t|/.001)^j\): divide the strip reserve
into \(j\) equal pieces and use the time simplex volume. This
converges uniformly with amplitude bounded by 2, starting from
1 only at the bare metaplectic kernel. The exact equation on real
(h>0) holds on each segment and the kernels agree at the join.
Uniqueness for the two bounded kick equations therefore identifies
the link kernel; this is not a two-kick semiclassical approximation.

For a chain of these possibly different links, the
[plain open-chain proof](fixed_power_plane_comb_flatness.md) now
uses the common small Hessian bound and amplitudes at most 2.
The unperturbed Dirichlet Hessian, Weyl-word Gaussian regularization,
saturated complex contour, and exponential plane-kernel bound are
unchanged: none require the corrections on distinct links to be
identical. All periodic kicks commute with integer-lattice Weyl
translations, so the exact periodization likewise still has the
same bare metaplectic \(L^r\) and its at most \((3+2\sqrt2)^r\)
images. Thus the original final constant 200 suffices and proves
(1), including the one-link case with both endpoint kicks.

## Use the clock frame before integrating the dressed insertion

Fix \(u\) and write \(P_u=E_u P E_{-u}\). By (1), off-diagonal
overlaps of the projections \(U^jP_uU^{-j}\) at lags up to \(R\)
have operator norm at most \(dN^{-3/8}\). The block Gram bound
therefore gives norm at most 2 for their sum on every translated
window of length \(R\). In particular
\[
 \left\|\sum_{j\in J}U^j(iE_uWE_{-u})U^{-j}\right\|\le2\epsilon,
 \quad |J|\le R,
\]
by factoring through the direct sum of their ranges. Integrating
in \(u\) preserves this first-order op-norm bound, even though
\(C\) itself need not have coordinate support. Likewise the Bessel
bound for matrix elements of vectors in \(\operatorname{ran}P_u\)
holds at every clock origin, uniformly in \(u\).

The relative kick \(K(z)=V(z)U^{-1}\) has the exact expansion
\(I+(z-1)C+D(z)\) with
\(\|D(z)\|\le C_1\epsilon^2\),
\(\|D(z)\|_1\le C_1d\epsilon^2\) on \(|z|\le3\).
This follows from the ordinary ordered insertion series around the
actual Hermitian generator: a factor supplies the nuclear norm at
most \(d\epsilon\), and the simplex supplies \(1/j!\).
In each \(R\)-block of the ordered interaction product
\(V(z)^mU^{-m}=\prod_{j<m}U^jK(z)U^{-j}\),
the linear sum has norm \(O(\epsilon+R\epsilon^2)\) and the higher
product terms have norm \(O(R^2\epsilon^2)\). Here
\(R^2\epsilon\le R^3/N=o(1)\). Every prefix thus differs from identity
in op norm by \(O_b(\epsilon(1+m/R))\) for \(m\le bN\), since
\(N\epsilon/R\le1\). Telescoping the product, the nuclear remainder
after the linear insertion is
\(O(m d\epsilon^2+md\epsilon\cdot\epsilon(1+m/R))\),
at most the right hand side of (2). Cauchy on \(|z|=2\) gives summable
bounds for the individual coherent coefficients.
Cyclicity gives the trace of the linear insertion, and Bessel on each
translated \(R\)-window followed by the singular decomposition of
\(W\) and the \(u\) integral bounds its root mean square by
\(C_b dN\epsilon\sqrt{1/H+1/R}\). This gives (3).

Finally along the real interpolation \(V(s)\), its relative tangent
is an integral of \(iW\) dressed by the interpolated short kick.
Unitary Duhamel bounds the difference of each interpolated dressing
from \(E_u\) by \(O(\epsilon)\), and that of the \(r\)-step powers
from the actual ones by \(O(r\epsilon)\). Thus on length-\(R\)
windows the dressed-projection Gram row perturbation is
\(O(R^2\epsilon)=o(1)\), and for every normalized eigenstate even in
a degenerate eigenspace the mass in each corresponding dressed
projection is \(O(R^{-1})\). The angular derivative is therefore
\(O(\epsilon/R)\). Analytic local eigenphase branches and cyclic
matching give the stated global motion bound. As with the
[weak-bond matching](physical_native_heisenberg_weak_bond_shells_20261211.md),
this transfers bounded local Laplace tests by the common uniform
origin and exact first intensity, without any conclusion for unbounded
factorial tests.

[Finite controls](../../computations/verification/replay_native_dressed_comb.py)
check the integer Gauss slope, final midpoint phase and parity in nine
prime/composite odd dimensions; the dense endpoint chain and Duhamel
tests use a deliberately enlarged dimensionless kick. The corresponding
Lean identities verify the integer phase calculation only, not the
analytic strip estimates or Heisenberg-clock asymptotics.
