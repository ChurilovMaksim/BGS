# Arbitrary bounded-fibre tube removal in the adjacent physical plateau

**BGS-TRACE-688.**
Private analytic proof. Use the actual fixed, nonzero kicked map, odd N,
zero character and a fixed band \(I_N=[aN,bN]\cap\mathbb Z\),
\(0<a<b<\infty\). Write \(G=(\mathbb Z/N)^2\),
\(\tau_N=\operatorname{Tr}/N\), \(z_j=\tau_N(U^j)\),
\(B_j=U^j-z_j I\). In the ordinary Weyl convention
\(W_{(k,l)}f(x)=e_N(k(x+l/2))f(x+l)\) with real half, set
\[
 u_v=\tau_N(W_v^*U),\quad b_{m,v}=\tau_N(W_v^*B_{m+1}),\quad
 d_{m,v}=\overline{u_v}b_{m,v},\qquad A_m=\sum_{v\in G} d_{m,v}.
\]
Thus \(d_{m,0}=0\). Changing the lift of v only changes the same
unit sign in both coefficients, and the same cancellation holds in
passing to modular-half Weyls. In particular these are exactly the
summands of the [adjacent readout, TRACE-671](physical_native_adjacent_coherent_phase_gate.md),
without an additional symplectic Fourier transform.
Throughout \(e(t)=\exp(2\pi i t)\), \(e_N(t)=e(t/N)\).

## A1. Actual signed pairs, not just individual labels

Let \(\psi\) be Schwartz on \(\mathbb R^2\), and set
\[
 \Psi_N(v)=\sum_{a\in\mathbb Z^2}\psi((v+Na)/\sqrt N).
\]
Choose **arbitrary** maps \(\pi_m:G\to G\) with fibres of cardinality
at most D. They may depend on the clock, dimension and all data.
Then
\[
 \boxed{\quad \sum_{m\in I_N}\sum_{u\in G}|d_{m,u}|
      \left|\sum_{v\in G}d_{m,v}
                 \Psi_N(v-\pi_m(u))\right|
                       \le C_\psi\sqrt{D/\log N}.\quad}                 \tag{A1}
\]
There is no absolute value on each v term. In particular multiply
each row by an arbitrary coefficient of modulus at most one, including
the conjugate phase of its u summand. The theorem covers identity and
opposite labels, rotations \(S^{r_m}\) at arbitrary dates, arbitrary
invertible modular affine maps, and any permutation of labels. It
does not require a fixed matrix, fixed translation, or short times.
For the indicator of a fixed bounded planar domain with boundary
neighborhood area \(O(\epsilon)\) at width \(\epsilon\), the same
conclusion holds with \(o(1)\) at bounded D, uniformly in the maps.
This includes hard squares and disks, with either boundary convention.

In particular for these masks and bounded D put
\[
 R_{m,\pi}=\operatorname{Re}\sum_{u,v}
      \overline{d_{m,u}}d_{m,v}\big(1-\Psi_N(v-\pi_m(u))\big).
\]
Then \(\sum_{m\in I_N}\big||z_m|^2-R_{m,\pi}\big|=o(1)\)
**without a prior bound on the physical band energy**. This follows
from (A1) and the true adjacent identity as checked below. For
\(N=7^n\), on the canonical test \(w(t)=16(1-4|t-3/2|)_+^2\),
use the larger eigenvalue of [the split-line real quadrature, W21–W23]
in its stated regime \(H\log N/N\to\infty\). It follows that
\[
 \min_{\ell<T}\sum_m w(m/N)\lambda_{m,H}^+(z_0+v_\ell)
         =\sum_m w(m/N)R_{m,\pi}-2+o(1).                              \tag{A2}
\]
The right-hand side needs limit \(+2/3\), not zero, for the CUE band
target. The tubes removed here are in the **adjacent Weyl-label pair**
expansion, not geometric primitive-root pairs in the positive-lag graph.
For instance one may excise *all* pairs whose two Weyl chords differ
by at most \(c/\sqrt N\) in physical displacement, even about the image
of a chosen bare rotation. The residual signed sum is not evaluated.

## A2. A uniformly smooth one-step chirp on arbitrary lifted bins

