# All-rank completion by one late packet on the native phase torus

Companion to [BGS-TRACE-666](physical_native_raw_clock_supplementary_recovery.md).

12 December 2026. Companion to **raw_clock_supplementary_recovery** (C). The distinction matters: the polynomial-aperture theorem there assumes full algebraic genericity of the projective spectrum and allows **arbitrary complex spectral candidates**. Here there is **no full-rank hypothesis**, but competing profiles must be on the same native generator-phase torus. The time aperture below is much larger. We identify the entire field of intensities, without claiming uniqueness of the underlying spectrum up to inversion or uniqueness of the profile.

## 1. Statement

Let \(N\ge3\) be odd, \(7\nmid N\), and use \(k=\overline{\mathbb Q}\). For the unchanged \(U_N=e^{itA_N}M_N\) fix any nonzero real algebraic t, including \(N10^{-80}\). In an algebraic orthonormal eigenbasis of \(A_N\) denote its eigenlevels by \(a_i\) and \(M_N\) by C. As in **raw_clock_short_block_fibers** use
\[
 b_i=800(a_i-a_N),\quad \mathcal L=\sum_i\mathbb Z b_i,\quad
 d=\operatorname{rank}\mathcal L,\quad
 V(x)=\operatorname{diag}(x^{b_i}) C,\quad
 x\in\mathcal T=\operatorname{Hom}(\mathcal L,\mathbb C^\times).
\]
Here \(x^u=x(u)\). Write \(K_m(x)=\operatorname{Tr}V(x)^m\operatorname{Tr}V(x)^{-m}\) and \(x_*^u=e^{itu/800}\). The \(K_m=K_m(x_*)\) are the physical squared traces. For nonunitary candidates the definition is the reciprocal, not the absolute square.

Use any d algebraically independent observations among the strict band \(N<m_i<2N\), which exist by **raw_clock_short_block_rank_sharp**. Define
\[
 S=\sum_{i=1}^d m_i,\quad R=2N(N-1),\quad
 D=N^2[3796(S+1)+1]^d,\quad
 M_1(B)=R\,d\,D^3\left[(R-2)^2(1+D)+B\right].                        \tag{U1}
\]
For a threshold independent of the choice and d one may replace d by \(N-1\) and S by \(3N(N-1)/2\). Let
\(\mathscr S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right),\ Q=\operatorname{ord}_N(\mathscr S)\).
Besides the d base observations measure just **one scalar**
\[
            W_m=\sum_{j\in J} c_j K_{m+j},\qquad c_j\in k^\times.    \tag{U2}
\]
Either of the following works, with all nonzero weights arbitrary, for example all 1:

