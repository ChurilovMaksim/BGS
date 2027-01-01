# No algebraic comparison is exact at any literal clock: all-order coherent monitored-return arithmetic independence

**Actual finite theorem, all n and arbitrarily long dates.** For the unchanged zero-character U_N=e^(iN10^(-80)A_N)M_N, N=41^n, choose a single Haar unit port v, frozen through the entire chronological experiment. Let B_v(z)=1−1/<v,(I−zU_N)^(-1)v> and, for positive integers 1≤k≤m, b_(m,k)(v)=[z^m]B_v(z)^k. This is the k-fold coherent convolution of genuine first-detection amplitudes, not unmonitored return and not a convolution of probabilities. For l≥1 put E_(m,k,l)=E_v |b_(m,k)(v)|^(2l).

For **any** finite nonempty family (m_i,k_i,l_i) with distinct products m_i l_i, the numbers 1 and E_(m_i,k_i,l_i) are linearly independent over the algebraic numbers. In particular every single chronological return moment at every clock m≥k is transcendental. Every nonzero algebraic linear combination of such true full returns remains transcendental. It cannot exactly equal any corresponding combination of finite Haar U(N) comparison moments, which are rational. This applies at arbitrary growth of dates or echo powers with the dimension, as a statement of strict inequality of exact finite values, not quantitative separation. Real algebraic coefficients, even alternating signs or very finely selected clocks, are allowed. No conclusion for linearly dependent products m_i l_i is asserted. No lower bound uniform in N on the mismatch, no specific sign or asymptotic Sine, density or J2 closure.

## 1. Algebraic expression of the complete chronology, with nonzero extreme amplitude

Write lambda=(lambda_1,...,lambda_N) for the actual unit-circle eigenvalues. In an eigenbasis of the unitary, Haar marks w=(w_1,...,w_N) have uniform Dirichlet(1,...,1) law. Treat the eigenvalue variables L_i formally. With q_j=Σ_i w_i L_i^j, the complete renewal series B=1−(1+Σ_(j≥1)q_j z^j)^(-1) is formal, and the coefficient b_(m,k) is a homogeneous polynomial of degree m in L with coefficients rational polynomial in w. This follows by the formal geometric series for 1/(1+M), M(0)=0, raising to the power k, and keeping only degree m. No finite truncation deletes chronology terms of this coefficient.

The coefficient of L_i^m in b_(m,k) is found by setting every other L_j=0. This computation is formal, not a purported unitary comparator. Then q_series=1+w_i L_i z/(1−L_i z), so

  B(z)=w_i L_i z/(1−(1−w_i)L_i z),
  [L_i^m] b_(m,k)=C_(m,k)(w_i):=binom(m−1,k−1) w_i^k(1−w_i)^(m−k).

Consequently [L_i^(ml)] b_(m,k)^l=C_(m,k)(w_i)^l. These polynomials are strictly positive on the open simplex, including k=m. Their positivity is special to the complete chronological coefficient: arbitrary masked paths can cancel this monomial.

Define the symmetric Laurent polynomial

    F_(m,k,l)(L)=E_w[b_(m,k)(L,w)^l b_(m,k)(L^(-1),w)^l].

Its coefficients are rational since each Dirichlet mark monomial of total degree d has exact expectation (N−1)! Π_j alpha_j!/(N+d−1)!. It is symmetric by permutation invariance of the common marks and agrees with E_(m,k,l) on unitary eigenvalues, since b has real mark-polynomial coefficients. This conjugation is represented by formal inverse eigenvalues *before* complex continuation. Do not use absolute values at nonunitary points. For i≠j, the maximal transfer monomial L_i^(ml)L_j^(−ml) has coefficient

    E_w [ C_(m,k)(w_i) C_(m,k)(w_j) ]^l >0.                  (1)

It is unique in the product at that exponent: the first polynomial is homogeneous degree ml and all exponents nonnegative; the second has degree −ml and all exponents nonpositive. Any cancellation of exponents at another index would exhaust strictly positive degree and reduce the transfer ml. Thus no hidden cancellation of (1). Simultaneously, every Laurent exponent vector charge has sum zero and total positive charge at most ml.

