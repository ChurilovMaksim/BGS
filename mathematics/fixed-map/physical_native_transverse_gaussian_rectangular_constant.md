# Exact leading term for singular, rectangular and weighted transverse Gaussian forms

**BGS-TRACE-635**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_transverse_gaussian_leading_constant.md](physical_native_transverse_gaussian_leading_constant.md) (G). This is an analytic theorem. It does not evaluate the actual signed trace phase. The parameters are fixed here. For moving exponents and matrices in the square nonsingular model use the separate uniform-onset note; the constants in the present result need not be uniform at a change of critical face.

## 1. Statement

Take any real \(m\times n\) matrix \(A\), no rank requirement. Let \(D=m+n,\ X=\{1,\ldots,m\},\ Y=\{1,\ldots,n\}\) as **disjoint** index sets, \(E=X\sqcup Y\), and \(0<t_e<1,\ q_e=1-t_e\). In this integral \(m,n\) are matrix dimensions, not orbit lengths. Write \(z=(x,y)\), and let
\[
 I_{A,t}(K)=\int_{\mathbb R^D} e^{iKx^{\mathsf T}Ay}
                  \prod_{e\in E}|z_e|^{-t_e}e^{-z_e^2/2}\,dz .
\]
Regard the rows of \(A\) and the coordinate forms of \(\mathbb R^n\) as one indexed family of linear forms, with labels \(X,Y\), respectively. Retain all multiplicities and zero rows. Define
\[
 \Delta(S)=\operatorname{rk}S
             -\sum_{e\in S\cap X}q_e-\sum_{e\in S\cap Y}t_e,\qquad
 \beta=\sum_{e\in X}q_e+\min_{S\subset E}\Delta(S).
\]
Let \(r\ge1\) be the largest **number of members** of a strict inclusion chain of minimizing subsets, counting the empty set if it occurs. Put \(p=r-1,\ L=\log K\). We prove that \(I_{A,t}(K)>0\) for every \(K\), and as \(K\to\infty\),
\[
 \boxed{
 I_{A,t}(K)=K^{-\beta}
      \left[\mathcal C_{A,t} L^p+
       \begin{cases}
       O_{A,t}(L^{p-1}),&p>0,\\
       O_{A,t}(K^{-c}),&p=0,
       \end{cases}\right],\qquad 0<\mathcal C_{A,t}<\infty .
 }
 \tag{R1}
\]
Here \(c=c(A,t)>0\); §3 gives a convergent integral formula for \(\mathcal C_{A,t}\), including the exact normalization. In particular \(\beta\ge0\), with equality only if \(A=0\). The rank and flag data are not inferred by imposing a transversal position on any submatrices.

## 2. Positive mixture and the critical polytope

Let \(\mathcal M\) consist of all pairs \(M=(I,J)\) of subsets of \(X,Y\) with \(|I|=|J|\) and nonzero \(\det A_{I,J}\), including the empty minor of determinant 1. Write
\[
 c_M=|\det A_{I,J}|^2,\quad k_M=|I|,\quad a_M=1_{I\sqcup J},
 \quad h_e(u)=(1-e^{-2u})^{t_e/2-1}\quad(u>0).
\]
For \(K=e^L\), the exact positive formula is
\[
 \begin{split}
 I_{A,t}(K)
  &=C_t\int_{[0,\infty)^D} e^{-q\cdot u}
       \prod_e h_e(u_e)
       \left[\sum_{M\in\mathcal M}c_M
            e^{2(k_M L-a_M\cdot u)}\right]^{-1/2}\,du,\\
 C_t&=(2\pi)^{D/2}\prod_e\frac{2^{1-t_e/2}}{\Gamma(t_e/2)} .
 \end{split}
 \tag{R2}
\]
Indeed use the scalar mixture
\[
 |z|^{-t}=\frac{2^{-t/2}}{\Gamma(t/2)}
        \int_0^\infty a^{t/2-1}e^{-az^2/2}\,da .
\]
Absolute integrability before interchanging the integrations follows from the original integrable Gaussian density. Given the \(a_e\)'s, Gaussian integration in \(x\) and then \(y\) has prefactor \((2\pi)^{D/2}\prod_e(1+a_e)^{-1/2}\) and multiplier \(\det(I+K^2 V^{\mathsf T}V)^{-1/2}\), where \(V_{ij}=A_{ij}/\sqrt{(1+a_i)(1+a_j)}\) using disjoint row and column labels. Expanding in principal minors and using Cauchy–Binet gives the sum of squared minors in (R2) upon setting \(1+a_e=e^{2u_e}\). The scalar measure contributes \(2e^{-q_e u_e}h_e(u_e)\,du_e\) before the Gamma normalization. This proves (R2) and positivity.

