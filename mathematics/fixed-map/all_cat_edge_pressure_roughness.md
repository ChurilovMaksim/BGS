# A basis-independent pressure–regularity identity for every hyperbolic toral automorphism in SL₂

**Claim ID:** `BGS-TRACE-370`

**10 December 2026.** This is a classical theorem, not a transfer of the kicked cat's quantum spectrum to other maps. The connection to an actual quantum primitive-edge symbol is established only for the specified model. All Sobolev frequency weights below are Euclidean \(|p|^2\), without a factor \((2\pi)^2\).

Let \(A\in\mathrm{SL}_2(\mathbb Z)\) be hyperbolic with expanding signed eigenvalue \(a\) (possibly negative), \(\lambda=|a|>1\), contracting eigenvalue \(a^{-1}\), and real spectral projections \(P_u,P_s\). Fix any nonzero \(w\in\mathbb R^2\) and smooth real periodic kick \(g\). For \(T=A^{\mathsf T}\), define
\[
 B_w(x)=\sum_{h\ge0}a^{-h}\left[
 (P_sw)\cdot\nabla g(A^h x)-a^{-1}(P_uw)\cdot\nabla g(A^{-h-1}x)\right].       \tag{1}
\]
Let \(b_g\) be the infinitesimal unstable log multiplier for \(A\circ\Phi_g^{\tau/(2\pi)}\), in the dual-eigenvector gauge below, and set \(P_g=\sum_{j\in\mathbb Z}\int b_g(x)b_g(A^jx)\,dx\). This is the ordinary Haar Green–Kubo variance. Then
\[
 \boxed{\displaystyle
 \sum_{0<|p|\le K}|p|^2|\widehat B_w(p)|^2
  =\frac{\|P_s w\|^2+\|P_u w\|^2}{\log\lambda}\,P_g\,\log K+O_{A,g,w}(1).}    \tag{2}
\]
Positive and negative orbit-time tails contribute respectively \(\|P_s w\|^2\) and \(\|P_u w\|^2\) in the numerator. For two displacements the associated real cross-energy follows by polarization: replace squared norms by \(\langle P_s w,P_s w'\rangle+\langle P_u w,P_u w'\rangle\).

For every \(s<1\), \(B_w\in H^s\). The following are equivalent: \(P_g=0\); \(g-\int g=h-h\circ A\) for a smooth \(h\); \(B_w\in C^\infty\); \(B_w\in H^1\); \(B_w\in W^{1,1}\). In the smooth branch \(B_w=w\cdot\nabla h\). This holds for displacements parallel to an eigendirection as well: in that case one of the two divergent tails may vanish, but not both unless \(P_g=0\).

