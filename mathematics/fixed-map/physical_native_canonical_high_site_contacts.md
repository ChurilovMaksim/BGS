# A signed cutoff for many synchronous site contacts on the original canonical band

**BGS-TRACE-823 (scoped).** Proof at the stated scope, with independent review. Use the fixed unchanged physical unitary \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), zero boundary character, through all sufficiently large odd \(N\). In superoperator space all traces are ordinary (not divided by either \(N\) or \(N^2\)).

For ordered rooted coordinate loops \(x,y\in(\mathbb Z/N)^m\), put
\[
 A(x)=\prod_{j\in\mathbb Z_m}(U_N)_{x_j,x_{j+1}},
 \qquad c(x,y)=\#\{j:x_j=y_j\}.
\]
Let \(T_{m,k}\) denote the signed sum of \(A(x)\overline{A(y)}\) over \(c(x,y)=k\). For \(w(t)=16(1-4|t-3/2|)_+^2\), define
\[
 {\cal T}_{N,>K}=\frac1{N^2}\sum_{m\ge1}w(m/N)\sum_{k>K}T_{m,k}.
\]
Uniformly for integers \(K\ge1\),
\[
 \boxed{\quad |{\cal T}_{N,>K}|\ll\frac{N}{(K+1)\log N}.\quad}                 \tag{1}
\]
In particular \(K=\lceil N/\sqrt{\log N}\rceil\) discards the entire signed sum above \(K\) synchronous contacts with \(o(1)\) error, for either the total or the distinct-from-rotation subtotal. This does not control the sum of absolute path weights, contacts at different times, the lower-contact remainder, or the full canonical form factor. The result is not a finite approximation to the physical map, an averaged phase or dimension law, or a value of the BGS limit.

## 1. Exact signed coefficients

On normalized matrix Hilbert–Schmidt space use \(V=\operatorname{Ad}_{U_N}\), \(P\) the full site-diagonal projection of rank \(N\), \(Q=1-P\), and \(D=QVQ|_{\operatorname{ran}Q}\). On \(\operatorname{ran}P\), define
\[
 \Phi(z)=zPVP+z^2PVQ(I-zD)^{-1}QVP,\qquad H(z)=P(I-zV)^{-1}P.
\]
The resolvent compression is understood as an operator on the range of \(P\), so \(H=(I-\Phi)^{-1}\). For \(x\in\operatorname{ran}P\), set \(y=z(I-zD)^{-1}QVPx\); colligation gives \(zV(x+y)=\Phi(z)x+y\). Hence \(\|\Phi(z)\|\le|z|\) on the open disk. The formal Schur determinant with marker \(u\) is
\[
 \det(I-z(Q+uP)V)=\det_Q(I-zD)\det_P(I-u\Phi(z)).
\]
In the actual site-pair basis the \(m\) factors \(Q+uP\) give one factor \(u\) at every equality of the sites at that date. Taking the formal logarithm yields
\[
 T_{m,0}=\operatorname{Tr}D^m,\qquad
 T_{m,k}=\frac{m}{k}[z^m]\operatorname{Tr}_P\Phi(z)^k\quad(k\ge1).           \tag{2}
\]
The rooted convention is exact even for repeated words. See [TRACE-755, R1–R2](physical_native_pinned_return_channels.md) for the determinant and abstract \(H^2\) visit cutoff, and [TRACE-798, §2](physical_native_rotation_meeting_deficit.md) for the same synchronous site interpretation. Their previous \(H^2\) estimate on this rank and time scale does not give (1).

## 2. Nuclear Abel tail and original projected measure