Consider on \(v\in[0,\infty)^D\) the convex piecewise linear function
\[
 \Phi(v)=q\cdot v+\max_{M\in\mathcal M}(k_M-a_M\cdot v),\qquad
 P=\arg\min_{v\ge0}\Phi(v).
 \tag{R3}
\]
It is coercive by the empty minor and \(q_e>0\). Thus \(P\) is a nonempty compact polytope. The minimum is nonnegative, vanishing only at \(v=0\) with no nonempty minor, exactly \(A=0\).

For a direct identification, put \(b_e=1-v_e\) on X and \(b_e=v_e\) on Y. Let \(w_e=q_e\) on X and \(w_e=t_e\) on Y. The bases of the indexed forms in §1 are in bijection with \(\mathcal M\) by \(\mathcal B=I\sqcup(Y\setminus J)\). Indeed the determinant of these n forms is \(\pm\det A_{I,J}\), by the selected coordinate rows. Hence
\[
 \Phi(v)=\sum_{e\in X}q_e+
               \max_{\mathcal B}\sum_{e\in\mathcal B} b_e-w\cdot b .
 \tag{R4}
\]
Every minimizer has \(0\le b_e\le1\). A negative row weight can be raised to zero without changing the maximum basis weight: a basis containing such a row can replace it by a nonnegative coordinate form, since the coordinates span, and a similar replacement is possible after its weight has been raised to zero. This change strictly decreases the objective. A coordinate weight exceeding one can be lowered to one at a strict decrease: a maximum-weight basis contains every coordinate form of weight \(>1\), since the coordinates are independent and every row has weight \(\le1\); after lowering, some maximizing basis still contains that form. Explicitly, in a basis missing it its basis expansion must use a row with nonzero coefficient, and exchanging that row cannot decrease the weight if the coordinate weight is at least one. The maximum drops by the amount lowered, which is more than the decrease of \(w\cdot b\).

On this cube let \(S_u=\{e:b_e\ge u\}\) for \(0<u<1\). Sorting the forms by decreasing weight and greedily retaining the independent ones gives
\[
 \Phi(v)=\sum_{e\in X}q_e+\int_0^1\Delta(S_u)\,du ,
 \tag{R5}
\]
since at every height the retained high forms span that level. In particular \(\min\Phi=\beta\): equality follows by taking \(b=1_S\) for a minimizing subset. Equality in (R5) requires and suffices that all sets of **positive duration** minimize \(\Delta\). On any strictly nested chain of minimizing sets the convex combinations of their indicator vectors all qualify, since their superlevel sets, except at finitely many heights, are exactly members of that chain. Conversely every minimizing vector is the convex combination using its level durations, including an empty-set duration when positive. Thus in b-coordinates \(P\) is the union of the finitely many corresponding simplices. The indicators of a strict chain are affinely independent, since their successive differences have disjoint nonempty supports. A finite union of simplices has the dimension of its largest member here: if the convex polytope had larger dimension the simplices would have zero volume in its affine hull. Therefore \(\dim P=r-1=p\).

## 3. Exact normal integral

