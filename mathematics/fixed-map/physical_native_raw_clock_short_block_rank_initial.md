# Short blocks of actual intensities detect an unbounded algebraic rank

12 December 2026. This theorem concerns the **unmodified pinned map** \(U_N=e^{iN\tau A_N}M_N\) at every nonzero real algebraic \(\tau\), in particular \(10^{-80}\). It excludes exact algebraic dependence in growing windows. It makes no lower bound on the numerical distance to any algebraic variety or any assertion of random-matrix statistics.

## 1. Statement and comparison

Fix odd \(N\ge3,\ 7\nmid N\), and write \(k=\overline{\mathbb Q}\). Let
\(a_1>\cdots>a_N\) be the eigenvalues of the original Hermitian kick \(A_N\). For any distinct positive kick gap \(\beta\) put
\[
 H(\beta)=\#\{(i,j):a_i-a_j>\beta\},\qquad
 r(\beta)=\#\{(i,j):a_i-a_j=\beta\}.
\]
These counts include all multiplicities of equal differences. For arbitrary positive integers \(g,M,L\) let
\[
  K_m=|\operatorname{Tr}U_N^m|^2,\qquad
  F=k\big(K_{gM},K_{g(M+1)},\ldots,K_{g(M+L-1)}\big).
\]
Then
\[
 \boxed{\displaystyle
 \operatorname{trdeg}_k F\ \ge\
 \dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
       \{\beta>0:H(\beta)+r(\beta)\le L,\ r(\beta)>0\}.}              \tag{W1}
\]
In fact those gaps lie in the rational span of the degrees of elements of F, for a single exponential degree valuation. The claim allows arbitrary positive integer dilation g of the clocks, not an arbitrary residue class.

Consequently with
\[
 s=\min\left\{N-1,\left\lfloor\frac{\sqrt{1+8L}-1}{2}\right\rfloor\right\}
\quad\text{one has}\quad
 \boxed{\displaystyle \operatorname{trdeg}_k F\ge
                         \frac{\log(1+2s)}{\log 3797}.}              \tag{W2}
\]
Thus **every growing consecutive block** of actual intensities has unbounded transcendence degree as \(N,L\to\infty\), uniformly over its starting time. In particular this holds for the entire strict Heisenberg window \(N<m<2N\), for every growing subinterval of that window, and for blocks of growing length at every spacing \(g\) started at a positive multiple of g. An algebraic nonzero normalization and subtraction of algebraic reference terms at each time do not change the field. A collection of L generators of a field of transcendence degree d contains d algebraically independent members. This is an unbounded number of independent individual intensities, not a claim about every prescribed subset, nor one about their signed weighted sum.

The earlier **frozen_transcendence_rank_transfer** determines the full rank on blocks of \(\lfloor N^2/4\rfloor\) intensities. It is stronger for those much longer blocks. The earlier **frozen_heisenberg_polynomial_rigidity** excludes polynomial identities of each fixed bounded degree on larger selected subsets of the first band. Here the number guaranteed is smaller, but arbitrary polynomial degree is allowed on **every** growing block. We use the principal-minor theorem **FM-008** and the integrality observation **FM-011**. No full symmetric Galois group or generic independent kick levels are assumed.

## 2. The degree field and the Floquet roots

Let \(V=\operatorname{span}_{\mathbb Q}\{a_j\}\), \(d=\dim_{\mathbb Q} V\), and choose a rational basis \(u_1,\ldots,u_d\), divided by a common positive integer so that all \(a_j\) are integral linear combinations of the chosen \(u_i\). Put
\[
        X_i=e^{iN\tau u_i},\qquad B=k(X_1,\ldots,X_d).
\]
The \(X_i\) are algebraically independent by Lindemann–Weierstrass: distinct Laurent monomials have distinct algebraic exponents, and \(\tau\ne0\) is algebraic. On Laurent polynomials assign degree to \(X^\nu\) by \(\sum\nu_i u_i\) and take the maximum for sums after collecting monomials. The top term is unique. Extend by subtraction to B, obtaining a valuation v in the convention
\[
 v(0)=-\infty,\qquad v(fg)=v(f)+v(g),\qquad v(f+g)\le\max(v(f),v(g)).
\]
The valuation is trivial on k, with residue field k; reduce elements of degree at most zero modulo those of negative degree. All \(K_m\) lie in B because unitarity gives
\(
 K_m=\operatorname{Tr}(U_N^m)\operatorname{Tr}(U_N^{-m})
\)
and the matrix entries are Laurent polynomials over k in the \(X_i\).

