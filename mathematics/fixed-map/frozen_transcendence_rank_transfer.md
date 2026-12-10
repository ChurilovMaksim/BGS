# Exact arithmetic rank transfer and its growth in every coprime odd dimension

Claim: **BGS-TRACE-382**.

Let \(k=\overline{\mathbb Q}\). For every odd \(7\nmid N\) in the literal
model, let \(a_i\) be the algebraic kick eigenvalues, \(\lambda_i\) the
Floquet eigenvalues at any fixed real algebraic nonzero time
(in particular \(t=10^{-80}N\)), and put
\[
 r=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{a_i\},
 \qquad d=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{a_i-a_j\}.
\]
Then the eigenvalue field \(k(\lambda_i)\) has transcendence degree
**exactly** \(r\); the projective ratio field \(k(\lambda_i/\lambda_j)\)
has transcendence degree **exactly** \(d\). In particular finite computation
is not needed for this identity in arbitrarily large physical dimensions.

For odd \(N\ge5,\ 7\nmid N\), the trace of the generator is zero, so
\(r=d\); the determinant of \(U_N\) is algebraic. In **every** block
of \(N-1\) consecutive positive complex traces, and in **every** block
of \(\lfloor N^2/4\rfloor\) consecutive positive form factors, the
generated field therefore has exactly this same transcendence degree.
It is at least
\[
                  d\ \ge\ \max\!\left\{2,{\log N\over\log2529}\right\}.                        \tag{1}
\]
Thus the number of algebraically independent *actual* measurements
in these windows tends to infinity over **all** odd dimensions away
from seven. This statement gives neither their magnitudes nor a weak
limit. It does not imply statistical independence or BGS universality.

## 1. A general theorem on algebraic kicks

Let \(A\) be any algebraic Hermitian matrix with distinct levels
\(u_1>\cdots>u_s\) and positive integral multiplicities \(m_j\); let
\(M\) be an invertible algebraic matrix. Assume the compression of \(M\)
to the full sum of the first \(j\) eigenspaces has a nonzero determinant
\(b_j\), for each \(j\). This only tests the *ends* of complete equal-level
blocks, not all minors. With \(l_j=\sum_{i\le j}m_i\),
\(s_j=\sum_{i\le j}m_i u_i\), the characteristic coefficient
\(e_{l_j}\) of \(e^{vA}M\) (the elementary symmetric function)
is asymptotic to \(b_j e^{v s_j}(1+o(1))\) as \(v\to+\infty\):
the maximal weighted subset is exactly the full prefix. The \(s_j\)
span the same rational space as the \(u_j\). Choose \(r\) independent
\(s_j\)'s. Every nonzero polynomial in the selected \(e_{l_j}\)'s has
a unique largest monomial slope along this deformation. Its value
cannot vanish identically. Its evaluation as a function of actual time
is a finite exponential polynomial with algebraic frequencies and
coefficients. The [Lindemann–Weierstrass transfer in FM-008](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences)
therefore preserves nonvanishing at every nonzero algebraic real time.

For the projective field instead choose the degree-zero invariants
\(e_{l_j}^N/e_N^{l_j}\). Their slopes are
\(N s_j-l_js_s\). Taking consecutive differences shows that they
span precisely the rational span of \(u_j-\bar u\), where
\(\bar u=s_s/N\), equivalently that of all pair differences. Choose
\(d\) independent slopes as before. Clear the nonzero determinant
denominators to apply the exponential-polynomial argument (or use
that the determinant is a nonzero algebraic constant times a single
exponential).

For the matching upper bounds choose a rational basis of the levels
and clear their finitely many denominators. The entries of \(e^{itA}M\)
are in the field generated over \(k\) by the \(r\) exponentials of
the basis elements divided by that denominator, times \(it\); its
eigenvalues are algebraic over this field. Replacing \(A\) by
\(A-u_s I\) proves the analogous upper bound \(d\) on projective ratios.
This proves the two exact rank identities without a genericity assumption
on the phase point. Without the prefix-minor assumption rank can genuinely
be lost: a full cyclic permutation as middle matrix only retains the
sum of the kick levels in the characteristic polynomial. For the physical
odd \(7\nmid N\) model the nonvanishing hypothesis is supplied by
[FM-008](frozen_algebraic_spectral_simplicity.md).

## 2. Integer packing forces unbounded dimension

The [height calculation in FM-011](frozen_effective_gap_floor.md#integral-frequency-basis-and-height-controls)
gives distinct algebraic integers \(\beta_i=800a_i\), all of whose
conjugates have modulus at most \(800(79/50)=1264\). The phase-gauged Jacobi representation
is used for integrality; no assertion that the raw off-diagonal entries
are individually integral after that scaling is needed. Take a common
number field \(L\) containing all the \(\beta_i\), and map each integer
to its vector of values in all embeddings \(L\hookrightarrow\mathbb C\).
These vectors lie in a real span of dimension at most \(r\), since a
rational basis of the original numbers also spans their image vectors
over the reals. Equip that span with the induced sup norm. Each vector
has norm at most \(1264\). The distance between distinct vectors is at least
one: the product over embeddings of their coordinate differences is
the nonzero rational integer norm of the algebraic integer
\(\beta_i-\beta_j\), and so not all its factors can have modulus \(<1\).
The \(N\) open balls of radius \(1/2\) about the vectors are disjoint
and fit in the ball of radius \(1264+1/2\). Comparing Lebesgue volumes
in that span gives \(N\le2529^r\). The [independent fourth-moment argument](frozen_fourth_rank_floor.md)
also proves \(d\ge2\) in every admissible dimension. For the trace-zero physical
dimensions \(r=d\), giving (1).

## 3. Precisely what the observations recover

The [sharp finite-fiber observation theorem](sharp_finite_form_factor_recovery.md)
applied to \(p_m=\operatorname{Tr}U^m\), \(F_m=|\operatorname{Tr}U^m|^2\)
shows that a block of the indicated length algebraically determines all
eigenvalues (for complex traces with fixed algebraic determinant) or
all their ratios (for form factors). Conversely the sums are Laurent
polynomials in these coordinates. Their fields thus have equal
transcendence degrees. At \(N=3\) the projective degree is demonstrably
two and the full degree three; the fixed-determinant formulation requires
adjoining that determinant to complex-trace samples in this exceptional
case. The [finite full-rank theorem](frozen_form_factor_algebraic_freedom.md)
strengthens (1) to exact rank \(N-1\) for the other certified dimensions
through 101, even for arbitrarily chosen distinct sample times rather
than consecutive blocks. Extending that full rank to unbounded \(N\)
remains a separate question.

[A separate leading-slope theorem](frozen_heisenberg_polynomial_rigidity.md) excludes bounded-degree identities on selected first-Heisenberg-window intensities.