Let \(T=\operatorname{span}(P-P)\) be the p-dimensional tangential subspace. Let \(\mathcal Z=\{e:v_e=0\ \forall v\in P\}\), and
\[
 \mathcal M_*=\{M:k_M+(q-a_M)\cdot v=\beta
                              \text{ for all }v\in P\}.
\]
It is nonempty: the maximum in (R3) is attained at any relative interior point of \(P\), and any affine inequality tight there is tight throughout \(P\). The same observation applies to coordinate inequalities. Put
\[
 \begin{split}
 \mathcal N&=\{z\in T^\perp:z_e\ge0\text{ for }e\in\mathcal Z\},\\
 G(z)&=\prod_{e\in\mathcal Z} h_e(z_e)
   \left[\sum_{M\in\mathcal M_*}c_M
                 e^{2(q-a_M)\cdot z}\right]^{-1/2},\\
 \mathcal C_{A,t}&=C_t\,\operatorname{vol}_p(P)
                    \int_{\mathcal N}G(z)\,d\operatorname{vol}_{D-p}(z).
 \end{split}
 \tag{R6}
\]
All volumes are Euclidean in the indicated affine or linear spaces; in dimension zero use counting measure. The factors \(h_e\) are interpreted almost everywhere. Each coordinate axis in \(\mathcal Z\) belongs to \(T^\perp\), so these coordinates actually vary independently in the cone \(\mathcal N\). In particular their near-zero singularities, of powers \(t_e/2-1>-1\), are locally integrable in (R6).

We use an elementary polyhedral gap:
\[
         \Phi(v)\ge\beta+c_1\operatorname{dist}(v,P)\qquad(v\ge0).
 \tag{R7}
\]
For a proof by contradiction take a sequence of exterior points for which the quotient \((\Phi-\beta)/\operatorname{dist}(\cdot,P)\) tends to zero. At each nearest point \(p_i\in P\), pass to a subsequence so the active coordinate and affine inequalities are the same, and the unit displacement directions \(d_i\) converge to \(d\). For all active coordinate constraints one has \(d_e\ge0\), and for all active affine constraints \((q-a_M)\cdot d\le0\) by the quotient bound. Hence \(p_i+\epsilon_i d\in P\) for sufficiently small \(\epsilon_i>0\), since there are only finitely many other constraints and all have slack at that particular \(p_i\). Nearest-point projection gives \(d_i\cdot d\le0\), contrary to convergence to the unit vector \(d\). This proves (R7) with a fixed positive constant.

At a relative interior point of \(P\), take a short step along \(z\in\mathcal N\). Its distance to \(P\) is the step length times \(|z|\), and only the active affine forms can realize the maximum at a sufficiently small step. By (R7),
\[
 \max_{M\in\mathcal M_*}(q-a_M)\cdot z\ \ge\ c_1|z|.
\]
It follows that \(G(z)\le C e^{-c_1|z|}\prod_{e\in\mathcal Z}h_e(z_e)\), proving finiteness of (R6). Strict positivity is immediate.

## 4. Error control, including singular boundary factors

Multiply the integrand in (R2), excluding \(C_t\), by \(e^{\beta L}\), extending by zero outside the positive orthant. Denote the result by \(f_L(u)\). It is bounded by
\[
 |f_L(u)|\le C \exp[-c_1\operatorname{dist}(u,LP)]
                         \prod_{e\in E}h_e(u_e)
 \tag{R8}
\]
on the orthant by (R7), since the coefficient of every allowed minor is positive. Write \(u=y+z\) uniquely with \(y\in\operatorname{aff}(LP)\), \(z\in T^\perp\). We compare \(f_L\) to \(g_L(u)=1_{\{y\in LP,\ z\in\mathcal N\}}G(z)\). This product integrates to \(L^p\mathcal C_{A,t}/C_t\) by orthogonal splitting. It too has a bound as in (R8), with product over \(\mathcal Z\) only, because \(\operatorname{dist}(u,LP)=|z|\) on its support. In these envelope bounds one may replace \(h_e(u_e)\) by \(h_e(|u_e|)\) almost everywhere on all of \(\mathbb R^D\). The integral over any unit cube parallel to the coordinate axes of either product of h-factors is bounded by a fixed constant, by one-dimensional integrability and boundedness at infinity.

