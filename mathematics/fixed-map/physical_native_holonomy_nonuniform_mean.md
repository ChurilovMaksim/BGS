# The first geometric holonomy mean is nonzero at the literal kick

Keep \(F_\tau=C_\tau L\), with the real Hamiltonian kick
\(X=-J\nabla g/(2\pi)\), and let \(H_\tau\) be the identity-homotopic
near-identity conjugacy \(F_\tau H_\tau=H_\tau L\).
Use the same real lifts as the symbol identification (J10).
Write
\[
  \mu_b(\tau)=\int_{\mathbb T^2} e(b\cdot H_\tau^{-1}(z))\,dz,
  \qquad e(x)=\exp(2\pi i x).
\]
For \(b=(1,0)\), as \(\tau\to0\)
\[
 \mu_b(\tau)=-\sqrt2\pi(1/20+i/200)\tau+
        O\big(10^{15}|\tau|^{3/2}+10^{48}|\tau|^2\big).
\]
In particular \(|\mu_b(10^{-80})|>.22\cdot10^{-80}\).
The raw Weyl parity scalar is \(+1\) for this b. The result
is a statement about the classical holonomy symbol mean, not
that the quantum weighted trace band equals that mean.

## M1. Quantitative inverse expansion

Use the explicit Wiener-algebra contraction in the
[physical modulus proof](physical_primitive_diagonal_phase_modulus_joint_20261208.md),
the graph equation \(h_\tau\circ L-Lh_\tau=R_\tau\circ(\mathrm{id}+h_\tau)\),
with \(F_\tau=L+R_\tau\) and \(H_\tau=\mathrm{id}+h_\tau\).
It applies throughout the complex parameter disk
\(|\tau|\le10^{-30}\): the local complex Hamiltonian solution and
the real-Wiener substitution estimates extend with the same absolute
values to this disk. More explicitly the spatial strip for \(R_\tau\)
has width \(10^{-4}\), its sup norm is at most \(10^4|\tau|\), the
stable/unstable cohomological inverse has norm less than twenty,
and the geometric sums used for substitution and its derivative
are bounded by \(10^8\) and \(10^{13}\). This leaves a contraction
well below one at the stated radius inside the same Wiener ball.
Holomorphy follows by the uniformly convergent contraction iterates.
In particular the bound \(\|h_\tau\|_\infty\le10^{14}|\tau|\)
holds on the disk, and Cauchy gives
\[
       h_\tau=\tau h_1+O_\infty(10^{46}|\tau|^2)
\]
for the literal interval. These constants are deliberately loose.

The linear derivative \(u_1=-h_1\) of the inverse satisfies
\[
                  u_1(Lz)-Lu_1(z)=-X(Lz).
\]
It has \(C^{1/2}\) norm at most \(10^6\). Indeed the inverse
stable/unstable geometric series multiplies coefficient magnitudes
by \(O(\lambda^{-|j|})\), and frequencies along each real lattice
orbit are bounded by \(10\lambda^{|j|}|p|\). Weighting the Fourier
sum by \((1+|p|)^{1/2}\) gives a convergent
\(\sum \lambda^{-|j|/2}\), multiplied by the fixed finite Fourier
norm of X. The coefficient sum of g is less than two and
\(|p|_1\le 11\), enough for the concrete bound with ample room.
Since \(H_\tau^{-1}(z)=z-h_\tau(H_\tau^{-1}(z))\), composition
with this \(C^{1/2}\) derivative gives the uniform expansion
\[
 H_\tau^{-1}(z)=z+\tau u_1(z)+
   O_\infty(10^{14}|\tau|^{3/2}+10^{46}|\tau|^2).
\]
Expanding the exponential for fixed \(b=(1,0)\) leaves the same
specified error with the conservative constants of the theorem.
A differentiable spatial conjugacy is not assumed.

## M2. One lattice orbit, exact first coefficient

Put \(S=L^{-1}\), \(T=L^{-t}\), and \(p_j=(L^t)^j p\).
Let \(a_j=\widehat{u_1}(p_j)\) and
\(v_j=\widehat X(p_j)=-iJp_j g_{p_j}\).
The equation in M1 gives \(a_{j+1}=S(a_j+v_j)\).
For the stable and unstable projections of S the bounded solution
is
\[
 a_j^s=\sum_{r<j} S^{j-r}v_r^s,\qquad
 a_j^u=-\sum_{r\ge j} S^{j-r}v_r^u .
\]
Since \(p_j\cdot S^{j-r}v=p_r\cdot v\) and
\(p_r\cdot v_r=0\) (the perturbation is Hamiltonian),
\[
                  p_j\cdot a_j=\sum_r p_r\cdot v_r^s.
\]
There are only finitely many nonzero forcing terms on this orbit.
At \(p=-b=(-1,0)\) the orbit meets the Fourier support only at
p itself: after one step in either direction its second coordinate
has modulus 4, and the explicit hyperbolic recurrence then
increases that modulus in both directions. But the literal
ordinary g has second Fourier coordinate in \(\{-1,0,1\}\).
In coordinates \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\)
the stable projection is
\(\left(\begin{smallmatrix}1/2&-1/\sqrt2\\-1/(2\sqrt2)&1/2\end{smallmatrix}\right)\),
so \(p\cdot P_s(S)Jp=1/\sqrt2\). Hence
\(b\cdot\widehat u_1(-b)=i g_{-b}/\sqrt2\).
The literal harmonic is \(g_{(-1,0)}=1/20+i/200\).
It follows that the derivative of \(\mu_b\) at zero is
\(2\pi i\, i g_{-b}/\sqrt2=-\sqrt2\pi g_{-b}\), as claimed.
At the literal kick the stated remainder is below \(10^{-104}\),
whereas the leading modulus exceeds .22 times \(|\tau|\).
