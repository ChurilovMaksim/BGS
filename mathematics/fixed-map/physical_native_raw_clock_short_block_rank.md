# Exact arithmetic rank in the first Heisenberg band and its translates

Registry: **BGS-TRACE-661**. Independently checked internally; no external refereeing.

12 December 2026. This concerns the **unmodified pinned operator** \(U_N=e^{iN\tau A_N}M_N\) at every nonzero real algebraic \(\tau\), in particular \(10^{-80}\). We prove an exact field-rank result, not a bound on trace magnitude or spacing statistics.

## 1. Statement

Fix odd \(N\ge3,\ 7\nmid N\), and write \(k=\overline{\mathbb Q}\). Let \(a_i\) be the N distinct real eigenvalues of the original Hermitian kick \(A_N\), and put
\[
  r=\dim_{\mathbb Q}\operatorname{span}\{a_i\},\qquad
  d=\dim_{\mathbb Q}\operatorname{span}\{a_i-a_j\}.
\]
For positive clocks let \(p_m=\operatorname{Tr}U_N^m,\ K_m=|p_m|^2\). Consider
\[
 F=k\big(K_M,K_{M+g},\ldots,K_{M+(L-1)g}\big),
 \quad M,g,L\ge1,\qquad g/\gcd(M,g)\ \text{odd}.
\]
This covers every consecutive block, every odd spacing, and every integer dilation of a consecutive block. Then
\[
 \boxed{\displaystyle
 \min\{d,\max(\lceil L/2\rceil,d+L-N+1)\}
 \ \le\ \operatorname{trdeg}_k F\ \le\ \min(d,L).}                 \tag{W1}
\]
In particular
\[
 \boxed{\displaystyle L\ge\min\{N-1,2d-1\}
             \quad\Longrightarrow\quad\operatorname{trdeg}_k F=d .} \tag{W2}
\]
Thus the **strict first Heisenberg window \(N<m<2N\)** already has the entire arithmetic rank of all intensities, as does every translate remaining in positive clocks. All projective eigenvalue ratios of the Floquet map and all other intensities are algebraic over the field of such a block. This does not assert unique or well-conditioned numerical inversion. At \(N\ge5\) in this family \(r=d\), and \(d\ge\log N/\log1899\). In particular the rank tends to infinity in **every** growing block under the stated step condition, no matter how slowly its length grows with N.

For **complex traces**, any L distinct positive clocks, with no progression requirement, satisfy
\[
 \boxed{\displaystyle \operatorname{trdeg}_k k(p_{m_1},\ldots,p_{m_L})
                    =\min(L,r).}                                   \tag{W3}
\]
The same holds for clocks all negative. If \(d=N-1\), any L distinct positive intensity clocks also give exact rank \(\min(L,d)\), without a progression requirement. We make no general full-rank conjecture into an assumption: d is the actual rational rank, not replaced by \(N-1\).

The previous **frozen_transcendence_rank_transfer** obtains full rank on blocks of \(\lfloor N^2/4\rfloor\) intensities and, at fixed algebraic determinant, \(N-1\) consecutive complex traces. Here \(N-1\) intensities always suffice, and complex clocks can be arbitrary of one sign. **frozen_form_factor_algebraic_freedom** already gives the arbitrary-clock conclusions for certified full-rank instances. **frozen_heisenberg_polynomial_rigidity** excludes identities of each fixed bounded degree on larger selected subsets of the first band. Here we obtain an unrestricted algebraic rank in each whole block. We use the all-principal-minors theorem of **FM-008** and the integrality observation of **FM-011**.

All proofs below except the numerical height bound apply to a general \(e^{itA}M\) with algebraic Hermitian A having simple spectrum, algebraic unitary M with **all principal minors in the A-eigenbasis nonzero**, and nonzero real algebraic t. For that version use t in place of \(N\tau\).

## 2. A valuation whose spectral order can be chosen

Let \(V=\operatorname{span}_{\mathbb Q}\{a_j\}\). Give V any order induced by an **injective rational-linear score** \(\sigma:V\to\mathbb R\); in coordinates one chooses scores of a rational basis linearly independent over the rationals. Relabel the \(a_i\) in decreasing score order, which need not be numerical order. All comparisons of weights in V below are in this order. This changes neither the operator nor the observations.

