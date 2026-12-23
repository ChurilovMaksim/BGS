# Actual two-kick word: all 784 fold/cusp charts and nuclear charge gain

**BGS-TRACE-1035.**

For the literal two-kick block, \(K=e^{iN\tau A_N}\), \(U=KM\), \(N=41^n\), \(\tau=10^{-80}\). Define the unweighted actual two-kick echo \(E_2=U^2M^{-2}=K(MKM^*)\). Write \(E_2=\sum_v k^{(2)}_v W_v\) in the original normalized orthonormal ordinary midpoint Weyl basis, \(p^{(2)}_v=|k^{(2)}_v|^2\), and \(B_2=\sum_v p^{(2)}_v k^{(2)}_v W_vM^2\). The conclusion is
\[
  \|B_2\|_{1,N}=O_\tau(N^{-2}\log^2(2N)),\qquad
  \sum_v(p^{(2)}_v)^2\le\|B_2\|_{1,N}.
\]
Thus the anomalous \(N^{-3/2}\) (and oscillatory normalized) one-kick purity does not persist in the actual first consecutive noncommuting two-kick block. It is not a trace-energy bound for the unmarked actual \(U^{2m}\). This removes the analytic charge bottleneck if the independent combinatorial signed sewing and clock smoothing can be rederived using \(E_2,M^2\) as elementary letters.

## 1. Exact mixed action for the two-kick block

Exact metaplectic covariance in the ordinary midpoint convention gives \(M A_N M^*=\operatorname{Op}_N(g\circ S)\), where \(S=(\begin{smallmatrix}3&4\\2&3\end{smallmatrix})\). Its parity preserves the ordinary convention. For \(E_2\), first run the generator \(g\circ S\) and then \(g\), for the same time \(\tau\) each. The finite mixed plane-wave phase \(S_2\) in radians and the amplitude are governed by the ordinary mixed Hamilton–Jacobi transport during these two stages; the second stage starts with the first stage's phase and amplitude, not with zero phase.

Quantitative justification: the two symbols have modulus below 10 on the fixed complex product strip .004 in q,p, by the original finite support \(|k|+|\ell|\le9\), total coefficient mass below two, and \(\|S\|_\infty\le7\). On .003, Cauchy gives first derivatives at most \(10^4\) and second at most \(2\cdot10^7\). The complex characteristics over two intervals of length \(\tau\) stay inside this strip for starts in .0025. The q projection at fixed input p has derivative \(1+O(10^9\tau)\) by the variational equation and can be inverted inside .002; its graph derivatives give \(\|\partial_q S_t\|,\|\partial_p S_t\|\le10^5\tau\) throughout both stages, by integrating the bounded classical velocity. The flow graph determines these derivatives exactly, since input p and output q are the mixed independent variables. In each stage with generator h the PDE reads \(\partial_tS_t=h(q,p+\partial_q S_t/(2\pi))\), whose right hand side is within \(2\cdot10^8\tau\) of \(h(q,p)\) on .002. Consequently \(\|S_2-\tau(g+g\circ S)\|_{.002}\le10^{10}\tau^2\). The finite WKB remainder follows just as for one kick: in each finite Weyl shift Taylor expand the phase through its quadratic lattice term and the amplitude through its linear term, and choose the Hamilton–Jacobi and transport equations to cancel orders \(N\) and one in the generator. The residual is \(O_\tau(N^{-1})\) in the norm of every input plane-wave column. Unitary Duhamel applies on each stage and the first error is propagated by a unitary in the second. Averaging the squared column errors gives the normalized mixed grid \(L^2\) bound \(O_\tau(N^{-1})\). All amplitudes and derivatives are uniformly smooth; the true mixed phase has small \(\nabla S_2\), and centered-grid Fourier aliases are therefore nonstationary as in one kick.

