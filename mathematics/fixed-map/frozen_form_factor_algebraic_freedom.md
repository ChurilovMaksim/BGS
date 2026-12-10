# The exact algebraic relations among literal eigenvalues and arbitrary trace/form-factor samples

Claim: **BGS-TRACE-382**.

**Scope.** In each of the 43 [certified odd \(N\le101,\ 7\nmid N\)](frozen_projective_kronecker.md),
and at every nonzero real algebraic \(t\), the actual eigenvalues of
\(U_N(t)=e^{itA_N}M_N\) are a generic point *in the algebraic sense*
of their determinant torus. This includes \(t=10^{-80}N\). The statement
is about vanishing of individual polynomials with algebraic coefficients,
not the size of their values, statistical independence, CUE, Gaussian
fluctuations or an asymptotic sequence of dimensions.

Put \(k=\overline{\mathbb Q}\); \(\lambda=(\lambda_1,\ldots,\lambda_N)\)
is *any* ordering of the Floquet eigenvalues. The full relation ideal is
\[
 \{P\in k[X_1,\ldots,X_N]:P(\lambda)=0\}=
 \begin{cases}
 (0),&N=3,\\
 (X_1\cdots X_N-\xi_N),&N\ge5,\quad \xi_N=i^{N(N-1)/2}.
 \end{cases}                                                     \tag{1}
\]
In particular any \(N-1\) individual eigenvalues are algebraically
independent, as are all three eigenvalues at \(N=3\).

More directly observable consequences are uniform in the chosen times.

* For any \(r\le N-1\) distinct nonzero **integer** times \(m_1,\ldots,m_r\),
  the complex traces \(\operatorname{Tr}U_N^{m_j}\) are algebraically
  independent over \(k\). At \(N=3\) the assertion holds up to \(r=3\).
  These cutoffs are sharp by (1).
* For any \(r\le N-1\) distinct **positive** integer times \(m_1,\ldots,m_r\),
  the real form factors \(|\operatorname{Tr}U_N^{m_j}|^2\) are
  algebraically independent over \(k\); any \(N\) form factors are
  algebraically dependent. This also applies at \(N=3\).
  Dividing by \(N\) or another nonzero algebraic normalization changes
  nothing. The \(m_j\) may all be selected from a prescribed
  Heisenberg-time band; this gives no estimate of trace cancellation
  in that band.

## 1. Why there is no hidden polynomial relation

The [Galois certificate and its affine-independence lemma](frozen_projective_kronecker.md)
show that the rational relation space of the distinct real generator
eigenvalues \(a_i\) is precisely \(\mathbb Q\mathbf1\) when the trace
vanishes; at \(N=3\) it is zero. Indeed every relation has constant
coefficients by subtracting its conjugate under any transposition, and
\(\sum a_i=0\) for the certified \(N\ge5\), unlike \(N=3\).
The full symmetric group is one sufficient route to this step.

At imaginary time \(t=-is\), the eigenvalues have branches
\(\Lambda_j(s)=c_j e^{s a_j}(1+o(1))\), \(c_j\ne0\), by the nonzero
leading principal minors in [FM-008](frozen_algebraic_spectral_simplicity.md).
For trace-zero \(A_N\), \(\prod_j\Lambda_j(s)=\xi_N\) at all \(s\).
Write any monomial \(X^\nu\) as
\[
 X^\nu\equiv \xi_N^{\min\nu_i}
     X^{\,\nu-(\min_i\nu_i)\mathbf1}
     \pmod{X_1\cdots X_N-\xi_N}.
\]
After collecting, the normal form has a unique representative with a
zero coordinate in each remaining exponent class modulo
\(\mathbb Z\mathbf1\). These monomials are linearly independent on the
determinant fiber: substitution
\(X_N=\xi_N/(X_1\cdots X_{N-1})\) gives distinct Laurent exponents in
the first \(N-1\) variables. Thus the normal form of a polynomial
outside the indicated ideal is nonempty.

