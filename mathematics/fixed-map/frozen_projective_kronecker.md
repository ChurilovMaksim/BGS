# The literal Floquet eigenphases generate a projectively Haar orbit in certified dimensions

**Claim ID:** `BGS-TRACE-378`

**Read the order of quantifiers.** This is an exact theorem about powers of
the original fixed matrix, not an ensemble and not an approximation with
a larger kick. At each certified dimension its time limit is taken to
infinity; the theorem does not put its onset at a Heisenberg time. The
all-order arithmetic statement is stronger than absence of repeated
eigenvalues or avoidance of root-of-unity quotients.

## What is certified

The exact certificate covers **every odd \(3\le N\le101\) with \(7\nmid N\)**:
43 dimensions, not a random sample. It determines the full Galois group
of the kick characteristic polynomial over \(K\) to be \(S_N\) in each
one (105 modular witnesses, counting their roles). There is no claim
that this finite range proves anything about uniformity or infinitude.

Let \(A_N,M_N\) be the raw matrices in
[the fixed-model dictionary](fixed_model_symmetry_theorem.md) and
\(U_N(t)=e^{itA_N}M_N\). Keep \(N\ge3\) odd and \(7\nmid N\).
Let \(K=\mathbb Q(\zeta_{4N})\).
The conclusions below hold when the characteristic polynomial of \(A_N\)
over \(K\) has either of the following **sufficient, finite-testable** properties:

* \(N\) is prime and its Galois group contains an \(N\)-cycle;
* its Galois group acts doubly transitively on its \(N\) roots.

The algebraic nonresonance conclusion generalizes to an algebraic
Hermitian generator and invertible algebraic middle matrix whose leading
principal minors in the generator eigenbasis are nonzero. The circle
equidistribution statements also need unitarity at real time.

For each certified \(N\), each nonzero real algebraic \(t\), and every
order \(h\ge1\), let \(\lambda_1,\ldots,\lambda_N\) be the Floquet
eigenvalues. Any two **distinct multisets** of \(h\) eigenvalues have
products whose ratio is transcendental. In particular every nonzero
integer character \(\lambda^q=\prod_j\lambda_j^{q_j}\) of total degree
\(\sum_j q_j=0\) is transcendental. Take \(t=10^{-80}N\) in the physical
model.

Consequently
\[
  \big((\lambda_1/\lambda_N)^m,\ldots,
       (\lambda_{N-1}/\lambda_N)^m\big)_{m\ge1}
\]
is equidistributed on the *full* \((N-1)\)-torus. Equivalently, time
averaging any continuous common-phase-invariant function of the powers
\((\lambda_j^m)_j\) gives its average at \(N\) independent Haar circle
phases. One should not replace “projective” by an unrestricted
\(N\)-torus: for instance the kick has zero trace in alias-free dimensions
and the determinant of the metaplectic factor is a root of unity.

## 1. Frobenius witnesses for the actual generator