In angular covering coordinates \(u=2\pi q,\ v=2\pi(3q+4p)\pmod{2\pi}\), there are four sheets \(m=0,1,2,3\) over \(0\le u,v<2\pi\). In sheet m set
\[
 P=(v-3u)/4 +m\pi/2-\alpha,\qquad
 P'=(3v-u)/4+3m\pi/2-\alpha,\qquad
 (\cos\alpha,\sin\alpha)=(-3/5,4/5).
\]
The action \(F=S_2/\tau\) is \(F_0+O_{C^4}(10^{-55})\) with
\[
 F_0=V(u)+V(v)+R(u,v),\qquad R=a(u)\cos P+a(v)\cos P',
\]
\[
 a(t)=(1+\cos7t)(1-\cos t)/100,\quad
 V(t)=\tfrac1{10}\cos t-\tfrac1{20}\cos6t+\tfrac9{10}\cos7t-\tfrac1{20}\cos8t
 +\tfrac1{100}\sin t+\tfrac1{200}\sin2t+\tfrac1{400}\sin5t+
 \tfrac1{200}\sin6t-\tfrac1{200}\sin8t-\tfrac1{400}\sin9t.
\]
Indeed an angular coordinate polydisk of radius .002 maps into the original .002 strip. Cauchy to order 4 on the phase-error bound gives at most \(24(500)^4 10^{10}\tau<10^{-55}\). The sheet changes at the square edge preserve the actual torus phase.

## 2. Rank and transverse determinant

Use \(X=F_{uu},\,Y=F_{vv},\,C=F_{uv}\), \(\mathcal J=XY-C^2\). Elementary Fourier absolute sums give
\[
 |V''+44.1\cos7t|<5.9,\quad |V'''-308.7\sin7t|<42.4,
\]
\[
 \|a\|_\infty\le .04,\quad\|a'\|_\infty\le .15,\quad
 \|a''\|_\infty\le1,\quad\|a'''\|_\infty\le7.08,\quad\|a''''\|_\infty\le50.98 .
\]
With the mixed action error included, they yield \(|X-V''(u)|,|Y-V''(v)|<1.3\), \(|C|<.1\), \(|X_u-V'''(u)|,|Y_v-V'''(v)|<10\), \(|C_u|,|C_v|,|X_v|,|Y_u|<.4\), all pure third derivatives \(<362\), all pure fourth derivatives \(<2600\), and all mixed fourth derivatives \(<3\). For example \(|R_{uu}|\le 1+1.5(.15)+(.75^2+.25^2)(.04)=1.25\), \(|R_{uv}|\le2(.25\cdot.15+.1875\cdot.04)=.09\), \(|R_{uuv}|\le .25(1+1.5\cdot.15+.75^2\cdot.04)+.25^2(.15+.75\cdot.04)<.33\), and the other bounds follow by the same four derivatives. If \(|X|\le12\), then \(|\cos7u|\le19.2/44.1<.436\), hence \(|X_u|>220\); similarly \(|Y_v|>220\) if \(|Y|\le12\).

For every simultaneous zero \(X=Y=0\), each angular coordinate lies in the .03 box about one of \(u_i=(2i+1)\pi/14\), \(i=0,\ldots,13\), because \(44.1|\cos7u|\le7.2\). Let \(D_i=308.7(-1)^i\). In each of the 784 boxes (14×14×4) the map \((u,v)\mapsto (u-X/D_i,v-Y/D_j)\) has max-norm Lipschitz constant below .2: use \(|\sin7u-(-1)^i|\le1-\cos(.21)\) and the displayed third derivative bounds. Its center step is below \(7.2/308.7<.024\) and more precisely below .0234; it maps the .03 box strictly into itself. Thus there is exactly one \(X=Y=0\) in each box. The fixed-point residual replay below for \(F_0\) has all \(|X|,|Y|<10^{-9}\) and \(|C|>7.7\cdot10^{-7}\) at trial centers. The actual residual changes by at most \(10^{-55}\); contraction controls the distance to the true root by the residual divided by \(308.7(1-.2)\), less than \(10^{-11}\). The C derivative bound then gives \(|C|>7\cdot10^{-7}\) at all true roots. The mixed Hessian never has rank zero.

At a determinant zero with \(|X|\ge12\), \(|Y|\le .01/12\) and \(|Y_v|>220\). The kernel direction \((-C,X)\) differentiates \(\mathcal J\) nontrivially: \(X\partial_v\mathcal J=X^2Y_v+XYX_v-2XC C_v\), while \(C\partial_u\mathcal J\) is bounded by \(.1(|Y|362+.4|X|+.08)\). Its leading term dominates by a fixed margin. That point is a fold. The case \(|Y|\ge12\) is symmetric. Where both are smaller, \((u,v)\mapsto(X,Y)\) has invertible Jacobian with diagonal modulus \(>220\), offdiagonal \(<.4\). In these coordinates \(|C_X|,|C_Y|<.002\) by the inverse diagonal-dominance bound. If a determinant zero also had zero derivative, then \(Y=2CC_X,\ X=2CC_Y\), giving \(|XY|<.000016C^2\). The identity \(XY=C^2\) would force \(X=Y=C=0\), already excluded. Thus all determinant zeros are transverse.

## 3. Exact cusp count, type and distinct values

A nonfold lies in the small-diagonal region. If \(X=0\) at a determinant zero then \(C=0,\ Y\ne0\), the kernel is horizontal and \(\partial_u\mathcal J=Y X_u\ne0\); similarly if \(Y=0\). Otherwise kernel \(k=(r,1)\) with \(r=-C/X\) is defined, and a nonfold satisfies
\[
 F_{uuu}r^3+3 F_{uuv}r^2+3 F_{uvv}r+F_{vvv}=0 .
\]
The large pure third derivatives and small cross derivatives force \(.8<|r|<1.3\): compare both sides at \(|r|=.8\) and \(1.3\), using monotone dominance beyond the latter. At those sizes the leading term derivative has modulus \(>400\), so the unique real root in this range has sign \(-\operatorname{sgn}(F_{uuu}F_{vvv})\). In particular \(|X|\le.125,\ |Y|\le.13\), and both coordinates lie in the .035 boxes around the same \(u_i,u_j\). Conversely over each whole .035 box define the unique root \(r(u,v)\) in the indicated sign range. Pure third magnitudes remain \(>220\), their signs fixed, and \(|r_u|,|r_v|<15\) by implicit differentiation using the pure fourth and mixed fourth caps. The map
\[
 (u,v)\longmapsto
 (u-(X+C/r)/D_i,\ v-(Y+Cr)/D_j)
\]
has max-norm Lipschitz constant \(<.23\): the original diagonal error costs \(308.7(1-\cos(.245))+42.4+10\), offdiagonal .4, and each derivative of \(C/r\) costs at most \(.4/.8+.1(15)/.8^2<2.85\), while derivatives of \(Cr\) cost less. The center step is \(<.024\), so it maps the .035 box strictly into itself. It has exactly one fixed point, satisfying \(X=-C/r,\ Y=-Cr\), hence the determinant and nonfold identities. There \(C\ne0\) by rank nonvanishing.

At that point solve the first mixed slope for u by the implicit function theorem, and let \(\psi(v)\) be the reduced phase at fixed slope. Its second and third derivatives vanish. With \(k=(r,1)\), exact implicit differentiation gives
\[
 \psi''''=F^{(4)}[k,k,k,k]-3\big(F^{(3)}[(1,0),k,k]\big)^2/X .
\]
Here \(|F^{(3)}[(1,0),k,k]|>220(.8)^2-.8(1.3)-.4>139\); the second term is larger than \(460\,000\), while the absolute fourth derivative term is \(<11\,000\). Thus the reduced fourth derivative does not vanish. Together with transverse determinant this is an ordinary cusp. This proves exactly 784 ordinary cusps of the actual mixed gradient; all other critical points are folds.