For integer lifts \(v=(k,l)\), \(t=v/N\) in any fixed compact square,
there is a finite sum
\[
 u_v=\frac1N\sum_\nu a_{\nu,N}(t)e(N S_\nu(t))+O(N^{-2}),             \tag{A3}
\]
where the real phases and amplitudes have uniformly bounded fixed
derivatives on the square, with all constants uniform over the lifts.
Here neither a globally single-valued modular phase nor differentiability
of the error is needed.

Indeed use [the finite-grid one-step formula, (2),(6)–(8)](finite_grid_one_step_trace.md).
Its unnormalized Hilbert–Schmidt error \(O(N^{-3/2})\) contributes
\(O(N^{-2})\) to \(u_v\) by Cauchy, since \(\|W_v\|_{\rm HS}=\sqrt N\).
In \(\operatorname{Tr}(W_v^*V)\) the entries of the approximant are
\(V_{x,x+l}\) multiplied by \(e_N(-k(x+l/2))\). With lifted \(q=x/N\)
the four sheets, fixed smooth compact coordinate cutoffs \(\eta(q)\)
whose integer translates form a partition of unity, and Poisson alias j
give the phases
\[
 \Phi_{\ell,j}(q,t)=F(q,q+t_p+\ell)-t_q(q+t_p/2)-jq,\quad
          \ell=0,1,2,3,\quad j\in\mathbb Z .
\]
Here F denotes the actual one-step generating function of the cited
finite-grid calculation. This choice of lifts is exact on the sampled
lattice by its deck equations (6); adding N to x in the Weyl factor
also has no effect. Poisson summation leaves an outside scalar
\(C_N/(2\sqrt N)\) **after** division by N in \(u_v\).
The restricted second derivative is \(-1+O(\tau)\), uniformly negative
over the whole real line by the fixed strip bound on \(F-F_0\).
For all but finitely many j the derivative on the support of \(\eta\)
has size \(\gg 1+|j|\), so the integrals are
\(O_K((N(1+|j|))^{-K})\) by integration by parts.
For each remaining j there is one global critical point \(q_\nu(t)\)
on the real line; it and its fixed derivatives stay bounded by uniform
strict concavity and the implicit function theorem. Use its critical
value as \(S_\nu\). The smooth leading amplitude is
\[
 \frac{C_N e^{-i\pi/4}}{2}\,
  \frac{\eta(q_\nu) B_0(q_\nu,q_\nu+t_p+\ell)}
       {\sqrt{-\partial_q^2\Phi_{\ell,j}(q_\nu,t)}} .
\]
The one-dimensional stationary estimate is uniform even when the
critical point crosses a cutoff edge: in the global monotone Morse
coordinate \(\operatorname{sgn}(q-q_\nu)
 [2(\Phi(q_\nu,t)-\Phi(q,t))]^{1/2}\), the amplitude has fixed compact
support and bounded derivatives uniformly on the compact parameter
set. The integral error is \(O(N^{-3/2})\), including the subprincipal
amplitude \(h B_1\), and hence \(O(N^{-2})\) in (A3). This proves the
claimed finite smooth sum. Signs across the modular seam may vary:
for each bin simply use a consistent integer lift there. Both
\(u_v W_v\) and \(d_{m,v}\) are independent of this choice.

## A3. A square-root aperture is a bounded trace-class test

For a fixed smooth window \(\psi\) of compact support, a lifted integer
center t in a square of representatives, and an arbitrary linear
modulation \(e(\gamma\cdot n)\), consider the physical gate
\[
 Q_t=\sum_{n\in\mathbb Z^2}
    \overline{\psi(n/\sqrt N)e(\gamma\cdot n)}\,u_{t+n}W_{t+n}.
\]
Uniformly in t and \(\gamma\),
\[
 \|Q_t\|_1\le C_\psi,\qquad
 \left(\sum_{m\in I_N}|\tau_N(Q_t^*B_{m+1})|^2\right)^{1/2}
                      \le \frac{C_\psi}{\sqrt{N\log N}} .             \tag{A4}
\]
The trace norm is **unnormalized**. In the first estimate
the (A3) remainder has normalized Hilbert–Schmidt norm \(O(N^{-3/2})\)
by Weyl orthogonality on \(O(N)\) labels (no repetition on a fixed
bin for large N). Hence it has trace norm \(O(N^{-1/2})\), and its
normalized contraction has band norm \(O(N^{-1})\).

