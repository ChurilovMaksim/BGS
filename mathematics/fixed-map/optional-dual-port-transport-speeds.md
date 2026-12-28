# Two consequences: exact local transport cost and a pinned inverse-speed sum rule

**Registry:** BGS-TRACE-1828. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

This accompanies the dual-port hard-count identity. It does not change the pinned BGS status. Here \(P\) has rank \(d\), \(R_c\) is the complementary port with its dark unitary summand removed, and the notation \(A,B_c,C_c,D_c,V(z),W(z),Y(z),\Delta_\pm\) is that of the main proof.

### A tent simultaneously attains the whole local Lipschitz supremum

For the unnormalized point measures \(\xi,\zeta\) of \(M\arg V(z),M\arg W(z)\), define \(\mathcal D_R=\sup_f|\xi(f)-\zeta(f)|\), over all real 1-Lipschitz functions supported in \([-R,R]\), where \(0<R<\pi M\). This allows tests to depend on the carrier. For each carrier individually,
\[
 \mathcal D_R=\xi(\Lambda_R)-\zeta(\Lambda_R)
    =\int_0^R \big[\Delta_+(\alpha,u/M)+\Delta_-(\alpha,u/M)\big]\,du,
 \qquad \Lambda_R(u)=(R-|u|)_+.
\]
Indeed central atoms cancel. On each half-axis write \(f(\pm s)=-\int_s^R (d/du)f(\pm u)\,du\) and interchange the finite sum and integral. Both counting-function differences are nonnegative and both derivative factors are bounded by one; the single real tent makes both inequalities equalities, simultaneously and with the same sign. The average is therefore **exactly**
\[
 \mathbb E_\alpha\mathcal D_R={d R^2\over 2\pi M}.
\]
Pathwise the same tent cost equals the unnormalized sum of the one-dimensional transport costs after balancing the exterior count separately on each half-interval by its missing points at the corresponding cutoff boundary: cumulative differences are nonnegative in the interior, and the padding balances the masses. Its expectation is the displayed average. The test-supremum proof does not require this interpretation.

For \(N=41^j\), \(M\asymp N^2-1\) and a single common uniform carrier, Tonelli gives \(\sum_j\mathcal D_R<\infty\) almost surely for each fixed \(R\) (omit finitely many levels for which \(R\ge\pi M\)). Intersect over integer \(R\). On that full-measure set the two sequences have the same limits along **each** vaguely converging subsequence of either one. Indeed that sequence is bounded on every compact; the tent on a larger compact then bounds the mass of the other sequence there, and continuous compact tests can be uniformly approximated by compact Lipschitz tests. This is stronger than an estimate for a single chosen smooth test, but still does not select a limiting law or replace the random carrier by 1.

### The pin detects the overlap matrix through reciprocal phase velocities

Let \(\eta\) be any unit-circle eigenvalue of the closed matrix \(Q\), \(z=\bar\eta\), \(S=\ker(I-Y(z))\) and \(X(v)=v(I-vD_c)^{-1}C_c\). Define \(G=I+X(z)^*X(z)\), \(G_S=\Pi_S G|_S\), and write \(\iota_S:S\hookrightarrow P\). With \(E_\eta\) the orthogonal spectral projection of the *full* matrix \(Q\), including all dark modes,
\[
 P E_\eta P=\iota_S G_S^{-1}\iota_S^* .                    \tag{a}
\]
To see this, set \(L(v)p=(p,X(v)p)\). Then \(vQ L(v)p=(Y(v)p,X(v)p)\) in the reduced space. The stationary eigenspace of \(zQ\) there is exactly \(L(z)S\) by Schur elimination, and the rest of the full stationary eigenspace lies in the removed complementary dark space with zero \(P\)-projection. The projection onto \(L(z)S\) is \(L(z)\iota_S G_S^{-1}\iota_S^*L(z)^*\), by the graph Gram identity; compressing to \(P\) gives (a). The formula includes \(S=0\) with zero right side. Also
\[
  I-Y(v)^*Y(w)=(1-\bar v w)\big[I+X(v)^*X(w)\big]
\]
by taking inner products of the two graph identities and using unitarity. At \(|z|=1\), differentiate in \(w=ze^{ih}\): \(-iY(z)^*\partial_h Y(ze^{ih})|_{h=0}=G\). First-order compression on the eigenspace \(S\) (or the same near-eigenvalue Schur calculation as in the main proof) shows that the anticlockwise angular speeds \(v_\ell\) of all visible eigenvalues crossing 1 are the positive eigenvalues of \(G_S\). Thus (a) identifies their reciprocals, with multiplicity, with the **positive** eigenvalues of \(P E_\eta P\); dark stationary directions are not counted. This is the finite first-return/Clark atom relation, not a novelty claim about general operator-valued Schur theory.

In the actual kick-diagonal model, \(\operatorname{Tr}(P E_\eta P)\le C N/\log N\) uniformly in \(\eta\) by the projected arc estimate of TRACE-1548 (shrink the arc to the atom). The native quantum centered compression satisfies \(\|A\|\le\rho<1\) by TRACE-1363, as used in TRACE-1548. Further \(2P E_\eta P\le I+\operatorname{Re}(zA)\le(1+\rho)I\), since \(\operatorname{Re}(zQ)\ge2E_\eta-I\). Consequently
\[
 \sum_\ell v_\ell^{-1}\le C N/\log N,\quad
 \#\{\ell:v_\ell\le s\}\le C sN/\log N,\quad
 v_\ell\ge {2\over1+\rho}.
\]
In particular only \(o(N)\) visible branches may be as slow as \(s_N=o(\log N)\). No lower bound on the number of visible branches or tracking interval away from the pin is inferred. At \(\eta=1\), in the native simple Floquet spectrum, TRACE-1548 identifies \(P E_1P=H_c H_c^*\), with \(H_{ia}=|\langle\psi_i,\varphi_a\rangle|^2\) the kick/Floquet eigenbasis overlap. The reciprocal visible speeds are therefore *exactly* the nonzero squared singular values of this literal overlap. In the example of the main proof, each touched pair gives \(Y(w)=w^{(q+1)/2}\) times the two-point exchange, hence one visible stationary branch of speed \((q+1)/2\) and one corresponding overlap eigenvalue \(2/(q+1)\); the other stationary directions in the full matrix are dark. This identity does not determine the global winding or the canonical signed band.

Historical context for the finite-field unitary used in the main paper: the underlying nonsplit-torus Weil representation and its character multiplicities are classical; see S. Gurevich and R. Hadani, [primary paper, Proposition 1.3](https://web.ma.utexas.edu/users/hadani/selfReducibility.pdf#page=10). The sharp deficit distribution for the two complementary ports, rather than a new representation-theoretic construction, is what the example supplies.
