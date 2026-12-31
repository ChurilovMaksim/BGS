# Exponentially sharp periodic-color profile law for the full signed determinant ratio on the tower

**Scope.** Use the exact normalized periodized Gaussian Weyl-Gabor frame $g_x$, $x\in(\mathbb Z/N)^2$, of the literal $N=41^n$ tower, and $E_x=|g_x\rangle\langle g_x|/N$, $\sum E_x=I$. Nothing below presumes the BGS law, and the theorem in fact applies to any unitary U on this frame. Choose fixed $1/2<\delta<1$, $d=41^{\lfloor(1-\delta)n/2\rfloor}$, $q=d^2$ and $L=N/q\asymp N^\delta$. There are q periodic residue colors $c\in(\mathbb Z/d)^2$. Write $B_c=\sum_{x\equiv c\pmod d}E_x$.

For fixed $b>a>0$, set $A=e^{-(b+a)/N},C=e^{-(b-a)/N}$ and $F_V(z)=\det(I-CzV)/\det(I-AzV)$. Define the complete signed color profile coefficients
\[
 P_{m,\mathbf n}=[z^m v^{\mathbf n}]F_{U\sum_c v_cB_c}(z),\quad
 \mathbf n=(n_c)_{c=1}^q,\quad \sum n_c=m.
\]
They are exactly all complete graph coefficients grouped by total visits to each color, including both repeated and singly occupied fine labels and all components. Their total is $f_m=[z^m]F_U(z)$. **Theorem:** for every fixed B>0,
\[
 \sum_{m\le BN}\sum_{|\mathbf n|=m}
 \left|P_{m,\mathbf n}-f_m\frac{m!}{\prod_c n_c!}q^{-m}\right|
 \le e^{-c_{a,b,B,\delta} L}                                      \tag{1}
\]
for large N. Thus every bounded test function of the full periodic color-occupation array can be compared to its independent uniform-color multinomial law with an exponentially small **total variation of signed grouped coefficients**. It is not just a finite family of transform evaluations or bounded derivatives. The multinomial is multiplied by the actual unknown scalar coefficient $f_m$; the claim does not make that coefficient positive or evaluate it. It also does not isolate a separate fine-label h=0 subtotal (that would require additional control beyond these color profiles), identify primitive W6 individual weights, or establish Sine₂/J₂.

The theorem extends to any fixed jointly shifted product of radial ratios, including conjugate shores, with either shared colors (total occupations across shores) or independently marked colors (separate multinomials). It also extends to the genuine macro ratio with independent macro-degree and physical-degree variables, for physical degree through BN. Precise form and proof below.

## 1. Exact Weyl-character alias and exponentially tight residue colors

Use the exact ordinary/midpoint Weyl system $W_k$ with normalized HS orthogonality $\operatorname{tr}_N(W_k^*W_l)=\mathbf1_{k=l}$, where $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$. Scalar convention signs do not affect its exact conjugation character $W_x^*W_k W_x=e_N(\pm\sigma(k,x))W_k$ with the consistent symplectic sign. Since $g_x=W_xg_0$ up to a unit scalar, the Weyl coefficient of $q B_c$ is
\[
 \operatorname{tr}_N(W_k^*qB_c)=\frac q{N^2}\langle g_0,W_k^*g_0\rangle \sum_{x\in c+H}e_N(\pm\sigma(k,x)),
 \qquad H=(d\mathbb Z_N)^2.
\]
The finite character sum is zero unless $k\in H^\perp=((N/d)\mathbb Z_N)^2$; in that case it is $|H|e_N(\pm\sigma(k,c))$, with $|H|=N^2/q$, so the prefactor cancels exactly. This is ordinary finite character orthogonality, not approximate Fourier sampling. At k=0 the coefficient is exactly one. The native zero-time Gaussian overlap bound (TRACE556 coherent frame) gives for all centered integer representatives $|\langle g_0,W_k^*g_0\rangle|\le C_0e^{-c_0|k|_N^2/N}$. Aliased representatives in the dual lattice have the form $k=(N/d)\ell$, with centered $\ell\in(\mathbb Z/d)^2$, hence $|k|_N^2/N=L|\ell|^2$. Expanding in the complete Weyl basis and using $\|W_k\|=1$ gives uniformly in c
\[
 \boxed{\|q B_c-I\|\le C\sum_{\ell\in\mathbb Z^2\setminus\{0\}}e^{-c_0L|\ell|^2}\le C'e^{-c' L}.}             \tag{2}