Extend v to the splitting field of the characteristic polynomial of \(U_N\) over B. For completeness, a local valuation ring is dominated by a maximal local subring of the extension in the domination order, by unions of chains. If y is outside that maximal ring C, then \(\mathfrak m_C C[y]=C[y]\), else localization would give a larger dominating local ring. The resulting polynomial expression for 1 with coefficients in \(\mathfrak m_C\) makes \(y^{-1}\) integral over C. Nakayama's lemma on \(C[y^{-1}]\) and maximality force \(y^{-1}\in C\). Thus C is a valuation ring restricting to the original one, giving the extension. In an algebraic extension every new value has a positive integer multiple in the old value group, by comparing maximal terms in a polynomial equation, so we retain the ordered real-valued convention. We will only use the residue characteristic zero.

Denote by \(e_l\) the characteristic coefficients in the elementary symmetric convention, \(e_0=1\). In the algebraic eigenbasis of the kick, **FM-008** gives a nonzero leading principal minor of \(M_N\) at every size. The unique largest l-subset sum consequently gives
\[
                        v(e_l)=a_1+\cdots+a_l.                       \tag{W3}
\]
Write the Floquet roots in decreasing order of degree as \(\Lambda_1,\ldots,\Lambda_N\). In fact
\[
                             v(\Lambda_j)=a_j .                     \tag{W4}
\]
Indeed, the polygon of partial sums of the decreasing root degrees lies weakly above (W3), by expanding each \(e_l\); equality holds at the endpoints and at all strict changes of root degree by uniqueness of the largest product. A repeated root degree would make a linear segment between equality points, impossible by strict concavity of (W3). This proves (W4), also proving simplicity for this argument. These are degrees in the auxiliary algebraic field, **not** moduli of the physical Floquet roots.

## 3. Lifting a functional to an exact derivative annihilating the observations

Write \(\Gamma_F=\operatorname{span}_{\mathbb Q}v(F^\times)\subset V\). We first have
\[
                        \dim_{\mathbb Q}\Gamma_F=\operatorname{trdeg}_k F.
                                                                         \tag{W5}
\]
Independence of degrees implies algebraic independence by the unique highest monomial in any putative relation, so the left side is at most the right side. Likewise elements of B with degrees independent modulo \(\Gamma_F\) are algebraically independent over F. Taking a basis of \(V/\Gamma_F\) represented by degrees from B shows \(d-\dim\Gamma_F\le\operatorname{trdeg}_F B\); the reverse bound in (W5) follows by the transcendence-degree tower formula.

For a rational-linear functional \(h:V\to\mathbb Q\), let \(D_h\) be the k-derivation of B given by \(D_h X_i=h(u_i)X_i\). For each \(f\in B^\times\),
\[
      v(D_h f/f)\le0,\qquad
      \operatorname{res}(D_h f/f)=h(v(f)),                            \tag{W6}
\]
first by the top monomial and then by the quotient rule. Suppose h vanishes on \(\Gamma_F\). We need a derivation killing F exactly, not merely on initial terms. Choose \(f_1,\ldots,f_b\in F^\times\) whose degrees are a rational basis of \(\Gamma_F\), and linear functionals \(h_j\) on V dual to these degrees. The matrix \((D_{h_j} f_i/f_i)_{ij}\) has reduction I. Consequently the equations
\[
        D=D_h+\sum_{j=1}^b c_j D_{h_j},\qquad D f_i=0
\]
have a solution with \(c_j\in B,\ v(c_j)<0\): the right-hand sides after division by \(f_i\) have zero residue by (W6). This derivation D still satisfies (W6) with the same h for every \(f\in B^\times\). By (W5) the \(f_i\) form a transcendence basis of F. In characteristic zero, D kills all of F and extends uniquely to the splitting field, by implicit differentiation of separable minimal polynomials.

Moreover
\[
        v(D\Lambda_j/\Lambda_j)\le0,\qquad
        \operatorname{res}(D\Lambda_j/\Lambda_j)=h(a_j).             \tag{W7}
\]
To see this, set \(T_l=(-1)^l e_l\Lambda_j^{N-l}\) in the characteristic equation \(\sum_l T_l=0\). By (W3)–(W4) only \(l=j-1,j\) attain the highest degree; \(T_j/T_{j-1}\) reduces to \(-1\). Differentiate and solve:
\[
 \frac{D\Lambda_j}{\Lambda_j}
  =-\frac{\sum_l T_l\,D e_l/e_l}{\sum_l (N-l)T_l}.
\]
After division by \(T_{j-1}\) the denominator has residue 1, and the negative numerator has residue \(h(v(e_j))-h(v(e_{j-1}))=h(a_j)\). This proves (W7).

## 4. Annihilating the larger ratios

