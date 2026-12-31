# Full signed directed color-transition profile law and exact color-matrix comparator

Use the exponentially near-tight periodic tower color projectors of the preceding full profile theorem, with N=41^n, $d=41^{\lfloor(1-\delta)n/2\rfloor}$, $q=d^2$, $L=N/q\asymp N^\delta$, now choosing $2/3<\delta<1$. The physical tight-frame map is $J:H\to H_f$, $J^*J=I$, and the hard color projections $P_a$ resolve $H_f$ orthogonally with $B_a=J^*P_aJ$, $\|q B_a-I\|\le Ce^{-cL}$. Define $K=JUJ^*$ for the exact actual physical U. This result is independent of the long-time native phase law and applies to any unitary U in the frame.

For arbitrary complex $q\times q$ color weights $V=(v_{ab})$, where b is the outgoing/source color and a the incoming/destination color, let
\[
 K_V=\sum_{a,b}v_{ab}P_aK P_b.
\]
For $|v_{ab}|\le1$ compare the full physical ratio of $K_V$ with the ratio of the explicit color-physical Kronecker comparator $(V/q)\otimes U$ on dimension qN. At each finite graph degree m, the weighted complete graph coefficient carries the exact monomial $\prod_{ab}v_{ab}^{n_{ab}}$, where $n_{ab}$ counts all directed edge transitions b→a, over all graph components and repeated visits. Write $T_{m,\mathbf n}$ and $T^{\rm sc}_{m,\mathbf n}$ for these grouped coefficient arrays in the two ratios respectively. **Theorem:** for every fixed B>0,
\[
 \sum_{m\le BN}\sum_{|\mathbf n|=m}
 |T_{m,\mathbf n}-T^{\rm sc}_{m,\mathbf n}|\le e^{-c_{a,b,B,\delta} L}.                   \tag{1}
\]
This is a full signed TV bound over all directed color transition profiles, which include balanced directed-flow constraints and cycle topology beyond visit occupancies. The comparator depends on the actual physical traces through the exact generating log
\[
 \log F_{(V/q)\otimes U}(z)=\sum_{j\ge1}\frac{A^j-C^j}{j}z^j\operatorname{Tr}(U^j)\operatorname{Tr}((V/q)^j).         \tag{2}
\]
At all v equal to one, $V/q$ has rank one and eigenvalue one, and (2) reduces exactly to the original physical ratio. Thus (1) compares the signed transition array to an explicit color-cycle law involving the actual unknown scalar trace coefficients; it does not evaluate these traces or identify the transition profiles with literal W6 primitive actions.

## 1. Exact reduced color-physical block factorization

Define $S:H_f\to\bigoplus_{b=1}^q H$ by $(Sf)_b=J^*P_bf$ and $R:\bigoplus_b H\to H_f$ by $Rh=\sum_a P_a J U\sum_b v_{ab}h_b$. Then $RS=K_V$. The blocks of $G=SR$ on the direct sum physical space are
\[
 G_{ab}=v_{ab}B_a U,qquad G=D\,G_0,\qquad D=\operatorname{diag}(qB_a),\quad G_0=(V/q)\otimes U .              \tag{3}
\]
Sylvester's determinant equality gives $\det(I-wK_V)=\det(I-wG)$ exactly, including all zero eigenvalues and multiplicities, with no phase approximation. On the full $q^2$-dimensional color polydisk, both maximum row and column absolute sums of V are at most q; hence $\|V/q\|\le1$ by the matrix Schur bound. Since $\|D-I\|\le Ce^{-cL}$, we obtain
\[
 \|G-G_0\|\le Ce^{-cL},\qquad \|G\|\le1+Ce^{-cL}
\]
uniformly for arbitrary complex weights. The straight interpolation $G_s=G_0+s(G-G_0)$ obeys the same bound. In particular with $C=e^{-(b-a)/N}$ the resolvent of $I-rzG_s$ for r=A,C and $|z|\le1$ has norm at most $C_{a,b}N$ for large N: the exponentially small excess over 1 is smaller than the positive physical radial buffer. All determinants are nonzero and the log branches at z=0 exist.

## 2. Full polydisk comparison and signed TV

Jacobi differentiation along s and the dimension qN give a uniform bound $C_{a,b} qN^2e^{-cL}$ on the difference of each radial log determinant from its comparator. The physical ratio on the rank-qN reduction has uniform modulus at most $e^{aq}$ for every interpolation G_s: every eigenvalue satisfies $C|\lambda|<1$, and the scalar ratio factor is bounded by $\sqrt{C/A}$ exactly as in the one-ratio theorem. Therefore
\[
 \sup_{|z|,|v_{ab}|\le1}|F_{K_V}(z)-F_{G_0}(z)|\le C q N^2 e^{aq-cL}.                \tag{4}
\]
The matrix log Taylor expansion at z=0 gives (2) by Kronecker multiplicativity of traces, and extends throughout the analytic disk. The complete graph determinant-ratio expansion of the left side of (4) has exactly the edgewise color multiplier monomial: both numerator and denominator use the very same $K_V$, hence every occurrence of each specific directed edge contributes its own factor independently of the decomposition into oriented cycles. The comparator coefficients are defined by the exact ordinary determinant ratio on qN, or equivalently its log (2). Both are homogeneous in all v at each physical degree m. Cauchy's coefficient bound in z and each of the q² variables therefore applies directly to the difference (4). The number of all profiles with m≤P=\lfloor BN\rfloor$ equals $\binom{P+q^2}{q^2}\le(e(P+q^2)/q^2)^{q^2}$; its logarithm is $O(q^2\log N)=o(L)$ under $\delta>2/3$. Also $a q=o(L)$ and polynomial prefactors are negligible. Summing the absolute grouped coefficient differences gives (1).