Choose a rational basis \(u_1,\ldots,u_r\) of V divided by a common positive integer so that every \(a_i\) is an integral linear combination of the chosen \(u_j\). Put \(X_j=e^{iN\tau u_j}\) and \(B=k(X_1,\ldots,X_r)\). These numbers are algebraically independent by Lindemann–Weierstrass: distinct Laurent monomials have distinct algebraic exponents. On Laurent polynomials assign weight \(\sum\nu_j u_j\) to \(X^\nu\) and take the maximum weight after grouping. The top monomial is unique. Extend by subtraction to the quotient field B, obtaining a valuation v with weights in V and convention
\[
 v(0)=-\infty,\qquad v(fg)=v(f)+v(g),\qquad
 v(f+g)\le\max\{v(f),v(g)\}.
\]
It is trivial on k, with residue field k; reduce elements of weight at most zero modulo those of negative weight. The observations belong to B by the algebraic spectral projectors of A and the identity \(K_m=\operatorname{Tr}(U_N^m)\operatorname{Tr}(U_N^{-m})\) from physical unitarity.

Extend v to the splitting field of the characteristic polynomial of \(U_N\) over B. For completeness the local valuation ring is dominated by a maximal local subring C of the extension in the domination order, by unions of chains. If y is outside C, then \(\mathfrak m_C C[y]=C[y]\), else localization at a maximal ideal over \(\mathfrak m_C\) gives a larger dominating local ring. Expressing 1 as a polynomial in y with coefficients in \(\mathfrak m_C\) makes \(y^{-1}\) integral over C. Nakayama's lemma on \(C[y^{-1}]\) and maximality force \(y^{-1}\in C\). Thus C is a valuation ring restricting to the original one. In an algebraic extension every new value has a positive integer multiple in the old value group by comparison of maximal terms in a polynomial equation, so the values still belong to the ordered rational span V. Residue characteristic is zero.

Write \(e_l\) for the characteristic coefficients in elementary symmetric convention, with \(e_0=1\). In the kick eigenbasis **FM-008** gives a nonzero leading principal minor of \(M_N\) in **every** ordering. Hence the unique largest l-subset sum gives
\[
                            v(e_l)=a_1+\cdots+a_l.                 \tag{W4}
\]
Write the Floquet roots in decreasing order of weight as \(\Lambda_1,\ldots,\Lambda_N\). Then \(v(\Lambda_j)=a_j\). Indeed the polygon of partial sums of their decreasing weights, drawn using \(\sigma\), lies weakly above (W4) by expanding each \(e_l\); equality holds at both endpoints and at each strict change of root weight, by uniqueness of the largest product. A repeated root weight would make a linear segment between equality points, impossible by strict concavity of (W4). These are auxiliary algebraic weights, **not** physical eigenvalue moduli.

## 3. An exact derivation annihilating the measurements

For any observed subfield \(k\subset F\subset B\) put
\(\Gamma_F=\operatorname{span}_{\mathbb Q}v(F^\times)\subset V\). One has
\[
                       \dim_{\mathbb Q}\Gamma_F=\operatorname{trdeg}_k F .
                                                                    \tag{W5}
\]
Rational independence of weights implies algebraic independence by a unique highest monomial, giving the inequality from left to right. Likewise elements with weights independent modulo \(\Gamma_F\) are independent over F. A basis of \(V/\Gamma_F\) represented by weights of elements in B gives \(r-\dim\Gamma_F\le\operatorname{trdeg}_F B\), proving equality by the transcendence-degree tower formula.

For any rational-linear functional \(h:V\to\mathbb Q\), let \(D_h\) be the k-derivation of B with \(D_h X_i=h(u_i)X_i\). For \(f\in B^\times\),
\[
     v(D_h f/f)\le0,\qquad \operatorname{res}(D_h f/f)=h(v(f)),       \tag{W6}
\]
first by leading monomial and then by the quotient rule. Suppose h vanishes on \(\Gamma_F\). We need a derivation killing F exactly, not merely on leading terms. Choose \(f_1,\ldots,f_b\in F^\times\) whose weights are a rational basis of \(\Gamma_F\), and functionals \(h_j\) on V dual to these weights. The matrix \((D_{h_j} f_i/f_i)_{ij}\) reduces to I. Thus the equations
\[
       D=D_h+\sum_{j=1}^{b} c_j D_{h_j},\qquad D f_i=0
\]
have a solution with \(c_j\in B,\ v(c_j)<0\): after division by \(f_i\), the right sides have zero residue by (W6). This D still satisfies (W6) with the same h for all \(f\in B^\times\). By (W5) the \(f_i\) are a transcendence basis of F. Therefore D kills F, and extends uniquely to the splitting field, by implicit differentiation in characteristic zero.

