# Coordinate-erasure depth doubling and the native unequal-support defect

**Registered scope (BGS-TRACE-981).** Exact Haar expectation identity,
its fixed-depth comparison profile, and exact finite identities for the
literal deterministic map. The native calculation certifies nonidentity;
it does not give a sign, an order-one lower bound, a limiting profile, or
a proof of the open Heisenberg-band comparison.

## Setup

For an \(N\)-dimensional unitary \(U\), let \(R\) retain each coordinate
independently with probability \(p=e^{-x/N}\), \(x\ge0\), and write
\(a_m(R)=N^{-1}\operatorname{Tr}U_R^m\) for the normalized trace of the
principal compression. Use a bounded nonnegative continuous clock
weight with compact support in \((1,\infty)\), in particular the
canonical squared tent
\(w(t)=16(1-4|t-3/2|)_+^2\). Set
\[
E_N(x)=\sum_{m\ge1}w(m/N)|\mathbb E_R a_m(R)|^2,\qquad
\mathcal E_N(x)=\sum_{m\ge1}w(m/N)\mathbb E_R|a_m(R)|^2,\qquad
D_N(x)=E_N(x)-\mathcal E_N(2x).
\]
Expectations in these definitions are over the coordinate mask for the
given \(U\); Haar expectation, when taken, is separately denoted
\(\mathbb E_{\rm H}\). Both energies at \(x=0\) are the same un-erased
weighted sum.

## Haar comparison

For an erasure set \(A\), let \(P_A\) average the substitution
\(U\mapsto U\operatorname{diag}(e^{i\theta_j})\) over independent uniform
phases on the columns indexed by \(A\), with all other phases equal to
one. In the closed-path expansion of \(\operatorname{Tr}U^m\), this
kills exactly the paths that visit \(A\), and hence \(P_A\) gives the
trace of the complementary principal compression. In Haar \(L^2\)
these operators are self-adjoint orthogonal projections and
\(P_A P_B=P_{A\cup B}\); this is just Haar invariance and Fubini.
Therefore the inner product of the two deleted traces is the squared
norm of the trace with the union deleted. Two independent masks of
retention \(p\) have intersection retention \(p^2\). Consequently,
exactly at finite \(N\),
\[
\mathbb E_{\rm H} E_N(x)=\mathbb E_{\rm H}\mathcal E_N(2x).
\tag{1}
\]