Its nonzero terms have pairwise distinct real slopes
\(a\cdot\nu\). In fact equality of two slopes would make their difference
a constant rational vector, necessarily integral since the exponents
are integral, and their zero-coordinate normalization forces equality.
A single leading exponential survives as \(s\to+\infty\), after any
permutation of the \(\Lambda_j\). For \(N=3\) this same argument needs
no quotient: all distinct monomials have distinct slopes.

For the specified nonzero class \(P\), form the symmetric polynomial
\(Q(X)=\prod_{\pi\in S_N}P(X_{\pi(1)},\ldots,X_{\pi(N)})\).
Each factor is nonzero for all sufficiently large \(s\). By the
fundamental theorem on symmetric polynomials,
\(Q(\lambda(U_N(t)))\) is a polynomial in the characteristic coefficients
of \(U_N(t)\); it is therefore a finite exponential polynomial with
algebraic coefficients and algebraic frequencies, not identically zero
by the preceding witness. [Lindemann–Weierstrass, in the form of the
FM-008 transfer](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences)
makes it nonzero at every nonzero algebraic real \(t\). Hence its factor
\(P(\lambda)\) is nonzero there. Conversely the determinant relation is
exact. This proves (1); Laurent polynomials have the same vanishing
criterion because the coordinates never vanish.

## 2. Arbitrary integer-time traces

On the exact algebraic torus write \(p_m(z)=\sum_i z_i^m\) for \(m\ne0\).
On the determinant fiber choose \(N\) points \(z_i=c s^i\), \(1\le i\le N\),
where \(s>1\) and \(c\ne0\) is chosen to give \(\prod z_i=\xi_N\).
Use the \(r\) independent logarithmic tangent directions
\(e_i-e_N\) for the \(r\) consecutive indices immediately before \(N\).
The resulting \(r\)-by-\(r\) Jacobian has entries
\(m_j(z_i^{m_j}-z_N^{m_j})\).
Adjoin the constant exponent \(m_0=0\). The matrix of evaluations
\(z_i^{m_j}\) on the \(r+1\) consecutive geometric nodes is a Vandermonde
in the distinct numbers \(s^{m_0},\ldots,s^{m_r}\), up to nonzero
row factors. Subtract the last node's column and expand in the constant
row: the Jacobian determinant is nonzero. On the full \(N=3\) torus
one can vary \(r\le3\) coordinates independently. The unaugmented
Vandermonde with entries \(m_j z_i^{m_j}\) is nonzero.

Thus the map of complex traces has full differential rank at one point.
Its image contains a complex open set (inverse function theorem after
restricting to these \(r\) directions), so its coordinate functions are
algebraically independent. By (1) their actual evaluations are likewise
independent. The number of independent trace coordinates cannot exceed
the transcendence degree in (1).

## 3. Sharp independence threshold for positive-time form factors

On unitary eigenvalues complex conjugation is inversion. Hence the
relevant Laurent function is
\[
 F_m(z)=p_m(z)p_{-m}(z).
\]
It is invariant under common scaling, so it suffices to find a
full-rank Jacobian on the projective torus, irrespective of the determinant
fiber (each configuration can be rescaled to any specified nonzero
determinant; this does not change any \(F_m\)).
Fix \(y_i=s^i\), \(1\le i<N\), and set \(z_N=R\to+\infty\).
Vary \(y_1,\ldots,y_r\) in logarithmic coordinates. For each positive
\(m\),
\[
 \partial_{\log y_i}F_m=m(y_i^m p_{-m}-y_i^{-m}p_m),
 \qquad
 R^{-m}\partial_{\log y_i}F_m\ \longrightarrow\ -m\,y_i^{-m}.
\]
At our chosen times the limiting \(r\)-by-\(r\) determinant is a
Vandermonde in the distinct \(s^{-m_j}\), times nonzero factors.
Thus the actual differential has rank \(r\) for a sufficiently large
finite \(R\). The same open-image and transfer argument proves the
claimed algebraic independence. Conversely, all \(F_m\) lie in the
rational function field in the \(N-1\) projective coordinates
\(z_1/z_N,\ldots,z_{N-1}/z_N\). Any \(N\) are dependent. This sharp
cutoff is algebraic; it gives no finite-time probability distribution.