**Prior work.** The dual-orbit Fourier-sum obstruction to a smooth toral coboundary is classical; see [Damjanović and Katok, *Annals of Mathematics* 172 (2010), §4.2, Lemma 4.2](https://annals.math.princeton.edu/2010/172-3/p08), including their account of the untwisted Livšic case. We do not claim priority for this obstruction. The statement under study here is the precise critical Sobolev coefficient for the specified edge observable, expressed in terms of its geometric Green–Kubo variance.

## Derivation

Choose any nonzero eigenvectors \(e_u,e_s\) and dual linear forms \(\ell_u,\ell_s\). For \(J(p,q)=(q,-p)\) and \(\omega(u,v)=\det(u,v)\), \(\omega(Jz,v)=z\cdot v\). Consequently
\[
 b_g(x)=\frac1{2\pi}\ell_u(D(J\nabla g)(x)e_u)
       =\frac{ D^2 g(x)[e_u,e_s]}{2\pi\,\omega(e_u,e_s)},\qquad
 \widehat b_g(n)=\frac{-2\pi}{\omega(e_u,e_s)}\,(n\cdot e_u)(n\cdot e_s)c_n.   \tag{3}
\]
For the first equality normalize the perturbed unstable section \(v_\tau(x)\) by \(\ell_u(v_\tau)=1\). Hyperbolic stability gives \(v_\tau\to e_u\) uniformly; this also follows from the invariant-cone graph transform. Since \(D(A\circ\Phi_g^\kappa)= A(I+\kappa D(J\nabla g)+O(\kappa^2))\) and \(\ell_u A=a\ell_u\), taking \(\log|\ell_u D(A\circ\Phi_g^\kappa)v_\tau|\) gives \(\log|a|+\tau b_g+o(\tau)\) uniformly. No derivative of the invariant section is needed. Pullback by a structural conjugacy uniformly tending to the identity gives the same first derivative since the zero-order term is constant. Formula (3), independently of any dynamical interpretation, suffices to define \(b_g\) for (2).

The product \(J_n=(n\cdot e_u)(n\cdot e_s)\) is \(T\)-invariant and nonzero on nonzero integer vectors: the two eigenlines have irrational slopes (the distinct real roots of the unimodular integer characteristic polynomial with \(|\operatorname{tr}A|>2\) are irrational). For each oriented orbit \(O\) set \(q_O=\sum_{n\in O}c_n\). Then
\[
 P_g=\frac{(2\pi)^2}{\omega(e_u,e_s)^2}
       \sum_O |q_O|^2 J_n^2 .                                       \tag{4}
\]
Indeed Fourier orthogonality turns the time summation into the sum over all ordered pairs within an orbit. Absolute convergence and the boundary estimates below follow by choosing one representative \(n_0\) with \(1\le |(n_0\cdot e_u)/(n_0\cdot e_s)|<\lambda^2\). The dual-coordinate decomposition gives
\[
 n_r=T^r n_0=a^r(n_0\cdot e_u)\ell_u^\sharp+a^{-r}(n_0\cdot e_s)\ell_s^\sharp ,
 \qquad |n_r|\asymp_A |n_0|\lambda^{|r|},
\]
with constants allowed to depend on the fixed eigenbasis. The sharp denotes the Euclidean vector representing a covector.

By termwise Fourier expansion,
\[
 \widehat B_w(n_r)/(2\pi i)
   =(n_r\cdot P_s w)\sum_{h\le r} c_{n_h}
       -(n_r\cdot P_u w)\sum_{h>r} c_{n_h}.
\]
Subtract the model \((n_r\cdot P_s w)q_O\) for \(r\ge0\), and the model \(-(n_r\cdot P_u w)q_O\) for \(r<0\). The errors are respectively \(-(n_r\cdot w)\sum_{h>r}c_{n_h}\) and \((n_r\cdot w)\sum_{h\le r}c_{n_h}\), rapidly decreasing in \(|n_r|\), uniformly for all orbits. This follows for every \(M\) from \(|c_{n_h}|\le C_M|n_0|^{-M}\lambda^{-M|h|}\). The same inequality gives rapid decay of the orbit sums in \(|n_0|\).

The squared norm of the positive tail times \(|n_r|^2\) tends to
\[
 (2\pi)^2|q_O|^2 J_{n_0}^2 |\ell_s(w)|^2\|\ell_u\|^2.
\]
After removing the common factor \((2\pi)^2 |q_O|^2\), the error is bounded by \(C_{A,w}|n_0|^4\lambda^{-2r}\) for \(r\ge0\) by expanding the two squares of the dual-coordinate expression. The negative tail interchanges \(u,s\). The number of elements on each end up to radius \(K\) differs from \(\log K/\log\lambda\) by at most \(C_A(1+\log(2+|n_0|))\), uniformly for \(K\ge1\). The counting errors, model expansion errors, and rapidly decreasing Fourier errors together contribute \(O_{A,w,g}(1)\), because there are at most \(O(R^2)\) representatives in radius \(R\). In two real dimensions
\[
 \omega(e_u,e_s)^2\|\ell_u\|^2=\|e_s\|^2,\qquad
 \omega(e_u,e_s)^2\|\ell_s\|^2=\|e_u\|^2.
\]
Combined with (4), these identities give (2).

The smooth-coboundary equivalence is the explicit Fourier construction: when all \(q_O=0\), set \(\widehat h(n_r)=\sum_{j\le r} c_{n_j}\), \(\widehat h(0)=0\). Both tails are rapidly decreasing, and the difference equation and the displayed \(B_w\) coefficients give \(g-\int g=h-h\circ A\) and \(B_w=w\cdot\nabla h\). The converse telescopes on each orbit. If \(q_O\ne0\) and \(P_s w\ne0\), along the positive tail \(n_r\widehat B_w(n_r)\) tends to a nonzero complex vector (a multiple of \(\ell_u^\sharp\)); when \(P_s w=0\), use the negative tail and \(P_u w\ne0\). The Riemann–Lebesgue lemma rules out an integrable gradient. Equation (2) gives the \(H^1\) threshold and dyadic summation gives all subcritical exponents.

For the specified map and \(w=(1,0)\) the two squared norms are both \(3/8\). See [the concrete specialization and actual fixed-coupling consequences](primitive_edge_pressure_roughness.md), for which the already published kick and phase conventions are essential. No global priority is asserted for the coboundary criterion or for the relationship to geometric variance.