## 2. Transfer to the physical kick and linear independence

Use the audited FM008/TRACE1295 arithmetic input: A_N has distinct real algebraic eigenvalues a_1>...>a_N; in its algebraic eigenbasis, each principal minor along this order of the actual M_N is nonzero. Put examples b_j=det(M_N projected on the first j generator indices), b_0=1. The imaginary-time spectral hierarchy is

    Lambda_i(s)=(b_i/b_(i−1)) exp(s a_i)(1+o(1)), s→+∞,

for the eigenvalues of exp(s A_N)M_N, by the already verified separated dominant elementary coefficients (as used in TRACE1387). This is at each fixed N, with no uniform dimension assertion. Formal inverse eigenvalue expressions are legitimate on this invertible family.

Evaluate F on the hierarchy using its finite Laurent expansion. The unique largest real exponent is ml(a_1−a_N)>0, realized by the monomial in (1) with i=1,j=N, since positive and negative degrees each at most ml and the slope extrema are strict. Its coefficient, times (b_1/b_0)^(ml) (b_N/b_(N−1))^(−ml), is nonzero. Every competing monomial has strictly smaller real exponent, hence

    F_(m,k,l)(Lambda(s))=c_(m,k,l) exp(ml(a_1−a_N)s)(1+o(1)), c_(m,k,l)≠0.        (2)

For a finite collection with distinct ml, a nonzero algebraic linear combination together with any algebraic constant therefore cannot vanish identically on this imaginary-time ray: use the maximum nonzero ml. This is a finite-dimensional algebraic ray, not a procedure claiming the physical map follows the ray.

Every symmetric Laurent polynomial in eigenvalues of an invertible matrix is a rational polynomial in the elementary coefficients and the inverse determinant (clear denominators by one common product of roots and apply the fundamental theorem of symmetric polynomials). Thus the given combination specializes in the algebraic eigenbasis to a genuine Laurent polynomial in X_i corresponding to U(X)=diag(X_i) M_N. The formal determinant is det(M_N) Π_i X_i, an invertible Laurent monomial. Substitute any integer-lattice basis (omega_j)_j of the additive subgroup generated by N10^(-80)a_i; write X_i=Z^(v_i), with integral exponent vectors. The Laurent polynomial in these independent coordinates is nonzero because its restriction to Z_j=exp(s omega_j/(N10^(-80))) on the hierarchical real ray gives the nonzero expression (2). For the literal physical values Z_j=exp(i omega_j), every two distinct Laurent monomials have distinct algebraic complex exponents. Lindemann–Weierstrass implies their exponentials are linearly independent over the algebraic numbers. Therefore the nonzero Laurent polynomial cannot vanish at the literal physical point. This proves the claimed finite arithmetic independence (even comparison to arbitrary algebraic constants). No Galois permutation transitivity or all-order additive Sidon assumption on eigenvalues at the physical pin is needed.

For comparison, finite Haar U(N) expectations of these same fixed coefficient moments are rational: the chronological coefficients are polynomials with integer coefficients in U and the fixed coordinate port and their conjugates. Haar integration of products of entries is the finite rational orthogonal projection onto invariant tensors (permutation contractions span the invariant subspace, even when their Gram matrix is singular); solving its Gram projection with rational entries gives rational coefficients. Equivalently use the standard finite unitary Weingarten formula, with rational generalized inverse in singular degree. This classical fact is not a statement that these matrices approximate the native map. The k=l=1 Haar first-return probability formula in the companion exact echo theorem is a particular illustration. Formula (1) in the present proof prevents any exact equality of a nonzero algebraic-filtered return family to such rational comparisons. It does not evaluate a macroscopic limit or its defect.

**Status.** Written derivation; author exact coefficient tests and finite Lean positivity controls accompany it, independent review required. New result at the literal map: all-clock stability of an arithmetic distinction under even powered complete coherent chronology, not just unmonitored spectral trace intensities. The primary early Kac question remains the actual strict positive-scale cancellation, which qualitative transcendence does not supply.