For a verification prime \(\ell>5\), \(\ell\equiv1\bmod4N\), choose
\(\omega\in\mathbb F_\ell^\times\) of exact order \(4N\). The specialization
\(\zeta_N\mapsto\omega^4,\ i\mapsto\omega^N\) defines a degree-one prime
of \(K\). All coefficients of the raw matrix \(4000 A_N\) are algebraic
integers; \(4000\) is a unit at every verification prime. Thus the
characteristic polynomial of that scaled matrix is monic integral,
and reduction followed by the unit change of polynomial variable
preserves the factor degrees of the tested unscaled characteristic
polynomial modulo \(\ell\). By [Dedekind's cycle-type theorem, J. S.
Milne, *Algebraic Number Theory*, Theorem 8.23](https://www.jmilne.org/math/CourseNotes/ANT301.pdf#page=146),
a squarefree factorization with degrees \(d_1,\ldots,d_s\) gives a
Galois element with that cycle type. The statement also follows directly
by lifting residue-field Frobenius: the roots have distinct reductions,
and Frobenius permutes them in the irreducible-factor orbits.
An irreducible reduction gives an \(N\)-cycle. At a second prime the
pattern \((N-1,1)\) supplies a point stabilizer transitive on its
complement, which combined with the first cycle yields double transitivity.
Different primes and different orders of the roots pose no compatibility
issue, because this stabilizer argument is invariant under conjugacy.

The machine-readable certificate lists the dimension, required factor
patterns, prime, and choice of \(\omega\); neither eigenvalue numerics nor
rounded phase gaps are involved. The first implementation cuts the exact
Jacobi matrix after its unique missing bond and computes its monic
continuant. The independent implementation starts instead with the raw
two-variable Fourier symbol, builds the full modular Weyl matrix, obtains
the characteristic polynomial from traces by Newton identities
(\(\ell>N\)), and factors it independently. As a minimal hand-check,
at \(N=3\), \((\ell,\omega)=(13,2)\), both give
\(X^3+6X^2+10X+7\) modulo 13. Its values at residues \(0,\ldots,12\)
are \(7,11,7,1,12,7,5,12,8,12,4,3,2\), so it is irreducible.
At the first composite dimension \(N=9\), \((397,301)\) gives a 9-cycle
and \((109,107)\) gives type \((8,1)\).

The extra 43 witnesses certify the **full symmetric group**, although this
is not necessary for the time law. Their squarefree factorization has
exactly one quadratic and all the other factors of odd degree. Raise the
corresponding Frobenius permutation to the lcm of its odd cycle lengths
(take 1 for an empty list): the surviving action is a single
transposition. A transitive group of prime degree is primitive, because
equal-size blocks partition its prime-sized orbit. A doubly transitive
group is also primitive. In a primitive permutation group containing a
transposition, form the graph with edges all group conjugates of that
transposition. Its connected components are blocks. An edge rules out a
partition into points, hence the graph is connected, and its edge
transpositions generate the full symmetric group.

## 2. Affine rational independence of the generator spectrum

Let \(a_1,\ldots,a_N\) be the distinct real roots of the generator's
characteristic polynomial. Suppose that \(\sum q_j a_j=\sum q_j=0\)
for rational numbers \(q_j\). With a doubly transitive group, average
the first equality under the stabilizer of \(i\). It follows that
\[
 q_i\,\Bigl(a_i-\frac1{N-1}\sum_{j\ne i} a_j\Bigr)=0.
\]
If \(q_i\ne0\), this identifies \(a_i\) with the mean of all roots.
That mean is fixed by the group, so transitivity makes all roots equal,
a contradiction. Hence all \(q_i=0\).

For prime \(N\) a single cycle suffices. The subspace of rational relation
vectors of coordinate sum zero is stable under that cycle. The cyclic
augmentation space is the irreducible rational representation
\(\mathbb Q[X]/(1+X+\cdots+X^{N-1})\): the polynomial is cyclotomic and
irreducible, and the coordinate differences span its dimension \(N-1\).
Thus a nonzero relation would force the entire augmentation space to be
relations, again making \(a_i=a_j\). In either case all multiset sums of
one given size are distinct, at *every* order.

## 3. Multiplicative transfer at every nonzero algebraic time

Order \(a_1>\cdots>a_N\). Write \(b_j\) for the leading principal minors
of \(M_N\) in this basis, \(b_0=1\). They are nonzero by the existing
[FM-008 theorem](frozen_algebraic_spectral_simplicity.md). Its
imaginary-time leading-coefficient argument shows that \(e^{sA_N}M_N\)
has eigenvalues \((b_j/b_{j-1})e^{s a_j}(1+o(1))\) as
\(s\to+\infty\). At any **fixed** order \(h\) the products indexed by the
multisets of that order now have distinct exponential modulus scales, by
the affine independence just proved.

Let \(P_h(t,X)\) be the characteristic polynomial on the \(h\)-th
symmetric power of \(U_N(t)\); each multiset occurs exactly once in this
polynomial. Its coefficients, its discriminant, and the resultants with
\(\eta^{\deg P_h}P_h(t,X/\eta)\) for any
\(\eta\in\overline{\mathbb Q}^{\times}\), are finite exponential polynomials
in \(t\), with algebraic coefficients and algebraic frequency exponents.
Indeed the spectral projectors of \(A_N\) are algebraic, and the symmetric
power is polynomial in the matrix entries. At \(t=-is\) the discriminant
is nonzero for large \(s\). For any fixed \(\eta\ne1\) the resultant is
also nonzero there: different multisets have distinct scales and a nonzero
product cannot equal \(\eta\) times itself. After combining equal
exponents, [Lindemann–Weierstrass, in the form used by
FM-008](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences)
therefore makes these same discriminants and resultants nonzero at each
fixed nonzero algebraic \(t\). No uniformity as \(h\to\infty\) is required.
This proves the claimed transcendence, not merely inequality at a
numerically resolved precision.

## 4. The full time orbit, including the determinant

At the allowed odd dimensions the mean of the diagonal's sine term is
zero by parity. The only possible nonzero Fourier alias among
\(1,6,7,8\) in the remaining centered cosine expression is \(6\) at
\(N=3\): \(7\nmid N\). Therefore \(\operatorname{Tr}A_3=-3/20\)
and \(\operatorname{Tr}A_N=0\) for the other certified dimensions.

Write the metaplectic matrix as diagonal quadratic chirps times the
unitarily normalized Fourier matrix at multiplier \(4^{-1}\pmod N\).
Their two determinants multiply to one since
\(6\sum_{x=0}^{N-1}x^2=N(N-1)(2N-1)\). The permutation of Fourier
rows by \(4^{-1}\) is a square and has positive sign. For the ordinary
positive-exponential Fourier matrix evaluate its determinant as
\(\prod_{x<y}(\zeta^y-\zeta^x)/N^{N/2}\). All factors
\(2\sin(\pi(y-x)/N)\) are positive. Their phases multiply to
\(i^{N(N-1)/2}\exp(\pi i (N-1)^2/2)=i^{N(N-1)/2}\) since \(N\) is odd;
unitarity fixes the modulus one. Thus
\[
 \det M_N=i^{N(N-1)/2}.
\]

For each certified \(N\ge5\), let \(\xi=i^{N(N-1)/2}\) and
\(h=\operatorname{ord}(\xi)\in\{1,2,4\}\). For every character vector
\(q\notin\mathbb Z\mathbf1\), \(\lambda^q\) is transcendental: if it were
algebraic, the nonzero zero-sum character with exponent
\(Nq-(\sum q_j)\mathbf1\) would have algebraic value
\((\lambda^q)^N/\xi^{\sum q_j}\). Along **each** residue \(m\equiv r\bmod h\)
the power vector is thus Haar equidistributed on the *whole*
determinant fiber \(\prod_j z_j=\xi^r\) by the character criterion.
Unrestricted time visits the union of the \(h\) fibers with equal weights.

At \(N=3\) the trace of the generator is nonzero. Averaging an arbitrary
rational relation over its transitive Galois group immediately forces
its coefficient sum to vanish, since its average is the product of that
sum and the nonzero mean of the roots. Affine independence now rules out
*every* rational linear relation. The same imaginary-time proof compares
multisets of different sizes by taking the resultant of their two
symmetric-power characteristic polynomials, including the empty product
when necessary. All nontrivial characters are transcendental and the
power vector is Haar equidistributed on the entire \(\mathbb T^3\).

## 5. Actual time statistics and their boundary

For each nonzero integer character of the projective torus the time
average is a geometric mean with a nontrivial unit-modulus ratio, hence
tends to zero. Trigonometric approximation proves Haar equidistribution.
For example at every certified \(N\) one has the exact infinite-time
moments, with arbitrary fixed complex spectral marks \(c_j\):
\[
 \lim_{L\to\infty}\frac1L\sum_{m=1}^L
    \Big|\sum_{j=1}^N c_j\lambda_j^m\Big|^{2h}
 =\sum_{k_1+\cdots+k_N=h}
    {(h!)^2\over \prod_j(k_j!)^2}\prod_j|c_j|^{2k_j}.
\]
In particular the unweighted fourth moment is exactly \(2N^2-N\), and
at equal times the distribution of the trace modulus is the modulus of
the ordinary \(N\)-step planar random walk with independent uniform unit
steps. This is a deterministic statement about a single exact matrix.

There is an exact moving-window consequence. Write \(I_M=M+\{1,\ldots,T\}\),
\(D_T(x)=T^{-1}\sum_{m=1}^T e(mx)\), \(\lambda_j=e(\theta_j)\), and let
\(C_{M,T}\) be the normalized window covariance of two fixed coefficient
vectors \(u,v\). Its exact infinite-start variance is
\[
 \lim_{L\to\infty}\frac1L\sum_{M=1}^L
 \left|C_{M,T}-N^{-1}\sum_j u_j\overline{v_j}\right|^2
  =\frac1{N^2}\sum_{j\ne k}|u_jv_k|^2
              |D_T(\theta_j-\theta_k)|^2.
\]
Different ordered off-diagonal gaps are different characters: a gap
collision would equate two different degree-two multisets. Thus the
display follows directly by Cesàro orthogonality. This holds for any
fixed \(T\), including \(T=N\), but averages window **starts to infinity**.
It does not evaluate the original prescribed window starting at \(m\asymp N\),
supply an effective equidistribution rate, show CUE, or justify an exchange
of time and dimension limits. No proof is given here that the Galois
criterion holds for an unbounded sequence of dimensions.

## 6. The eventual law can be quantitatively far from an initial window

At the literal \(\tau=10^{-80}\), let \(p_N\) be the order of the
classical cat matrix modulo odd \(N\). For each of the 43 dimensions
certified above and every positive multiple \(T\) of \(p_N\) with
\(T\le10^{68}\),
\[
 \frac1T\sum_{m=1}^T|\operatorname{Tr}U_N^m|^4
      > (2N^2-N)+5.96 .
\]
The proof combines two distinct facts. The eventual value \(2N^2-N\)
uses the arithmetic theorem above. For the finite comparison, exact
adjoint Weyl covariance gives
\(|\operatorname{Tr}M_N^m|^2=\#\ker(S^m-I\bmod N)\).
Over a full period the squared kernel sizes have a mean at least
\(2N^2-N+6\) in the 43 dimensions. This is a finite integer replay:
it computes the modular powers and Smith kernel sizes, with a direct
vector enumeration as a small-dimension cross-check. The smallest
margin is at \(N=3\), with bare fourth moment 21 and eventual kicked
moment 15; at \(N=101\) the two values are 1,020,201 and 20,301.
The replay bounds every projective period in the table by 108.
In operator norm, unitary telescoping gives
\[
 \|U_N^m-M_N^m\|\le m N |\tau|\|A_N\|,\qquad \|A_N\|\le79/50 ,
\]
using the [maintained diagonal and hopping bound](pell_microscopic_window.md#1-the-covering-estimate).
Since both traces have modulus at most \(N\), the mean fourth-moment
error is at most \(2(79/50)N^5|\tau|(T+1)<0.034\) in this range.
This proves the finite separation, with no numerical phase resolution.

There is also a closely related finite dyadic bound independent of
the new Galois certificates. For every odd \(3\le N\le10^{39}\),
the [maintained elementary order bound](../spectral_research/proofs/research_round4_2026_10_21/dual_weyl_primitivity_and_quantitative_limits.md)
gives \(p_N\le4N/3\). Some \(m\) in \([N,2N)\) is therefore a
multiple of \(p_N\), and the bare propagator at that time is scalar.
The same telescoping bound gives
\(|\operatorname{Tr}U_N^m|/N\ge1-79/2500=0.9684\); its fourth power
exceeds \(7/8\). Consequently
\[
 \frac1N\sum_{N\le m<2N}|\operatorname{Tr}U_N^m|^4
      >\tfrac78 N^3 .
\]
This last estimate is a finite consequence of the inherited order
bound for all odd moduli. Neither finite time comparison supplies
a limit or an unbounded bad subsequence at fixed nonzero \(\tau\).