* **Consecutive packet:** \(J=\{0,1,\ldots,2N-3\}\), \(m>M_1(2N-3)\).
* **Sparse packet:** \(J=\{0\}\cup\{j\ge1:j\mid Q\}\), \(Q\mid m\), \(m>M_1(Q)\). This packet uses only \(1+\#\{j:j\mid Q\}=N^{o(1)}\) clocks. Its aperture can be taken \(m+Q=\exp(O(N\log N))\), not \(O(N)\).

Every native profile \(y\in\mathcal T\) giving the base values and the same scalar (U2) has the exact same multiset of ordered Floquet ratios as the physical operator, including multiplicities. In particular
\[
              k(K_j:j\ge1)=k(K_{m_1},\ldots,K_{m_d}, W_m).           \tag{U3}
\]
Thus one may always keep the whole strict band instead of selecting d indices. The same statement holds for any algebraically generic source point of this torus. A scalar packet is one exact weighted sum, not individually measured late intensities in the hypothesis. Nothing here estimates its numerical size, sign, or conditioning.

## 2. Algebraic degree and height without a symmetric spectral field

The physical point \(x_*\) is algebraically generic on the character torus by Lindemann–Weierstrass. Put \(F=k(K_{m_1},\ldots,K_{m_d})\). The normalized torus coordinates of any matching y in any lattice basis are independent since they give the d independent observations. Thus y is an F-conjugate of \(x_*\) in the sense of field embeddings; \(\mathcal B=k(x_*)\) is finite over F. In a finite normal extension L of F containing the conjugates of \(\mathcal B\) and all their Floquet roots, use the Galois-averaged height \(h_L\) of C §2. In particular the underlying prime places are those of the polynomial ring on the independent observations, and degree infinity. The product formula, projective quotient formula (C4), and constant-field criterion there do not use full spectral rank. Write \({\cal A}\) for the average from C §2 and \(p(f)=\max(0,-\nu(\sigma f))\) at a given valuation and conjugation.

For every directed ratio f, the following bounds hold:
\[
       [F(f):F]\le D,\qquad h_L(f)\le dD,\qquad
       f/g\notin k^\times\ \Longrightarrow\ h_L(f/g)\ge D^{-2}.      \tag{U4}
\]
Here f and g may come from different matching profiles. We give details to control the complexity even if the normalized levels have many rational relations.

For the first bound take \(x=x_*\). The eigenvalues of \(V(x)\otimes V(x)^{-{\rm T}}\) are all the ratios. Its entries have torus exponents \(b_i-b_j\), with sup norm at most 1898 in the vector of all number-field embeddings. The relevant lattice consists of algebraic integers and has separation at least one in this norm by **raw_clock_short_block_rank_sharp**, §6. The j-th characteristic coefficient of this \(N^2\)-dimensional tensor matrix therefore has exponents of norm at most \(1898j\). Reduction by its monic equation expresses \(f^a\) as a linear combination of \(f^e,\ 0\le e<N^2,\ e\le a\), with Laurent coefficients of exponent norm at most \(1898(a-e)\), by induction. The same norm bound \(1898m_i\) applies to the i-th measurement.

The \((D+1)^{d+1}\) monomials
\[
                 f^a\prod K_{m_i}^{n_i},\qquad 0\le a,n_i\le D
\]
therefore span over k a space of dimension at most
\[
                   N^2[3796D(S+1)+1]^d
                       \le D^{d+1} < (D+1)^{d+1}.
\]
Indeed open lattice balls of radius \(1/2\) are disjoint in the real span of dimension at most d. There is a nontrivial polynomial relation, necessarily involving f because the base values are independent. The primitive minimal polynomial \(P_f(K,T)\) over F, with denominators cleared, divides this relation in \(k[K,T]\) by Gauss's lemma. Here K denotes the tuple of base variables. Hence \(P_f\) has degree at most D in T and at most \(dD\) in K in total, with each individual degree at most D. This also bounds the minimal polynomial for any conjugate ratio.

If the T-leading coefficient is \(a(K)\), a finite pole of any root has order at most \(\nu(a)\): a larger pole would leave the leading term uniquely dominant. At infinity the corresponding bound is \(dD-\deg a\). The height of each root is therefore at most \(dD\). For a nonconstant quotient \(u=f/g\), its monic minimal polynomial over F has degree \(l\le D^2\) and some nonconstant coefficient. A nonconstant rational function in F has height at least one by the finite-place and infinity definitions. Each elementary coefficient has height at most \(l h_L(u)\): at a given place bound its pole by the sum of the positive poles of the l roots and use Galois invariance. This proves (U4).

Every individual off-diagonal ratio is nonconstant by **FM-008** at the original point, hence also in any F-conjugate profile. This does **not** presume distinct ratio classes modulo \(k^\times\).

## 3. Control of every class, including two-column circuits

Take the Euler derivation \(\partial K_{m_i}=\gamma_i K_{m_i}\) with rationally independent algebraic \(\gamma_i\) as in C §3. Its extension to L has constants k. For each ratio f, implicit differentiation gives
\[
       \frac{\partial f}{f}=\frac{A_f(K,f)}{B_f(K,f)},\qquad
 A_f=-\partial_K P_f,\quad B_f=T\,\partial_T P_f,
\]
where \(\partial_K\) is the Euler derivation on coefficients and \(\partial_T\) is the usual polynomial derivative. The denominator at f is nonzero by separability and \(f\ne0\). Both polynomials have bidegree at most \((dD,D)\) in \((K,T)\).

Represent each of the at most R classes modulo \(k^\times\) by f, from either side. For any polynomial \(U_f\in k[T]\) of degree at most B, the normalized jets
\[
            \frac{\partial^\ell (f^m U_f(f))}{f^m}
              =\frac{P_{\ell,f}(K,f)}{B_f(K,f)^{q_\ell}},
       \quad q_0=0,\quad q_\ell=2\ell-1\quad(\ell\ge1)
\]
have numerator bidegree at most \((q_\ell dD,\ q_\ell D+B)\). Indeed on an evaluated polynomial the derivative is
\((B_f\partial_K+A_f T\partial_T)/B_f\).
The first derivative costs one denominator; subsequent derivatives add two by the quotient rule exactly as in (C7).

If r of the \(f^mU_f(f)\) with \(U_f\ne0\) formed a minimal dependence over k, one would have \(2\le r\le R\). Use the Wronskian argument of C §4, clearing row \(\ell\) by the product over all r representatives of \(B_f(K,f)^{q_\ell}\). For either maximal minor the pole bound at a place is
\[
      (r-2)^2\sum_f \big(dD\,\mathbf1_{\nu=\infty}+D\,p(f)\big)
                                  + B\sum_f p(f).
\]
This holds also for \(r=2\), when the only row is the zeroth. Indeed the K variables have no finite poles and pole one at infinity; all factors are polynomials, and the extra degree B is charged once per chosen column in a determinant term. The average and (C4) give, for any two representatives in the circuit,
\[
     \frac{m}{D^2}\le m h_L(f/g)
            \le r\,dD\big((r-2)^2(1+D)+B\big).
\]
This contradicts \(m>M_1(B)\). Thus there are no such circuits, without requiring a uniform lower bound of type (C6) on same-side quotient heights.

## 4. What the packet resolves

Group the equality of (U2) by proportionality class, canceling the identical N diagonal terms. For a fixed representative f let the ratios in that class on the two sides be \(\alpha_i f\) and \(\beta_i f\), with constants in \(k^\times\), allowing repeated values and empty sides. The contribution is \(f^m U_f(f)\), where
\[
                 U_f(T)=\sum_{j\in J} c_j
                   \left(\sum_i\alpha_i^{m+j}
                         -\sum_i\beta_i^{m+j}\right)T^j .
\]
By §3 every polynomial is zero. Thus the two power sums in this formula coincide separately for each active clock **within each class**.

**Consecutive packet.** Within one spectrum the directed edges of a given class have outdegree at most one at each vertex: otherwise dividing two outgoing ratios gives a constant ratio of distinct roots, contrary to nonconstancy. The graph has no directed cycle, since the cycle product is 1 and would force a power of f to be constant. There are at most \(N-1\) edges on each side. After grouping identical constants the shifted Vandermonde system on \(j=0,\ldots,2N-3\) therefore has full column rank, since every constant is nonzero. The two multisets in the class coincide.

**Sparse packet.** In a single spectrum all constants comparing two ratios in the same class are Q-th roots of unity. To prove this, a constant equality \(\lambda_a\lambda_l=c\lambda_b\lambda_k\) implies the vanishing of the product over all four indices of the corresponding factors. That product is symmetric in the Floquet roots and a Laurent polynomial in the profile coordinates; vanishing at a generic point makes it identically zero. At the identity character the matrix is C, conjugate to the bare \(M_N\). Raw modular Weyl covariance implies \(M_N^Q\) is scalar, since it commutes with the full Weyl basis. All bare roots thus have equal Q-th powers, and any vanishing factor implies \(c^Q=1\).

In any nonempty class normalize f to one ratio in that class on one side, interchanging sides if needed. The constants on that side are Q-th roots of unity, so the sum at m is its positive cardinal a. The other side must be nonempty, of size b, and its constants are a common \(c\in k^\times\) times Q-th roots. Comparing the two sums at m and \(m+Q\) gives \(a=bc^m=bc^{m+Q}\), so \(c^Q=1\) and \(a=b\). For a primitive Q-th root \(\zeta\), write \(A(T)=\sum_{\ell=0}^{Q-1}d_\ell T^\ell\) for the integer multiplicity differences at \(\zeta^\ell\). Now \(A(\zeta^j)=0\) for every positive divisor j of Q. These test a primitive root at every order dividing Q. By cyclotomic conjugacy A vanishes on all Q-th roots, and hence A is zero. This proves multiset recovery.

For the size bound, \(Q\le N^4\) by counting residue matrices, already enough. More sharply, for every odd prime \(p\mid N\), \(\mathscr S\) has distinct reciprocal eigenvalues modulo p, since the discriminant is 32. Its order divides \(p-1\) or \(p+1\). Lifting to \(p^a\) costs at most a factor \(p^{a-1}\) by binomial expansion. Thus
\[
               Q\le N\prod_{p\mid N}(1+1/p)\le N\,d_{\rm div}(N),
\]
where \(d_{\rm div}\) counts positive divisors. The elementary estimate \(d_{\rm div}(n)\le C_\varepsilon n^\varepsilon\) follows by bounding \(a+1\le2^a\le p^{a\varepsilon}\) at all sufficiently large primes and absorbing the finitely many smaller prime suprema. Consequently \(Q\le N^{1+o(1)}\) and \(d_{\rm div}(Q)=N^{o(1)}\). This controls the **width and support count**, not the much larger starting clock.

## 5. Exact rational recovery and its limits

The common ratio multiset implies equality of the intensities at every positive clock. To get (U3), take an embedding of the finite native field \(\mathcal B\) over the right side of (U3) into its normal closure. Its profile coordinates give one of the candidates just considered. It fixes each \(K_j\); by separability an element fixed by every such embedding belongs to the base field. The reverse inclusion is immediate. The same argument in the arbitrary-spectrum setting of C gives the field of all multiples of h there, taking the labeled spectral field instead of \(\mathcal B\).

No algorithm evaluating these rational functions at finite precision is claimed. The large-clock condition does not impose an upper bound on any measured trace or address signed cancellation in the strict band; nor do we assert any completeness against candidates outside the native torus when its rational rank is deficient.