For each main term factor \(W_t\) to the left, using
\(W_t W_n=e((t_p n_q-t_q n_p)/(2N))W_{t+n}\).
Write \(x=t/N,\ y=n/\sqrt N\); the residual phase after removing
the constant and linear terms is
\[
 N\big(S_\nu(x+y/\sqrt N)-S_\nu(x)
                     -\nabla S_\nu(x)\cdot y/\sqrt N\big).
\]
Its fixed derivatives through order four are uniformly bounded on the
chosen compact y support by Taylor's formula. Absorb the Weyl scalar
and all linear modulations into \(e(-n\cdot z)\). Each term is now a
unit scalar times \(W_t\) multiplied by
\[
  \frac1N\sum_n f(n/\sqrt N)e(-n\cdot z)W_n
\]
for a fixed support, uniformly \(C^4\) family of multipliers f,
with norm \(O(\|\psi\|_{C^4})\). By [the pointwise parametrix,
(T4),(T8)](physical_native_raw_pointwise_quantum_parametrix.md)
this last matrix equals
\[
 \int_{\mathbb R^2}
     [f(\xi)e^{\pi|\xi|^2/2}]^\vee(y)
     |\varphi_{z+y/\sqrt N}\rangle\langle\varphi_{z+y/\sqrt N}|\,dy.
\]
The weight has \(L^1\) norm \(O(\|\psi\|_{C^4})\), giving the trace
norm bound. At each y, contraction against \(U^{m+1}\) after left
multiplication by \(W_t\) is \(N^{-1}\langle W_t\varphi,U^{m+1}\varphi\rangle\);
the two vectors are fixed over m and have bounded norms.
By (T8) its band norm is \(O(1/\sqrt{N\log N})\). The subtraction
of \(z_{m+1}I\) has the same bound since
\(z_j=\int\langle\varphi_x,U^j\varphi_x\rangle\,dx\) by the tight
frame, so \(\sum_{m\in I_N}|z_{m+1}|^2=O(N/\log N)\).
Integrate by the triangle inequality. This proves (A4).

Schwartz windows, not necessarily compact, satisfy the same bounds.
Partition the scaled n plane by smooth unit bins indexed by
\(l\in\mathbb Z^2\), with a fixed compact shape. Recenter n at the
nearest integer vector to \(\sqrt N l\), reducing the new center
modulo N using the exact sign cancellation. The residual amplitude
has \(C^4\) norm \(O_K((1+|l|)^{-K})\) for any K. Constant modulation
phases are immaterial and linear modulation remains linear. Sum the
absolutely convergent bin bounds.

## A4. Summing rows, including adaptive permutation graphs

Write
\[
 P_{m,t}=\sum_v d_{m,v}\Psi_N(v-t)=\tau_N(Q_t^*B_{m+1})
\]
with \(\gamma=0\). By (A4) the summed square over all \(N^2\) centers
and all clocks is at most \(C_\psi N/\log N\). On the other hand
\[
 \sum_{m,u}|d_{m,u}|^2\le C/N
\]
by (A3), \(\sum_u|b_{m,u}|^2=\|B_{m+1}\|_{2,\tau_N}^2\le1\),
and \(O(N)\) clocks. Cauchy–Schwarz now proves (A1) since
\(\sum_{m,u}|P_{m,\pi_m(u)}|^2\le D\sum_{m,t}|P_{m,t}|^2\).
This does not need uniformity of (T8) for vectors varying by clock:
every t is held fixed across the full band before summing in t.

