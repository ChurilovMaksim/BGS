# A finite-horizon response and transverse spectral tests for paired hard openings

**BGS-TRACE-989.**
This note concerns a fixed positional sensor on the actual four-leg quantum map.
It gives a complex, finite-horizon rank estimate and two sufficient tests for
the transverse part of the signed forward opening. Neither test is verified at
the required long clocks. In particular this is not a bound for the full hard
opening, the unmarked form factor, or its CUE limit.

## 1. Exact finite-horizon response

Let \(U\) be the original fixed-strength zero-character map, and set
\(W_i=U\otimes\bar U\) on pair \(i\), \(W=W_1W_2\). The algebra below holds
unchanged for any finite-dimensional unitary \(W\). Let \(D\) be a fixed
orthogonal projection. It can be the union of the two thin positional masks;
then \(\operatorname{rank}D=2N^2-N\). Put \(Q_j=W^{-j}DW^j\) and
\(P_h=(I-Q_{h-1})\cdots(I-Q_0)\), for a positive integer \(h\).

On \(D\mathcal H\) define
\[
 C(z)=D(I-zW)^{-1}D,\qquad G(z)=C(z)^{-1}=\sum_{n\ge0}G_nz^n .
\]
For \(C_j f=W^{-j}f\), the lower triangular matrix \(B\) with diagonal
identity and strictly lower block \((C_j^*C_k)_{j>k}\) gives
\(I-P_h=\mathcal C B^{-1}\mathcal C^*\), where \(\mathcal C\) is the
row of the \(C_j\)'s. Indeed the removed amplitude at time \(j\) is
\(a_j=C_j^*\psi-\sum_{k<j}C_j^*C_k a_k\); summing \(C_j a_j\) yields
the formula, with no tail estimate. Since \(B_{jk}=DW^{j-k}D\) for
\(j\ge k\), its inverse is lower triangular Toeplitz with blocks \(G_{j-k}\).
For a normalized \(W\)-eigenvector with eigenvalue \(\lambda=e^{2\pi i\theta}\)
and \(f=D\psi\), the full complex diagonal response is therefore exactly
\[
 a_\psi=\langle\psi,(I-P_h)\psi\rangle
 =h\Big\langle f,\sum_{n<h}(1-n/h)G_n\bar\lambda^{\,n} f\Big\rangle .\tag{1}
\]
Any terminal commuting with both pair unitaries and diagonal in their joint
spectral resolution uses these weights without a positivity replacement.
Degeneracies can equivalently be treated by tracing on joint spectral
subspaces.

## 2. Rank saturation for the full complex response

Use circular phase in turns. For every phase arc \(I\) of width at most
\(1/(2h)\), let \(Q_I=D E_W(I)D\). There is an absolute constant such that
\[
 |a_\psi|\le Ch\langle f,(I+hQ_I)^{-1}f\rangle\quad(\theta\in I),\qquad
 \sum_{\theta_\psi\in I}|a_\psi|\le C\,\operatorname{rank}D . \tag{2}
\]
To see this, for \(h\ge2\) take \(r=1-1/h\).
The analytic Fejer kernel
\(1+2\sum_{n=1}^{h-1}(1-n/h)e^{in\phi}\) differs from
\((1+re^{i\phi})/(1-re^{i\phi})\) by at most \(C\mathrm{Pois}_r(\phi)\)
**in modulus**. Within distance \(1/h\) both kernels are \(O(h)\).
Outside, subtract the common boundary kernel \((1+z)/(1-z)\),
\(z=e^{i\phi}\); the finite kernel differs from it by
\(-2z(1-z^h)/(h(1-z)^2)\), and the radial kernel differs by
\(O(1/(h|1-z|^2))\). Both bounds are the required Poisson scale.

For \(|z|<1\), \(\Re C(z)\succeq I/2\), so
\(g(z)=\langle f,G(z)f\rangle\) has nonnegative real part. Its positive
Herglotz measure and the kernel comparison show that the full complex Fejer
mean differs from \(g(r\bar\lambda)\) by at most \(C\Re g(r\bar\lambda)\).
The imaginary constant in the Herglotz representation cancels on subtraction.
With \(A=\Re C(r\bar\lambda)\), the inverse of
\(A^{-1/2}C(r\bar\lambda)A^{-1/2}\) has norm at most one, so
\(|g(r\bar\lambda)|\le \langle f,A^{-1}f\rangle\).
The Poisson lower bound on \(I\) gives \(A\succeq c(I+hQ_I)\).
This proves the first inequality; the second is the trace of
\(hQ_I(I+hQ_I)^{-1}\). For \(h=1\) use \(I-P_1=D\) directly.
The same per-bin rank cap holds for nearby sensor weights
\(h\langle f,(I+hQ_I)^{-1}f\rangle\), including uniform offsets of a
deterministic partition: the estimates below hold for each offset before
averaging. No statement about changing \(D\) between clocks
is needed.

## 3. Short clock-band energy criterion