Fix \(r=\exp(-1/N)\), and set \(G_K(z)=\operatorname{Tr}_P\sum_{k>K}\Phi(z)^k/k\). For a scalar \(|\lambda|<1\) the geometric partial sums from power \(K+1\) have bound \(2|\lambda|^{K+1}/|1-\lambda|\). Summation by parts with the decreasing reciprocal gives
\[
 \left|\sum_{k>K}\lambda^k/k\right|
 \le \frac{2|\lambda|^{K+1}}{(K+1)|1-\lambda|}.
\]
In finite dimension the trace is the algebraic eigenvalue sum even for nonnormal \(\Phi\). The corresponding eigenvalues of \(H\) are \((1-\lambda)^{-1}\), and the absolute sum of eigenvalues is at most the unnormalized nuclear norm (Schur triangularization and diagonal phase duality). Therefore
\[
 |G_K(z)|\le \frac{2}{K+1}\|H(z)\|_1.                                  \tag{3}
\]
Let \(\sigma(I)=N^{-1}\operatorname{Tr}(P E_V(I)P)\), where \(E_V\) is the spectral measure of \(V\) on the angle circle. It has total mass one and its real nonnegative Fourier coefficients are
\[
 \widehat\sigma(j)=\frac1N\sum_x |(U_N^j)_{xx}|^2.
\]
Integration with respect to the positive matrix-valued measure and the nuclear triangle inequality give
\[
 \|H(r e^{i\theta})\|_1
 \le N\int|1-r e^{i(\theta+\phi)}|^{-1}d\sigma(\phi).                    \tag{4}
\]
The [exact plane-comb estimate, statement and §3](fixed_power_plane_comb_flatness.md), used in [TRACE-755, R4](physical_native_pinned_return_channels.md), gives \(\max_{x,y}|(U_N^j)_{xy}|\le200^j/\sqrt N\) with one threshold for all positive \(j\) and large odd \(N\). In particular for \(1\le j<L=\lfloor\log N/(8\log200)\rfloor\), \(|\widehat\sigma(j)|\le N^{-3/4}\). A translated \(L\)-term Fejér peak has expectation \(1+O(LN^{-3/4})\) and is \(\gg L\) on an arc of length \(1/L\) centered at its peak. Thus every such arc has mass \(O(1/L)\). This projected Fejér input also occurs in [TRACE-751](physical_native_dense_position_primitive_complement.md); the Abel use for the high visit tail is distinct.

Use centered circular distance \(d(\alpha)\in[0,\pi]\). The kernel \(|1-r e^{i\alpha}|^{-1}\ll (N^{-1}+d(\alpha))^{-1}\). For a given \(\theta\), bound a central arc \(d(\theta+\phi)\le1/L\) by \(O(N/L)\). The remaining arcs of width \(1/L\) contribute \(O(\log L)\), uniformly in \(\theta\). Consequently (3)–(4) give \(\sup_{|z|=r}|G_K(z)|\ll N^2/((K+1)L)\).

## 3. The canonical signed clock test