Exact outward replay encloses all actual cusp images \((F_u,F_v)\) using a \(10^{-8}\) padding around the trial-value interval. Indeed residual below \(10^{-8}\) implies max-norm root displacement \(<5\cdot10^{-11}\) by the contraction and \(D_i\), and the gradient map row-sum derivative is \(<60\). The replay verifies pairwise separation \(>10^{-4}\), with smallest lower interval separation about \(0.0001209150503037\), attained at \((3,13,0),(1,13,0)\). The actual image map \((S_{2,q},S_{2,p})=2\pi\tau(F_u+3F_v,4F_v)\) preserves a fixed positive margin. All boxes use their explicit sheet enumeration, not complex spurious roots.

## 4. Consequence and limits

The general mixed nuclear theorem (regular, fold and one-cusp joint charts, common repeated cusp partition) now applies globally to the true paired mixed symbol, without any rail exception. Local folds, cusps and Morse charts are finite on compact phase space, and distinct cusp images prevent two cusp charts at a common frequency. The exact normalized mixed WKB coefficient error \(O_\tau(N^{-1})\) is negligible in the cubic charge since local rank-one oscillation already bounds all coefficients by \(O_\tau(N^{-1/2})\). The theorem thus gives normalized nuclear \(O_\tau(N^{-2}\log^2 N)\) for the full weighted insertion \(B_2\); the finite midpoint-to-mixed scalar cancels in \(|k|^2 kW\) in the usual way. The purity inequality follows by normalized Weyl orthogonality:
\(\operatorname{tr}_N(B_2(U^2)^*)=\sum_v |k^{(2)}_v|^4\).
This also holds for every consecutive two-kick block conjugated by \(M^j\), since that conjugation simply permutes Weyl labels up to phases.