Here is the limiting Haar expectation in the canonical band. For a
fixed integer \(r\ge1\) and dimension \(d=N-r>0\), the eigenvalues of
the Haar \(d\)-dimensional principal truncation have density proportional
to the squared Vandermonde times
\(\prod_{\alpha=1}^d(1-|z_\alpha|^2)^{r-1}\) on the disk
([Życzkowski–Sommers, arXiv v3](https://arxiv.org/abs/chao-dyn/9910032v3),
equations (16)–(17)). With respect to the latter radial weight times
area measure, the squared monomial norms are
\[
h_j=\pi j!(r-1)!/(j+r)!.
\]
The determinantal variance of the linear statistic \(z^m\) is the
difference between the full squared norm of multiplication by \(z^m\)
on the first \(d\) monomials and its squared norm projected back onto
those monomials. Its mean is zero by rotation. Thus
\[
\mathbb E_{\rm H}\big|\operatorname{Tr}U_R^m\big|^2
  =\sum_{j=\max(0,d-m)}^{d-1}\frac{h_{j+m}}{h_j}.
\tag{2}
\]
Indeed multiplication sends the normalized \(j\)th monomial to the
normalized \((j+m)\)th with multiplier \((h_{j+m}/h_j)^{1/2}\);
terms with \(j+m<d\) cancel in the projection formula. For \(r=0\),
the circular Haar projection on the first \(N\) Fourier modes gives
the same argument with multiplier one, yielding \(\min(m,N)\).

On the fixed clock support \(m/N\to t>1\), division of (2) by \(N\)
and a Riemann sum yield \(\int_0^1(y/(y+t))^r\,dy\), including \(r=0\).
For \(r\ge1\) each summand in (2) is at most one, so the normalized
bound is uniform also in \(r,m,N\). The number of deletions at fixed
\(x\) converges from \(\operatorname{Bin}(N,1-e^{-x/N})\) to
\(\operatorname{Pois}(x)\); boundedness controls its tail uniformly.
A second Riemann sum and (1) give
\[
\begin{split}
\Phi_w(x)&=\int w(t)\int_0^1
       \exp\!\left(-x\,\frac{t}{y+t}\right)\,dy\,dt,\\
\mathbb E_{\rm H}\mathcal E_N(x)&\longrightarrow\Phi_w(x),\qquad
\mathbb E_{\rm H} E_N(x)\longrightarrow\Phi_w(2x).
\end{split}
\tag{3}
\]
For \(x>0\) and \(w\not\equiv0\), the difference
\(\Phi_w(x)-\Phi_w(2x)\) is strictly positive. These are ensemble
expectations, not concentration or a deterministic-map comparison.

## The exact fixed-matrix defect

Write \(c_\gamma\) for the product of matrix entries along the closed
path \(\gamma\) and \(S_\gamma\) for its set of visited coordinates.
For any deterministic \(U\), the exact path-pair kernel for \(D_N(x)\)
is
\[
D_N(x)=\frac1{N^2}\sum_m w(m/N)\!
 \sum_{\gamma,\eta}c_\gamma\overline{c_\eta}\,
 p^{|S_\gamma|+|S_\eta|}
 \bigl(1-p^{|S_\gamma\triangle S_\eta|}\bigr).
\tag{4}
\]
Indeed the two energies weight the pair by
\(p^{|S_\gamma|+|S_\eta|}\) and \(p^{2|S_\gamma\cup S_\eta|}\),
respectively. Equal visited supports cancel identically even if
occupation multiplicities differ. No positivity is asserted for the
remaining signed sum. An exact telescoping consequence, with
\(Q_N=\mathcal E_N-E_N\), is
\[
E_N(x)=E_N(2^Jx)+\sum_{j=0}^{J-1}
  \bigl[D_N(2^jx)+Q_N(2^{j+1}x)\bigr].
\tag{5}
\]
The identity does not bound any of these terms on a growing depth
ladder.

## Finite native witnesses

Write \(U(s)=e^{isA_N}M_N\) for the zero-character native map,
\(s=N10^{-80}\). For \(N=41\) let \(a_m\) be the un-erased normalized
trace and \(k_{j,m}\) its single-erasure counterpart. The rate-one
total deletion generator at the empty erasure set gives
\[
D'_N(0)=2\mathop{\rm Re}\frac1N\sum_j\sum_m
 w(m/N)\overline{k_{j,m}}(a_m-k_{j,m}).
\tag{6}
\]
For example, the derivatives of the mean-square and the square of the
mean at zero use the increments
\(|k_{j,m}|^2-|a_m|^2\) and
\(2\operatorname{Re}\overline{a_m}(k_{j,m}-a_m)\);
subtracting twice the first gives (6).

At \(s=0\), in the native symmetric bare convention
\[
 (M_N)_{xy}=\frac{\gamma_N}{\sqrt N}
 e_N\bigl((2xy-3x^2-3y^2)/8\bigr),\qquad
 e_N(u)=e^{2\pi i u/N};
\]
the coefficient \(1/8\) is interpreted modulo \(N\). The common unit
phase \(\gamma_N\) cancels from each pairing in (6). Neighboring
conjugation conventions give the same real calculation. To compute
both traces over the finite specialization, set
\(G_j(z)=((I-zM_N)^{-1})_{jj}\). Jacobi's principal-minor identity
gives
\(\operatorname{Tr}K_j^m=\operatorname{Tr}M_N^m-m[z^m]\log G_j(z)\).
Writing \(u_{j,m}=(M_N^m)_{jj}\), \(u_{j,0}=1\), the recurrence for
\(q_{j,m}=m[z^m]\log G_j(z)\) is
\[
 q_{j,m}=m u_{j,m}-\sum_{\ell=1}^{m-1}q_{j,\ell}u_{j,m-\ell}.
\tag{7}
\]
Reduction modulo \(83\) with \(e_{41}(1)\mapsto3\),
\(\sqrt{41}\mapsto37\), computes both phase embeddings (the conjugate
uses \(3^{-1}\)). This is a legitimate specialization: \(3\) has order
\(41\), \(37^2=41\bmod83\), and all divisions used are units. For
clarity, at \(N=41\) the quadratic pairing in (6) is unchanged if the
sign of \(\sqrt{41}\) is reversed, so no choice of the square-root
embedding can affect this calculation. Equivalently, all products in
(6) have the rational square-root scaling \(41^{-m}\). With both
conjugate terms expanded, the normalization in (6) is \(41^{-3}\):
one port average and two trace normalizations. For the canonical
weight the residue is \(66\). The verifier checks all ports and clocks
\(52,\ldots,71\) and independently compares the Jacobi recurrence with
direct principal-compression powers at selected clocks. Hence the
bare value of (6) is nonzero.

The actual generator \(A_N\) is algebraic Hermitian, so its spectral
values and spectral projections have algebraic entries. For fixed
\(N,m\), all the traces, compressions and conjugate pairings in (6)
are finite exponential polynomials in the real parameter \(s\) with
algebraic frequencies and coefficients. After collecting equal
frequencies, the nonzero bare witness leaves a nonzero coefficient.
Lindemann–Weierstrass (EXT-POPESCU-2023, Theorem 3.2) now proves
\(D'_{41}(0)\ne0\) at the literal nonzero algebraic coupling. The
residue itself is not a real sign or quantitative estimate.

A separate positive-depth nonidentity follows directly from (4). For
canonical \(N=41^n\), \(n\ge2\), the coefficient of \(p^2\) at the bare
map is
\[
\sum_m w(m/N) N^{-m-1}\bigl(\gcd(m,N)-1\bigr)>0.
\tag{8}
\]
Indeed the two \(p^2\) terms come from, respectively, two singleton
compressions and the square of one singleton compression. The bare
diagonal is a unit-phase multiple of \(N^{-1/2}e_N(-j^2/2)\).
For odd \(N\), \(|\sum_j e_N(cj^2)|^2=N\gcd(c,N)\), by the invertible
change of variables \(j-k,j+k\) in its squared modulus. There is a
positive-weight multiple of \(41\) in the band when \(n\ge2\).
After substitution \(p=e^{-x/N}\) with algebraic \(x>0\), the distinct
retention degrees have distinct real parts \(-d x/N\) in the
exponents, while the algebraic kick frequencies contribute only
imaginary parts. A second application of Lindemann–Weierstrass
thus gives \(D_N(x)\ne0\) at every such literal depth. This uses a
bare singleton coefficient, not a microscopic lower bound; the
result neither prevents an asymptotic doubling comparison nor
upgrades BGS-TRACE-005 or BGS-BGS-001.