Here is also the Fourier bookkeeping. For
\[
 F_m(\xi)=\sum_v d_{m,v} e_N(v\cdot\xi),\qquad
 \widehat\Psi_N(\xi)=N^{-2}\sum_v\Psi_N(v)e_N(-v\cdot\xi),
\]
the exact identity and its squared sum are
\[
 P_{m,t}=\sum_\xi \widehat\Psi_N(\xi)F_m(\xi)e_N(-t\cdot\xi),\quad
 \sum_{m,\xi}|\widehat\Psi_N(\xi)|^2|F_m(\xi)|^2
             = N^{-2}\sum_{m,t}|P_{m,t}|^2
             \le C_\psi/(N\log N).
\]
For arbitrary \(|\eta_{m,u}|\le1\), put
\(G_m(\xi)=\sum_u\eta_{m,u}\overline{d_{m,u}}e_N(-\pi_m(u)\cdot\xi)\).
Then \(\sum_{m,\xi}|G_m(\xi)|^2\le D N^2\sum_{m,u}|d_{m,u}|^2\le C DN\)
by fibrewise Cauchy and Parseval. Their pairing with
\(\widehat\Psi_N F_m\) gives (A1) by choosing the row phases.

For comparison the alternative **first absolute Fourier weight** also
obeys
\[
 \sum_{m,\xi}|\widehat\Psi_N(\xi)|\,|F_m(\xi)|^2\le C_\psi/\log N,\quad
 \sum_{m,\xi}|\widehat\Psi_N(\xi)|\,|G_m(\xi)|^2\le C_\psi D .
\]
Indeed Poisson gives
\(\widehat\Psi_N(\xi)=N^{-1}\sum_{a\in\mathbb Z^2}\widehat\psi(\xi/\sqrt N+\sqrt N a)\),
so the maximum is \(O_\psi(1/N)\), proving the second bound.
Choose \(\chi\ge0\) smooth compactly supported, at least one on
the centered unit square. Dominate
\(|\widehat\psi(y)|\le C_K\sum_{l\in\mathbb Z^2}(1+|l|)^{-K}|\chi(y-l)|^2\).
Let \(\Phi_{l,N}\) be the same periodization as \(\Psi_N\) with window
\(\check\chi(x)e(l\cdot x)\) instead of \(\psi\). Positivity in
the alias sum gives
\[
 |\widehat\Psi_N(\xi)|\le C_K N\sum_l
            (1+|l|)^{-K}|\widehat\Phi_{l,N}(\xi)|^2 .
\]
The inverse window is a Schwartz aperture with arbitrary linear
modulation, already covered by (A4) uniformly in l.
Use the squared-weight estimate term by term and sum with \(K>2\).
This proves the first bound with all Fourier normalization factors.

## A5. Hard apertures and spectral normalization

For a fixed bounded domain \(\mathcal D\) as in A1, mollify its
indicator at a fixed width \(\epsilon>0\) using a smooth compactly
supported probability. The discrepancy is bounded by the indicator
of the \(\epsilon\)-boundary layer. The number of lattice points
in this layer on the scaled grid is at most
\(C(N\epsilon+\sqrt N)\), by covering with disjoint cells of side
\(N^{-1/2}\) and enlarging the boundary width by \(O(N^{-1/2})\).
In the pair matrix for clock m this bounds the row degrees; the
column degrees are at most D times the same number. The absolute
Schur bound and the preceding unweighted square sum for d give
total error \(\le C\sqrt D(\epsilon+N^{-1/2})\) over all m, without
using any estimate of the signed plateau. Send N to infinity first
and then \(\epsilon\) to zero. Alternatively the fixed-support
\(C^4\) bound in (A4) costs \(O(\epsilon^{-4})\), so
\(\epsilon=(\log N)^{-1/10}\) gives \(O(\sqrt D(\log N)^{-1/10})\).

Finally \(z_m=A_m+\overline{z_1}z_{m+1}\), with \(|z_1|=O(N^{-1})\).
By (T8) and the frame, both \(\sum_m |z_m|^2\) and
\(\sum_m |z_{m+1}|^2\) on the band are \(O(N/\log N)\).
Cauchy therefore gives
\(\sum_{m\in I_N}\big||A_m|^2-|z_m|^2\big|=O(1/\log N)\).
It follows that the band assertion of A1, and hence (A2), is an
absolute \(o(1)\) statement, not conditional on a bounded unknown V.
The result does not imply decay of a selected individual clock at
the CUE scale. In particular proving (A1) on polynomially many
overlapping tubes would not control the entire residual.