From here on assume \(\operatorname{rank}D=O(N^2)\), as for the full
thin positional union or a subprojection, and \(h\asymp N\), \(L=N/R\ge1\),
\(R\ge1\). On a joint eigenmode write
\((\alpha,\beta)\) for the two pair gaps, \(\theta=\alpha+\beta\) in
\(\mathbb T\). Write \(e(x)=e^{2\pi i x}\), \(d(x)=\operatorname{dist}(x,\mathbb Z)\).
Use the no-contrast forward factors \(F_0,F'_0\) with
\[
  |F_0(x)|+|F'_0(x)|\le CL(1+Ld(x))^{-3}. \tag{3}
\]
For instance, if \(\Psi\) is the Fourier transform of a smooth odd
profile \(b\) that has cubic decay and integrable derivatives, these
bounds follow for \(F_0(x)=\sum_{m\in\mathbb Z}\Psi((m-b_0)/L)e(mx)\)
by Poisson summation, uniformly in the integer anchor \(b_0\).
The principal summand is \(L e(b_0 x)b(\pm L\tilde x)\) up to the
Fourier sign convention, and the aliases are \(O(L^{-2})\); since
\(d(x)\le1/2\) this gives (3). The proof below applies to all factors
satisfying (3), independently of the sign choice.
Put \(Y_\psi=F_0(\alpha_\psi)F'_0(\beta_\psi)\). Define the complex measure
\(\nu=\sum_\psi a_\psi Y_\psi(\delta_{\alpha_\psi}+\delta_{\beta_\psi})\)
and \(T(j)=\int e(jx)d\nu(x)\). The transverse piece of
\((1-W_1^q)(1-W_2^q)\) is \(-T(q)\) at \(q=(N+1)/2\); the diagonal pieces
\(1+W^q\) are not estimated here. Either response from (2) is admissible.

Since at least one pair gap has distance at least \(d(\theta)/2\),
(3) and (2) imply
\[
 \|\nu\|_{\rm TV}\le C N^2L^2R,\qquad
 \int d(x)\,d|\nu|(x)\le C N^2LR .\tag{4}
\]
For the second inequality use
\((x+y)/(1+x)^3(1+y)^3\le C(1+\max(x,y))^{-2}\) for nonnegative
\(x,y\), then sum the integrable envelope over total-phase bins.
Set \(S=N^2L^2\), \(J=\lfloor L/R\rfloor\) and suppose \(J\to\infty\).
By (4), \(|T(j+t)-T(j)|\le C(S/J)|t|\).
Consequently a peak \(|T(q)|\ge\delta S\) persists at size at least
\(\delta S/2\) for \(|t|\le c\min(1,\delta)J\). In particular
\[
 {1\over J}\sum_{|t|<J}(1-|t|/J)|T(q+t)|^2=o(S^2)
 \quad\Longrightarrow\quad T(q)=o(S). \tag{5}
\]
The left side is exactly
\[
 \iint e(q(x-y))
 \left({\sin(\pi J(x-y))\over J\sin(\pi(x-y))}\right)^2
 \,d\nu(x)\,d\bar\nu(y).
\]
Use continuous diagonal value one. This identity is just the finite
triangular Fourier identity and preserves the actual complex weights.
It does not replace them by total variation. The short band here is
of order \(N/R^2\). A longer band \(B\ge J\) suffices with the stronger
right-hand bound \(o(S^2J/B)\).

## 4. Alternative band-stop criterion

Suppose also that \(|F_0(x)|+|F'_0(x)|\le C L^{-2}\) on \(d(x)\le 1/(4L)\),
as for the Poisson profile above if \(b\) vanishes on \([-1/4,1/4]\).
Fix a nonzero real \(g\in C_c^\infty((-1/8,1/8))\) independently of
\(N\) and dilate it on
the circle to \(\sqrt L\,g(Lx)\), and write \(p_L(s)\) for its squared
Fourier coefficients divided by \(\|g\|_2^2\).
They form an even probability with
\(\sum_s s^2p_L(s)=L^2\|g'\|_2^2/(4\pi^2\|g\|_2^2)\).
The characteristic function \(B_L\) is its normalized circular
autocorrelation, supported on \(d(x)\le1/(4L)\) with \(|B_L|\le1\).
Thus the exact identity
\[
 T(q)=\tfrac12\sum_s p_L(s)\bigl(2T(q)-T(q+s)-T(q-s)\bigr)+E,\qquad
 E=\int e(qx)B_L(x)\,d\nu(x)
\]
has error \(|E|\le C N^2 R/L\). On the support of \(B_L\) one no-contrast
factor is \(O(L^{-2})\); the other is bounded by
\(CL(1+Ld(\theta))^{-3}\) up to a constant by distance to zero.
Now apply (2) and sum over bins. With \(D_2(j)=2T(j)-T(j+1)-T(j-1)\),
a telescoping identity gives
\[
 T(q)=\frac{\|g'\|_2^2}{8\pi^2\|g\|_2^2}\, L^2
       \sum_j\gamma_L(j)D_2(q+j)+O(N^2R/L),\qquad
 \gamma_L(j)=\frac{\sum_s p_L(s)(|s|-|j|)_+}{\sum_s s^2p_L(s)} .
\]
Here \(\gamma_L\) is a nonnegative probability concentrated at clock scale
\(L\), with rapid tails. The multiplier underlying \(D_2\) is the
genuine unitary curvature \(W_i^j(I-W_i)^*(I-W_i)\) on arm \(i\),
paired with the signed response. The averaged signed estimate
\(\sum_j\gamma_L(j)D_2(q+j)=o(N^2)\) would therefore suffice for
\(T(q)=o(N^2L^2)\) if \(R/L^3=o(1)\). No such native averaged
curvature estimate, and no smallness of the full signed trace, is
asserted.