\]
The final bound is ordinary Gaussian shell summation. The exact character annihilator requires the divisor d, which is why this particular exponential estimate is asserted on the tower, not all odd dimensions. The earlier arbitrary balanced microscopic color theorem handles all odd N but with a weaker error and does not imply (1).

## 2. Uniform full complex polydisk ratio error

For arbitrary $|v_c|\le1$ let $T(v)=\sum v_cB_c$ and $\bar v=q^{-1}\sum v_c$. The tight-frame identity $T(v)=J^*\operatorname{diag}(v_{c(x)})J$ gives $\|T(v)\|\le1$, while (2) gives $\|T(v)-\bar v I\|\le Ce^{-c'L}$ uniformly over the entire q-dimensional polydisk. Interpolate $T_s=\bar v I+s(T(v)-\bar v I)$; every $T_s$ is a contraction. This proof deliberately does **not** invert $T_s$ or divide by $\bar v$, since the scalar mean may vanish and the polydisk includes zero weights.

For $r=A,C$, $|z|\le1$, the resolvent of $I-rzUT_s$ has norm at most $(1-C)^{-1}\le C_{a,b}N$. Use the analytic zero-at-zero determinant logarithms and Jacobi differentiation in s. Their difference from scalar interpolation is bounded in absolute value by the integral of $r|z| N\|(I-rzUT_s)^{-1}\|\|T(v)-\bar vI\|\le C_{a,b}N^2e^{-c'L}$. Subtract the A and C logs. For every contraction V its ratio modulus on the unit disk is at most $M=e^a$ by scalar eigenvalue root factors (zero eigenvalues contribute one), so log interpolation or $|e^u-1|\le2|u|$ for small u gives
\[
 \sup_{|z|\le1,\ |v_c|\le1}|F_{UT(v)}(z)-F_{\bar v U}(z)|\le C_{a,b}N^2e^{-c'L}.            \tag{3}
\]
Determinant denominators are nonzero throughout this product domain, by strict radial buffer independent of v. All functions are analytic inside and continuous on the closed polydisk (indeed a neighborhood for each finite N). No complex concentration or total-variation estimate on ungrouped paths was used.

## 3. Multivariate Cauchy converts exponential flatness into signed TV

The tight-frame determinant identity through $J$ rewrites $F_{UT(v)}$ on frame labels as the standard complete directed graph ratio with each outgoing edge from x multiplied by $v_{c(x)}$. Thus each graph of total physical edge degree m has exactly the homogeneous monomial $v^{\mathbf n}$, where $\mathbf n$ is its whole color visit profile. This agrees with ordinary homogeneity of determinant-ratio power series in the matrix entries. At every finite degree, only finitely many graphs occur; no unrestricted microscopic absolute expansion is assumed. The scalar ratio is $F_U(\bar v z)$, whose degree m profile coefficients are exactly $f_m q^{-m} m!/\prod n_c!$. Cauchy's coefficient bound in all q+1 variables on their unit circles applied to (3) gives error at most $C N^2e^{-c'L}$ for each m and profile, with no dimension-dependent Cauchy factor. The number of all profiles with $m\le P=\lfloor BN\rfloor$ equals $\binom{P+q}{q}\le(e(P+q)/q)^q$. Since $q\asymp N^{1-\delta}$ and $q\log N=o(L)$ by $\delta>1/2$, the product of this count and the uniform coefficient error is at most $e^{-c''L}$ for large N. This proves (1), including arbitrary bounded profile-dependent tests and summation over the full fixed physical band. No replacement of approximate factors inside unbounded signed variation is made: the difference of the actual grouped coefficient arrays is itself absolutely summed and bounded.

## 4. Joint probes and macro colors

For any fixed finite number s of ratio factors, give each factor an independent analytic clock variable $z_j$ in the unit disk, and different fixed positive radial buffers if desired. Shift phases are harmless constant unit factors in those variables. For conjugate shores, use the analytically conjugated coefficients via $\overline{F_{UT(\bar v)}(\bar z)}$, which is a holomorphic polynomial/rational function in $(v,z)$ with conjugated fixed matrices, bounded by the same estimate; only after coefficient extraction substitute the actual conjugate variables at the common origin. A shared array v yields the scalar comparator with pooled factor $\bar v^{\sum_j m_j}$, hence one multinomial on the **union occupancy across shores with multiplicities**. Separate arrays $v^{(j)}$ give a product of multinomials, one per factor. Telescoping difference of products of the bounded ratios extends (3), with constants depending on the fixed s; multivariate Cauchy per degree vector then gives the same exponential TV bound. The number of joint clock-degree choices through each BN is polynomial in N (fixed s), and at most s independent profile arrays cost $\exp[O(sq\log N)]=\exp[o(L)]$. Restricting to any subset of clock-degree vectors or selecting matched Laurent coefficients at the common origin cannot increase this total error. This gives signed TV for joint products, not a claim of independent spectral probes.

For the macro renewal polynomial $f_r(w)=r^{-1}\sum_{l=r}^{2r-1}w^l$ of the preceding theorem, define
\[
 \mathcal M(z,y,v)=\det(I-y f_r(CzU)T(v))/\det(I-y f_r(AzU)T(v)),\qquad |y|\le1,
\]
where y records macro count and z the true physical degree. All denominators strictly contract with gap at least $1-C^r\asymp r/N$ for $r\to\infty$, $r=o(\log\log N)$; uniform log difference from the scalar replacement $T(v)\mapsto\bar v I$ is $O(N^2e^{-c'L}/r)$, because the factors $y f_r$ have norm at most one. For each fixed y,v the determinant as a polynomial in w has degree at most $(2r-1)N$ and no root in $|w|<1$ since $\|f_r(wU)\|\le |w|^r<1$. Its radial ratio is therefore bounded by $e^{2ar}$ using the same scalar root factors; this bound and log difference give $e^{O(r)}N^2e^{-c'L}/r$ uniformly on the full product polydisk. At any finite physical degree p and macro count m, the coefficient is homogeneous in v of degree m, since each factor $y f_r$ produces one actual macro edge. The scalar comparator coefficient is exactly $\mathcal M_{p,m}\bar v^m$. Cauchy in z, y and every color variable now gives full signed TV relative to the multinomial of macro visit number m, summed over all $p\le BN$ and $m\le p/r$. Extra polynomial counts and $e^{O(r)}$ remain negligible relative to $e^{-c'L}$. Products of macro probes follow the same fixed-s argument. In particular arbitrary profile masks can be combined with any prescribed clock or macro count restriction without paying a new signed total variation assumption. Restrictions on the *fine-label graph* beyond these grouped observables are not automatically allowed.

## 5. Genuine sensitivity and remaining limitation

Because the result controls each actual signed profile coefficient, it compares any profile event to its exact classical multinomial probability times the uncolored coefficient, not merely its Laplace moments. Such events include all visits concentrated on one color, all colors within specified occupancy tolerances, or arbitrary subsets of profiles with wildly discontinuous boundaries. A simple giant support can have all its distinct fine labels in one color, and a different simple support can distribute them evenly, so the profile statistic genuinely distinguishes them. However (1) compares the signed sum over all complete graph coefficients grouped into these profiles. In particular one cannot remove the fine-simple or any other graph subfamily from the grouping and retain the same estimate without proving an additional weighted restriction. The multinomial total itself depends on the unknown $f_m$. This result exploits an exact fine periodic alias and the resulting exponentially small quantization of nonzero dual color characters; it is independent of the native long dynamical phases. A stronger physical conclusion needs a dynamical coloring or other selection that detects actual primitive interference without losing the exponential flatness or introducing uncontrolled signed regroupings.