On the even clock, spectral bin counts of \(U^2\) obey the same native logarithmic upper bound up to factor two: the inverse image of an arc under \(z\mapsto z^2\) consists of two half-width arcs. For any paired-mark coefficient with the same cutoff/weight hypotheses as the TRACE-1022 interior Hardy bound, \(\|B_2(U^2)^*\|_{1,N}\) and these bin counts give \(O_\tau((\log N)^{-1/2})\) with \(p=2,q=6\). An extra fixed parity \(U\) in an untouched scalar trace only adds phase-modulus-one weights to that spectral measure, so it has the same analytic bin cap provided the associated multilinear weight is in the same class. The conditional scope of that weight requirement is essential. The original one-kick coefficient is not thereby proved to cancel: to use the paired alphabet for existing Boolean expansions one must rederive all collision/collar eligibility, boundary and clock conditions, and other uncharged channels still remain. No long-time unmarked charge or full form-factor limit is asserted.

## Exact fixed-point replay

Use Python 3; no nonstandard libraries. Integer closed intervals of denominator \(10^{24}\) round every product and division outwards; Machin's identity bounds pi by exact alternating-series Fractions. Trigonometric Taylor remainder is covered by one fixed-point unit. The loop proofs above certify the result for the actual phase, not just for the numerical approximant. The exact checks remain active under normal and optimized Python.

[`computations/verification/native_two_kick_cusp_exact.py`](../../computations/verification/native_two_kick_cusp_exact.py) performs the two finite interval replays, with all checks enabled in normal and optimized mode.


## 5. Sharper scalar moments of the paired deck

The same audited stationary-fold and cusp dyads give the following global moment upper bounds without taking operator absolute values before the local phase estimates. Use \(h=N^{-1}\). At a smooth fold scale \(\sigma\ge h^{1/3}\), amplitude is \(O(h\sigma^{-1/2})\); a tile has \(O(N^2\sigma^3)\) grid labels and there are \(O(1/\sigma)\) tangential tiles, hence the \(2r\) moment at this scale is \(O(h^{2r-2}\sigma^{2-r})\). In a cusp annulus of radius \(\rho\ge h^{1/4}\) with subfold scale \(\epsilon\ge(h/\rho^4)^{1/3}\), amplitude is \(O(h\rho^{-1}\epsilon^{-1/2})\), each tile has \(O(N^2\rho^5\epsilon^3)\) grid labels and there are \(O(1/\epsilon)\) tiles. The contribution at these dyads is bounded by
\[
 O_\tau(h^{2r-2}\rho^{5-2r}\epsilon^{2-r}).
\]
The cusp core uses \(\rho=h^{1/4}\), \(\epsilon=1\). Nonstationary tails have arbitrarily high power decay; regular charts contribute \(O(h^{2r-2})\). All stationary preimages are retained and can be combined by the fixed finite-sum convexity inequality, with bounded overlap of cusp and fold dyadic label regions. The \(O(h)\) coefficient \(\ell^2\) error contributes \(O(h^{2r})\).

For \(r=2\), sum cusp radii using the positive factor \(\rho\), and scale counts yield \(O(h^2\log(2N))\) globally. For \(r>2\), the sum in \(\epsilon\) is controlled by its smallest scale and gives \(O(h^{(5r-4)/3}\rho^{(7-2r)/3})\). Summing \(\rho\) yields
\[
 \sum_v(p_v^{(2)})^r
 \ll_{\tau,r}N^{-\min((5r-4)/3,\,(6r-3)/4)}
 \quad(r>2),
\]
with a possible extra \(\log(2N)\) only at \(r=7/2\). Thus in particular \(\gamma_2=O(N^{-2}\log(2N))\), \(p_*^{(2)}=O(N^{-3/2})\) (use the largest cusp-core sup amplitude \(O(N^{-3/4})\)), and \(\|B_2\|_{2,N}=O(N^{-11/6})\) using \(r=3\). These stronger scalar bounds supplement, not replace, the global nuclear proof. In particular no isolated one-mark c≥5 cancellation follows from them.