Directed profile arrays necessarily satisfy $\sum_a n_{ab}=\sum_a n_{ba}$ for each b by balance of any closed-history collection. The comparator (2) has the same exact balance constraints, since $\operatorname{Tr}(V^j)$ sums closed color walks. The profile distinguishes, for example, the same count of visits arranged as many self-transitions versus a directed cyclic tour through different colors. Arbitrary bounded tests on these full profiles are allowed by (1). Deleting a separate fine-label graph subfamily before grouping is not automatically allowed.

## 3. Macro degree, joint probes, and exact temporal color routing

Replace U in the blocks (3) by $y f_r(wU)$ to record macro count y and physical degree z, with $|y|\le1$, $w=Az$ or $Cz$. The exact color-physical factors are still $G(w,y)=D((V/q)\otimes y f_r(wU))$ and its comparator without D. There is a gap at least $1-C^r-O(e^{-cL})\asymp r/N$ and the same log estimate $O(qN^2e^{-cL}/r)$. The ratio of their determinant polynomials in w has modulus at most $e^{a(2r-1)q}$ by its at most $(2r-1)qN$ roots and absence of zeros on $|w|\le e^{-(b-a)/(2N)}$ for large N (strict contraction there). Its comparator log is
\[
 -\sum_{m\ge1}\frac{y^m}{m}\operatorname{Tr}((V/q)^m)\operatorname{Tr}\{f_r(CzU)^m-f_r(AzU)^m\}.
\]
At each finite physical degree p and macro count m the transition profile degree is m. Cauchy in both clocks and all v variables gives (1) for their joint coefficients through physical P, since the extra polynomial count and $e^{O(rq)}$ are still $e^{o(L)}$ for the stated slow r. Joint shifted products of a fixed number of ratios, including analytically conjugated shores, extend by product telescoping as before; shared V records pooled directed transitions, with a choice of swapping its indices on the conjugate analytic shore if the desired convention reverses all edge directions, and separate V arrays retain separate profiles. The comparator in every case is the corresponding product of explicit determinant ratios; no statistical independence of physical spectral probes is inferred.

For some special stronger masks the same direct factorization is useful beyond the unit-entry polydisk: if $\|V/q\|\le1$ (even with entries of size q), (3) and (4) remain true as pointwise analytic ratio comparisons. For example take $V/q$ a permutation matrix consisting of one q-cycle. Then the scalar comparator is exactly $\det(I-(Cz)^q U^q)/\det(I-(Az)^q U^q)$, because the q roots of unity of that color permutation collapse the product over color eigenvalues. The physical marked graph histories must follow that chosen cyclic color calendar, so this is a true temporal-color routing comparison. It is not a coefficient-TV extension to arbitrary entry-q masks: the Cauchy profile count proof used the unit-entry domain, and multiplying its error by arbitrary large profile weights would not be justified. Nor does temporal decimation evaluate $\operatorname{Tr}U^q$ or its microscopic statistics.

## 4. Native analytic soft colors as an augmented tight frame

Let $a_c(x/N)$ be the positive soft color partition of the companion analytic dynamical theorem, using a fixed actual analytic iterate $\Phi=F^t$ and Q=s² colors satisfying $\|Q B_c-I\|\le e^{-c_\Phi L}$ there. Define the enlarged tight frame by rows $J'_{(x,c)}=\sqrt{a_c(x/N)} J_x$. Its exact normalization is $J'^*J'=I$. Projection onto labels with color c is now an ordinary orthogonal coordinate projection in this enlarged frame; $J'^*P_cJ'=\sum_x a_c(x/N)E_x=B_c$. Thus the entire block proof applies verbatim with Q in place of q (choose the same $\delta>2/3$, or any Q satisfying $Q^2\log N=o(L)$). A visit at x carries one shared color c on its adjacent outgoing and incoming transitions; summing the unmarked augmented label identity over c restores the actual original physical U exactly. This is not the different Schur multiplier with independently selected source and destination soft colors on each edge. Consequently full directed transition-profile TV can be obtained for actual fixed analytic dynamical warps, not just static periodic hard residues. It remains at finer-than-Planck color scale and does not by itself identify or evaluate long physical primitive orbit interference.