Use the finite Fourier polynomial \(F_N(\theta)=\sum_{m\ge1} a_m e^{-im\theta}\), \(a_m=m\,w(m/N)r^{-m}\). By (2) and coefficient testing at radius \(r\),
\[
 {\cal T}_{N,>K}=\frac{1}{N^2}\int G_K(r e^{i\theta}) F_N(\theta)\,\frac{d\theta}{2\pi}.
\]
Write \(a_m=N f(m/N)\), \(f(t)=t w(t)e^t\) (extend by zero). This continuous compact function has a.e. derivative of bounded variation. Second differences are integrals of the derivative measure against the nonnegative unit-height triangular hats on the \(1/N\) mesh; these hats sum to one. Hence \(\sum_m|\Delta^2a_m|\le\operatorname{TV}(f')=O(1)\). Also \(\sum|a_m|=O(N^2)\). Discrete summation by parts twice yields
\[
 |F_N(\theta)|\ll\min(N^2,d(\theta)^{-2})\ll \frac{N^2}{(1+Nd(\theta))^2},
 \qquad \|F_N\|_{L^1(d\theta/2\pi)}\ll N .
\]
Combining with the last bound in §2 proves (1). No radial boundary limit or absolute path estimate is used.

For the rotation-restricted term, use [TRACE-798, (1)](physical_native_rotation_meeting_deficit.md): its entire contact count law differs in coefficient \(\ell^1\) by \(O(1)\) per clock from \(m\) times Poisson of mean \(m/N\). After normalization the error on the canonical band is \(O(1/N)\), and the Poisson high tail is uniformly \(o(1)\) for \(K\to\infty\). Thus the stated discardable growing cutoff is unaffected by taking only nonrotations. This is not a new value or sign for all nonrotation meeting terms. [TRACE-762](physical_native_pinned_killed_cone.md) bounds a rooted cone inside the killed no-meeting operator, not paths with many synchronous meetings.

## 4. Conditional smaller-cut criterion (not verified at the literal map)

A more localized use of the same proof gives
\[
 |{\cal T}_{N,>K}|\ll \frac1{K+1}
             \int\frac{d\sigma(\phi)}{N^{-1}+d(\phi)} .                    \tag{5}
\]
Indeed the convolution of \(|F_N|\) with \((N^{-1}+d)^{-1}\) is bounded at \(\phi\) by \(C N/(N^{-1}+d(\phi))\). To see this, if \(d(\phi)\le4/N\), use the kernel supremum and \(\|F_N\|_1\). Otherwise, on \(d(\theta)\le d(\phi)/2\) and on the region where both distances \(d(\theta),d(\theta+\phi)\) are at least \(d(\phi)/2\), use \(O(d(\phi)^{-1})\) for the resolvent. On the remaining arc around \(-\phi\) use \(|F_N|\ll d(\phi)^{-2}\); the scalar integral there is \(O(\log(1+N d(\phi)))\). Dividing by \(N d(\phi)\) is bounded. Insert into (3)–(4) with the \(N^{-2}\) normalization to obtain (5). Thus a sufficient new physical input for an improved cutoff is \(\sigma([-u,u])\ll u+N^{-\alpha}\) on \(N^{-1}\le u\le1\) for fixed \(0<\alpha\le1\). By layer cake the integral in (5) is then \(O(\log N+N^{1-\alpha})\). This is a position-intensity-weighted measurement of centered adjoint differences, not just an unweighted eigenangle count.

## Appendix. Sharpness of the short-data input, in a different family

This example is **not** the pinned quantized cat map. It shows why the all-power entry envelope alone, even with a true same-\(U\) adjoint and its site projection, cannot force an \(o(1)\) high-visit error for \(K=o(N/\log N)\).

Take increasing primes \(q\equiv1\bmod4\), and \(\ell=(q+1)/2\) odd. Choose a nonsquare \(d\in\mathbb F_q^\times\) and an element \(\eta=a+b\sqrt d\) of order \(\ell\) in the norm-one cyclic subgroup of \(\mathbb F_{q^2}^\times\). Multiplication by \(\eta\) has matrix \(L=\bigl(\begin{smallmatrix}a&db\\b&a\end{smallmatrix}\bigr)\in SL_2(\mathbb F_q)\). For \(\ell\nmid j\), each offdiagonal entry of \(L^j\) is nonzero: if \(\eta^j\in\mathbb F_q\) it has square 1 by the norm, and odd order excludes \(-1\). If \(L^j=\bigl(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\bigr)\) with \(B\ne0\), its unitary Weyl implementer is the chirp matrix \(q^{-1/2}e_q((D x^2-2xy+A y^2)/(2B))\). This follows by substitution into \(W(u,v)f(x)=e_q(v(x-u/2))f(x-u)\); in the intertwining the input \(y\) coefficient becomes \((Au+Bv)/B\) and the output \(x\) coefficient becomes \(-u/B\) by \(AD-BC=1\). Fourier orthogonality proves unitarity, and commuting with shift and modulation forces scalars. Thus powers of the single implementer \(W_q\) for \(L\) are flat of entry modulus \(q^{-1/2}\) for \(\ell\nmid j\), and scalar for \(\ell\mid j\).

Set \(R=\lfloor\ell/\log q\rfloor\), \(N=q^R\) and \(U=W_q^{\otimes R}\) in its tensor site basis. Then \(\log N=\ell+O(\log q)\) and the full entry bound \(200^j/\sqrt N\) holds for every \(j\ge1\): the nonmultiples are exactly flat and the first multiple is already beyond the trivial cap. On the true site-diagonal \(P\) write \(J_N\) for the constant rank-one projection. Exact compression is \(P\operatorname{Ad}_U^jP=J_N+(I-J_N)1_{\ell\mid j}\). Therefore
\[
 H(z)=(1-z)^{-1}J_N+(1-z^\ell)^{-1}(I-J_N),\qquad
 \Phi(z)=zJ_N+z^\ell(I-J_N).
\]
If \(K=o(N/\log N)\), all supported clocks satisfy \(m>K\) and \(m/\ell>K\). By (2) the high subtotal is exactly \(1+(N-1)\ell\,1_{\ell\mid m}\) at each such clock. The normalized canonical sum tends to \(\int w=8/3\) by a Riemann sum of mesh \(\ell/N\). This verifies sharpness only for such proof inputs across unrelated unitaries. Neither the conditional bound (5) nor this comparison is an obstruction to a stronger estimate for the physical map.

[Finite exact marker and rational guard](../../computations/verification/replay_native_canonical_high_site_contacts.py) · [Evidence scope and replay](../../evidence/research/20261217_native_canonical_high_site_contacts/README.md)