Moreover
\[
       v(D\Lambda_j/\Lambda_j)\le0,\qquad
       \operatorname{res}(D\Lambda_j/\Lambda_j)=h(a_j).              \tag{W7}
\]
Indeed put \(T_l=(-1)^l e_l\Lambda_j^{N-l}\) in the characteristic equation \(\sum_l T_l=0\). Only \(l=j-1,j\) attain the highest weight, and \(T_j/T_{j-1}\) reduces to \(-1\). Differentiating gives
\[
      \frac{D\Lambda_j}{\Lambda_j}
           =-\frac{\sum_l T_l\,D e_l/e_l}{\sum_l(N-l)T_l}.
\]
After division by \(T_{j-1}\) the denominator has residue 1 and the negative numerator has residue \(h(v(e_j))-h(v(e_{j-1}))=h(a_j)\). This proves (W7).

## 4. Two measurement lemmas

**Consecutive filtering.** Suppose F is the intensity field in §1. In the chosen score, for a positive gap \(\beta\) let H be the number of ordered pairs with gap strictly larger, and b the number with gap equal to \(\beta\). We claim
\[
 H+b\le L,\qquad [\,b\le2\ \text{or}\ g\mid M\,]
                      \quad\Longrightarrow\quad \beta\in\Gamma_F .   \tag{W8}
\]
Use D from §3. Index ordered pairs by p and write \(R_{ij}=\Lambda_i/\Lambda_j\), \(c_p=D R_p/R_p\). By (W7), \(v(R_{ij})=a_i-a_j\), \(v(c_p)\le0\), and the residue of \(c_{ij}\) is \(h(a_i-a_j)\). The observed powers yield, by differentiation followed by division by the positive clock,
\[
                    \sum_p c_p R_p^{M+tg}=0,\qquad 0\le t<L .
\]
Make the degree-H polynomial
\(
 P(X)=\prod_{p:v(R_p)>\beta}(1-X/R_p^g).
\)
Take linear combinations of these equations **after differentiation**, with the coefficients of P in the splitting field. This gives
\[
                 \sum_p c_p R_p^{M+tg} P(R_p^g)=0,\quad 0\le t<b .
\]
At all ratios with weight at most \(\beta\) the polynomial value reduces to 1; larger ratios are killed exactly. Divide by \(R_*^{M+tg}\) using any ratio at the target weight and reduce. Terms of smaller weight disappear since the clocks are positive. Thus
\[
       h(\beta)\sum_{p:v(R_p)=\beta} z_p^{M+tg}=0,\qquad
       z_p=\operatorname{res}(R_p/R_*),\quad 0\le t<b.               \tag{W9}
\]
For \(b=1\) the sum is nonzero. For \(b=2\) the first two sums cannot both vanish: otherwise the quotient \(\eta\) of the two nonzero residues satisfies \(\eta^g=1,\ \eta^M=-1\), impossible when \(g/\gcd(M,g)\) is odd. For any b with \(g\mid M\), group the nonzero residues \(z_p^g\) by equal value. The first as many rows as there are distinct groups give a Vandermonde system with nonzero coefficients, since each multiplicity is positive in residue characteristic zero. Therefore every rational h killing \(\Gamma_F\) vanishes at \(\beta\), proving (W8).

**Arbitrary positive clocks with simple top weights.** Suppose observed sums are \(\sum_p R_p^m\) on l distinct positive clocks, where the list comprises either the roots or the ordered ratios and its l largest weights are simple. Then all l top weights lie in \(\Gamma_F\). Indeed the coefficient matrix after differentiation on these l terms has entries \(R_p^m\). Its determinant has a unique term of greatest weight, by strict rearrangement of the increasing clocks and distinct weights. Every determinant obtained by replacing one column by a lower-weight column has strictly smaller weight, since each clock is positive. Cramer's rule gives \(v(c_p)<0\) on the top l terms, using \(v(c_p)\le0\) for the others, where \(c_p=D R_p/R_p\). If there are no other terms these coefficients are zero. By (W7) all functionals h killing \(\Gamma_F\) vanish on the selected weights as claimed.

## 5. Ordering the gaps, including ties

**Finite geometry lemma.** A finite set of distinct points of affine dimension s admits a linear score whose first \(s+1\) points in descending order are affinely independent. For \(s=0\) this is immediate. Otherwise choose an exposed vertex v. In the s-dimensional difference space consider the nonempty polyhedron of functionals c satisfying \(c(v-x)\ge1\) for all other x. It contains no lines since the differences span the space, and has a vertex. Directly, from any feasible point whose tight constraints have rank below s, move along a nonzero direction preserving them until another independent constraint binds, reversing the direction if necessary. At a vertex the active differences span the space, so the corresponding points x, all on \(c(v-x)=1\), have affine dimension \(s-1\). By induction perturb the ordering within that hyperplane to put s affinely independent active points first there. A sufficiently small perturbation preserves v first and the separation from the inactive points. This proves the lemma, allowing a final small generic perturbation for a strict order.