Suppose first \(p>0\). Denote the relative boundary of \(LP\) by \(\partial_r(LP)\). For \(y\notin LP\) the nearest point of \(LP\) is on this boundary, so \(g_L=0\) and (R8) applies with distance to \(\partial_r(LP)\). For \(y\in LP\), let
\[
 D_y=\min(L,\operatorname{dist}(y,\partial_r(LP))).
\]
On \(LP\), each coordinate \(y_e\) with \(e\notin\mathcal Z\) and each inactive affine slack
\[
        L(\beta-k_M)-(q-a_M)\cdot y,\quad M\notin\mathcal M_*,
\]
is at least \(c_2 D_y\) for some common \(c_2>0\). Indeed if constant on this affine space it is a strictly positive constant times \(L\). Otherwise descend in the unit direction of its negative tangential gradient until the relative boundary. The distance traveled is at least \(D_y\), and the terminal value is nonnegative. This proves the claimed lower bound by finiteness.

When \(D_y\) is larger than a fixed constant and \(|z|\le c_3 D_y\) with \(c_3>0\) sufficiently small, the inactive coordinates are uniformly positive and \(h_e(y_e+z_e)=1+O(e^{-cD_y})\) for them. The constraints on the active coordinates are exactly those of \(\mathcal N\). The inactive exponential terms in (R2), after incorporating the outside exponential into the square root, have ratio \(O(e^{-cD_y})\) to the active sum: for each inactive term the log exponent divided by two is at most \(-c_2 D_y+(q-a_M)\cdot z\), while the active maximum is nonnegative. Hence on this region
\[
 |f_L(u)-g_L(u)|\le C e^{-cD_y}g_L(u).
\]
If instead \(|z|>c_3 D_y\) or \(D_y\) is bounded, use the separate bounds (R8) for the two functions. Since \(\operatorname{dist}(y,\partial_r(LP))\le C D_y\) by bounded diameter after rescaling, in every case the absolute error is bounded by
\[
 C e^{-c'\operatorname{dist}(u,\partial_r(LP))}
    \left(\prod_{e\in E}h_e(|u_e|)+
                            \prod_{e\in\mathcal Z}h_e(|u_e|)\right).
\]
The boundary is covered by \(O_{A,t}((1+L)^{p-1})\) unit balls, as a finite union of scaled faces of dimension at most \(p-1\). Bound its distance envelope by a constant times the sum of corresponding exponential envelopes centered at those balls. Each has bounded integral against the h-products by the unit-cube estimate. This proves the asserted \(O(L^{p-1})\) error.

If \(p=0\), \(P\) is a point. Every inactive affine slack and every nonzero coordinate there scales as a fixed positive multiple of \(L\). Use \(D_y=L\) in the interior comparison for \(|z|\le c_3 L\); on the complement use (R8) and the analogous bound for \(g_L\). The unit-cube bound now gives an exponentially small error \(O(e^{-cL})\) after normalization in both regions. This proves (R1).

## 5. Checks and interpretation

For an \(A\) of all ones in dimension two by two at a common exponent \(t\), the only possible minimizing sets are the empty set, both rows, and all four forms, with penalties \(0,2t-1,0\), respectively. Thus for \(t<1/2\) one has \(K^{-1}(C+O(K^{-c}))\); for \(t=1/2\) the leading order is \(K^{-1}(\log K)^2\); for \(t>1/2\) it is \(K^{-2(1-t)}\log K\). All leading constants are strictly positive. For a zero matrix the entire original Gaussian product is unchanged and \(p=\beta=0\). The empty or zero-dimensional active sets in (R6) are therefore not artificial exceptions.

For nonsingular square \(A\) at a single common exponent \(t\), (R1) specializes to G1. The exponent is \(n(1-t)\) and the logarithmic degree agrees with G's strongly connected component count; the integral representation (R6) is an alternative formula for its leading coefficient. This proof uses neither a rank-regularization limit nor comparison of signed tests by inclusion.