Index ordered pairs by p and put \(R_{ij}=(\Lambda_i/\Lambda_j)^g\). By (W4) and (W7), their degrees are \(g(a_i-a_j)\), and \(c_p=D R_p/R_p\) has degree at most zero with residue \(g h(a_i-a_j)\). For the observed clocks the power sums
\[
        \sum_p R_p^{M+t}=K_{g(M+t)},\qquad 0\le t<L
\]
belong to F. Differentiating them, and cancelling the positive integer \(M+t\), gives
\[
                       \sum_p c_p R_p^{M+t}=0 .                     \tag{W8}
\]
Suppose \(H(\beta)+r(\beta)\le L\) for a positive gap \(\beta\). Make the degree-\(H(\beta)\) polynomial
\[
               P(X)=\prod_{p:v(R_p)>g\beta}(1-X/R_p).
\]
Take linear combinations of (W8) **after differentiation** using these coefficients in the splitting field. This yields
\[
                \sum_p c_p R_p^{M+t}P(R_p)=0,\quad 0\le t<r(\beta).
\]
Nothing requires P to lie in the observed field. At all ratios with degree at most \(g\beta\) its value reduces to 1, while the larger ratios have been killed exactly. Divide the last display by \(R_*^{M+t}\) for one ratio at the target degree and reduce. Lower ratios disappear because \(M+t>0\). Thus
\[
       g h(\beta)\sum_{p:v(R_p)=g\beta}
                 \operatorname{res}(R_p/R_*)^{M+t}=0,
                      \qquad 0\le t<r(\beta).                        \tag{W9}
\]
If \(h(\beta)\ne0\), combine equal nonzero residues \(z_j\) with their positive integer multiplicities \(n_j\). The first as many equations as there are distinct residues give a Vandermonde system on the nonzero vector \((n_j z_j^M)_j\). This is impossible in residue characteristic zero. Therefore \(h(\beta)=0\) for every rational functional killing \(\Gamma_F\), which proves \(\beta\in\Gamma_F\). This proves (W1), including arbitrary ties.

## 5. A uniform count

In decreasing order, the j-th distinct positive gap has multiplicity at most j. Indeed if \(a_i-a_l\) is this gap, the \(i-1\) distinct gaps \(a_{i'}-a_l\) with \(i'<i\) are larger, so \(i\le j\); for any i the same gap determines at most one l. There are at least \(N-1\) distinct positive gaps by fixing the lower endpoint. Thus the first s distinct positive gaps in (W2) are detected, since \(s(s+1)/2\le L\).

For clarity we give the height and packing constants. The numbers \(800a_i\) are algebraic integers. Indeed in the path gauge the diagonal of \(A_N\) is
\(\cos7\theta+r(\theta)/10+r(\theta)\sin\theta/100-1/10\), with \(r=(1-\cos7\theta)(1+\cos\theta)\). Multiplication by 800 clears every denominator in its roots-of-unity expansion; the gauged hopping \(r/200\) has the same property. This is the integrality argument of **FM-011**. Every conjugate of \(A_N\) is Hermitian with norm at most \(593/500\): the raw Fourier cap is the sum of real and imaginary coefficient magnitudes \(4744/4000\); the roots-of-unity action preserves the unitary Weyl factors and Gaussian-rational coefficient magnitudes. Every conjugate of \(800(a_i-a_j)\) therefore has absolute value below 1898.

Map 0 and the scaled s detected gaps with both signs to their embedding vectors in a common number field. The \(1+2s\) vectors lie in a real subspace of dimension at most \(\dim\Gamma_F\), since their numbers belong to that rational span. Their mutual sup-norm distances are at least 1 by the nonzero integral field norm of each difference. Open balls of radius \(1/2\) in this subspace are disjoint and fit in the ball of radius \(1898+1/2\). Volume comparison gives
\(1+2s\le3797^{\dim\Gamma_F}\), proving (W2).

## 6. What the argument uses

The block detection argument (W1) applies more generally to \(e^{itA}M\) with algebraic Hermitian A of simple spectrum and algebraic unitary M having nonzero leading principal minors in the decreasing A-eigenbasis, at every nonzero real algebraic t. The proof then uses \(t\) in place of \(N\tau\). For a family with uniform cleared-denominator algebraic integers and bounded conjugates of the levels, (W2) holds with the corresponding packing constant. No assumption on rational independence of all A-levels or simplicity of all gaps is needed.

The exact replay checks the degree term count, the logarithmic differentiation cancellation, and tie filtering on finite arithmetic examples. It does not replace the algebraic proof. The numerical value of (W2) can be modest even for very large N; the qualitative advance is the divergence in **every** growing short block, independent of its location. Exact algebraic freedom is not probabilistic independence and does not bound clock averages.