Consequently in a vector space of dimension b spanned linearly by a finite point set one can order its first b points to be linearly independent. If the affine dimension is \(b-1\), the affine hull misses 0 and the preceding lemma suffices. In full affine dimension take a supporting facet whose plane misses 0 (a bounded full-dimensional polytope cannot have all facet planes through 0), and use the lemma within it, followed by a small perturbation of the supporting functional. For points with rational coordinates in a fixed basis all the required finite strict inequalities persist on an open set. One can therefore choose an injective rational-linear score on the whole rational span V, extending the score to extra directions and avoiding the countably many rational hyperplanes.

Apply this to the **distinct differences themselves** in the d-dimensional rational span of the \(a_i-a_j\), viewed as points in real coordinate space using a rational basis. The first d distinct differences can be made linearly independent and positive: the set is symmetric and has at least \(N-1\ge d\) positive elements in any strict score order. Reorder the \(a_i\) accordingly. The first gap is the diameter \(\delta=a_1-a_N\), with a single representation.

Every representation of any of these d gaps is a star edge, meaning it uses the first or last vertex. Indeed a non-star pair \(1<i<j<N\) gives
\[
            (a_i-a_j)+\delta=(a_1-a_j)+(a_i-a_N).
\]
Both gaps on the right are strictly larger than \(a_i-a_j\) and strictly below \(\delta\); even when they coincide this contradicts independence of the chosen gaps. Each selected gap other than the diameter therefore has at most two representations, one at each end. Moreover an interior vertex i participates in at most one selected star edge: the two potential lengths sum to \(\delta\), contradicting independence even if the two lengths coincide. Hence the first l of these d distinct gaps have at most
\[
                      \min(2l-1,\ N-1-d+l)                         \tag{W10}
\]
representations in total. The second bound uses at most \(N-1\) representations for all d, reserving at least one for each of the remaining \(d-l\).

Apply (W8) to each of the first l gaps for
\(l=\min\{d,\max(\lceil L/2\rceil,d+L-N+1)\}\).
Inequality (W10) ensures that the total multiplicity counted through each such gap is at most L. Equations (W5) and (W8) give the lower bound in (W1). For the upper bound, removing a common phase by shifting every level by \(a_N\) leaves each K unchanged. All such observations are in the field generated by exponentials of these shifted levels, of transcendence degree d by Lindemann–Weierstrass. The projective Floquet ratios are algebraic over this field by the characteristic polynomial of the shifted operator. This proves (W1)–(W2) and the algebraicity assertion when the observed rank equals d.

If \(d=N-1\), (W10) makes all d selected differences simple. Apply the second measurement lemma to any \(\min(L,d)\) clocks. For complex traces use the geometric lemma on the actual **levels** to put r independent levels first. Each is simple. The second measurement lemma gives (W3) by taking \(\min(L,r)\) clocks, with the matching upper bound from B. Negative clocks follow by conjugation. In particular these conclusions do not require any quantitative lower bound on a nonzero minor.

## 6. Height and finite checks

At \(N\ge5,\ 7\nmid N\), the generator has trace zero: the only nonconstant cosine modes on its diagonal have orders \(1,6,7,8\), none a multiple of such an odd N; sine modes sum to zero. Thus \(d=r\). The numbers \(800a_i\) are algebraic integers: in the path gauge the diagonal is \(\cos7\theta+r_0(\theta)/10+r_0(\theta)\sin\theta/100-1/10\), \(r_0=(1-\cos7\theta)(1+\cos\theta)\), and the hopping is \(r_0/200\) evaluated at the modular midpoint. Scaling by 800 clears every denominator in the roots-of-unity expansion. This is the integrality argument of **FM-011**. Every conjugate of \(A_N\) is Hermitian of norm at most \(593/500\): the raw Fourier cap is the sum of real and imaginary coefficient magnitudes \(4744/4000\), and the cyclotomic action preserves the unitary Weyl factors and Gaussian-rational coefficient magnitudes. Thus every conjugate of \(800a_i\) has modulus less than 949.

Map these N integers to their vectors of values under all embeddings of one common number field. They lie in a real subspace of dimension at most r, since a rational basis of their span also spans these vectors over the reals. Their mutual sup-norm distances are at least 1 by the nonzero integral field norm of each difference. Open balls of radius \(1/2\) in this subspace are disjoint and fit in the ball of radius \(949+1/2\). Volume comparison gives \(N\le1899^r\).

The companion exact replay exercises phase-torus Jacobians for the literal raw symbols in small finite fields, the valuation differentiation and filtering on exact arithmetic fixtures, and the gap-ordering and tie counts on finite point clouds. It does not substitute finite-field values for the transcendental coupling. The positive rank lower bound can be modest numerically. None of these arithmetic statements controls the size, sign, or distribution of a Heisenberg-time average.
