# All native rails: third ordered Taylor coefficient at \(N=41^{34}\)

**Claim:** BGS-TRACE-1007.
## Statement and scope

Set
\[
p=41,\qquad N=p^{34},\qquad R=p^{33},\qquad
\beta=N\,10^{-80},\qquad
k=\left\lfloor(42000\beta^2)^{-1}\right\rfloor,\qquad m=5k.
\]
In particular \(m=25492853897873143394576969197433324306070761515\). Let \(A=A_N\) be the actual centered raw kick, \(M=M_N\) the zero-character bare propagator, and \(A_j=M^jAM^{-j}\). The coupling variable in the following functions is \(s\); the integer \(m\) above is held fixed when extracting coefficients:
\[
K_m(s)=\prod_{j=0}^{m-1}e^{isA_j},\qquad
B_m=\sum_{j=0}^{m-1}A_j,\qquad
\mathcal E_m(s)=K_m(s)-e^{isB_m}.
\]
The product has increasing \(j\) **from left to right**, so \(K_m(s)=(e^{isA}M)^m M^{-m}\). Write
\[
\operatorname{tr}_N=N^{-1}\operatorname{Tr},\qquad
\|C\|_r=(\operatorname{tr}_N|C|^r)^{1/r},\qquad
H_3=\sum_{0\le i<j<\ell<m} A_i A_j A_\ell .
\]
Here \(\|C\|_\infty\) is the operator norm. The exact ordered distinct-date sum and the full cubic coefficient satisfy
\[
\boxed{\quad \frac{\|H_3\|_2}{N}<1.26\cdot10^{25},\qquad
\frac{\|[s^3]\mathcal E_m\|_2}{N}<1.27\cdot10^{25}.\quad} \tag{1}
\]
The modular Weyls are orthonormal for the normalized Hilbert--Schmidt inner product. Thus \(\|C\|_2/N\) is the root mean square of the *signed* Weyl coefficients over all \(N^2\) output cells, including zero cells. It is not the unnormalized Hilbert--Schmidt norm. Both inequalities retain all 32 actual raw rails, both signs, and the original cutoff in chronological dates. The second includes every repeated date and the unordered reference cube. The resulting upper bound for \(\beta^3\|[s^3]\mathcal E_m\|_2\) is about \(2.76\cdot10^4\), so this is not a small physical truncation bound. No complete sixth-order coefficient, all-orders remainder, signed terminal statistic, or large-\(N\) limit is asserted.

The proof below uses the [Cartan interval estimate](physical_native_41_n34_all_raw_cubic_cartan_schur.md), proved in a companion to this annex. The finite inequalities can be replayed independently with the [exact verifier](../../computations/verification/replay_native_n34_all_raw_cubic.mjs) and its [reference stdout](../../evidence/research/native_n34_taylor_sectors/cubic_expected.txt).

## 1. Literal operator and covariance

All site and Weyl coordinates are modulo \(N\). Put \(e_N(x)=\exp(2\pi i x/N)\), with fractions in Weyl arguments interpreted by modular inversion. In shift--modulation order \((u,v)\),
\[
(D_{(u,v)} f)(x)= e_N\big(v(x+u/2)\big) f(x+u),\qquad
M_{xy}=N^{-1/2}e_N\big(-(3x^2-2xy+3y^2)/8\big),\qquad
S=\begin{pmatrix}3&4\\2&3\end{pmatrix}.
\]
The Weyl multiplication phase is \(e_N((uv'-vu')/2)\). The quadratic kernel satisfies \(MD_aM^*=D_{Sa}\) exactly: writing \((u',v')=S(u,v)\), the phase of either \((MD_{(u,v)})_{xz}\) or \((D_{(u',v')}M)_{xz}\) differs from that of \(M_{xz}\) by
\[
 -ux/4+(3u/4+v)z-u(3u+4v)/8 .
\] The physical propagator is \(e^{i\beta A}M\), without a change of quantization or of kick.

To specify the kick directly, let \(R_0(v)\) at \(|v|=0,1,6,7,8\) equal \(4,2,-1,-2,-1\), respectively, and be zero otherwise. For \(u=-1,0,1\), \(|v|\le9\), let \(c_{u,v}\) be the following Gaussian integer divided by \(4000\):
\[
\begin{cases}
 -3R_0(v)-4iuR_0(v),&u\ne0,\\
 2000\,\mathbf1_{|v|=7}+100R_0(v)-400\,\mathbf1_{v=0}
     +5i(R_0(v+1)-R_0(v-1)),&u=0.
\end{cases} \tag{2}
\]
Omit the zero coefficients. Then \(A=\sum c_{u,v}D_{(u,v)}\), with 32 nonzero terms, no constant term, and \(c_{-u,-v}=\overline{c_{u,v}}\). These are the modular-Weyl coefficients, not coefficients of the ordinary midpoint symbol. The definitions and the raw table agree with [FM-001](fixed_model_symmetry_theorem.md#1-the-unchanged-quantum-operator-and-the-physical-symbol) and [the native coupling curvature, §§1 and 6](physical_native_bare_canonical_curvature.md#1-exact-differentiation-and-insertion-phase); there the curvature note also uses transposed frequency order \((v,u)\). See [ordered powers](frozen_spectral_flow_controls.md#powers-are-ordered-products-of-conjugated-kicks) for the exact interaction-picture identity.

Take the compatible root \(r=\sqrt2\equiv17\pmod p\) and put \(\lambda=3+2r\), \(\rho=\lambda^5\). The symplectic split
\[
(u,v)\longmapsto (a,b)=\bigl(u+rv,-(u-rv)/(2r)\bigr)
\]
sends \(S\) to \(\operatorname{diag}(\lambda,\lambda^{-1})\). Every coordinate of every split raw label is a unit. The raw integer norms \(q=u^2-2v^2\) are
\[
-127,-97,-71,-1,1,-162,-128,-98,-72,-50,-8,-2,
\]
with respective residues \(37,26,11,40,1,2,36,25,10,32,33,39\) modulo \(p\). In split coordinates the product is \(\kappa=ab=-q/(2r)\). We use \(q\) for the integer norm and \(\kappa\) for the split-coordinate product. The reduction of \(\lambda\) has exact order five and \(\rho-1=2p\bmod p^2\), so the period for a unit at precision \(p^j\) is \(T_j=5p^{j-1}\), by binomial lifting (also [bare orbit periods](physical_native_41power_two_clock_weights.md#primitive-labels-and-exact-last-mark-saving)). In particular \(m<T_{33}-1\).

The equal-norm raw labels have disjoint orbits modulo \(p\) except for the exact forward aliases
\[
S(1,-1)=(-1,-1),\qquad S(-1,1)=(1,1)
\]
and their inverses. This finite check requires only (2) and the five reductions of \(S^j\) acting on each raw label, and is included in the verifier. On an interval of length below \(T_{33}-1\), these are also the only nontrivial exact time aliases. Opposite-label questions reduce to this check because the raw support is invariant under negation. In a product of two opposite modular Weyls the phase is \(1\), and every other Weyl trace is zero. Only equal dates and these adjacent-date aliases contribute to \(\operatorname{tr}_N(A_i A_j)\). The two adjacent-date products are conjugate, with numerators \(-28\pm96i\) over \(4000^2\), and the equal-date squared masses sum to \(6603300/4000^2\). This is also the covariance used in [native matching facts](physical_native_41_n33_T22_pairable_reduction.md#native-matching-facts).

For each nonempty contiguous interval \(I\subseteq\{0,\ldots,m-1\}\), let
\[
B_I=\sum_{i\in I}A_i,\qquad P_I=\sum_{\substack{i<j\\i,j\in I}}A_i A_j,\qquad
P_I^0=P_I-\operatorname{tr}_N(P_I)1.
\]
It follows that
\[
\operatorname{tr}_N(P_I)=-\frac{56}{4000^2}(|I|-1),\qquad
\|B_I\|_2<0.643\sqrt{|I|},\qquad
\|A\|_\infty\le\sum_{u,v}|c_{u,v}|<1.151. \tag{3}
\]
For the middle bound, the equal-date contribution is proportional to \(|I|\), and the nonzero off-diagonal covariance in the squared norm sums to \(2\operatorname{tr}_N(P_I)\), which is nonpositive.

## 2. Weighted nonscalar pair estimate

Fix an interval \(I\) of length \(l\) and put \(M_I=\lceil l/5\rceil\le k\). Split each raw list by its **literal** physical date residue modulo five. Within one such list any first split coordinate is \(a\rho^j\) for consecutive principal indices \(j\), with at most \(M_I\) entries; its second coordinate is \(\kappa/(a\rho^j)\). Fix two such lists, with split products \(\kappa_1,\kappa_2\). If the two first coordinates are \(x,y\), an output \((s,t)\) is
\[
s=x+y,\qquad t=\kappa_1/x+\kappa_2/y.
\]
An alternative first coordinate \(z\), with second factor's first coordinate \(s-z\), must satisfy
\[
t z^2+(\kappa_2-\kappa_1-ts)z+\kappa_1 s=0. \tag{4}
\]
Only matches inside the same two fixed lists are counted. The squared coefficient count (the collision energy) of the positive ordered support convolution is the sum, over actual initial pairs, of the number of matches with the same full output. Below the literal output \((0,0)\) is excluded.

**Noncollinear coarse input labels.** The derivative of (4) at \(x\) is \(x\kappa_2/y-y\kappa_1/x\), the determinant of the two split labels. It is a unit. There is at most one root in the prescribed first residue at full precision by Hensel, and \(s-z\) fixes the second list entry. Thus the energy is at most \(M_I^2\).

**Collinear labels with nonzero coarse output.** In this case both \(s\) and \(t\) are units. Since \(t\) is a unit and (4) has the root \(x\), it factors over \(\mathbb Z/N\mathbb Z\) with a second root. Put \(g=v_p(t(2x-s)+\kappa_2-\kappa_1)\) with truncated valuation at \(34\), and \(u_*=\min(g,17)\). Any root is in one of at most two classes modulo \(p^{34-u_*}\): when \(g<17\), the two roots differ to valuation \(g\) and a solution must supply valuation at least \(34-g\) in one factor; when \(g\ge17\), it must reduce to the common class modulo \(p^{17}\). Each class captures at most \(1+M_Ip^{u_*}/R\) first-list entries. For fixed \(x\), \(g\ge j\) is equivalent to \(\kappa_2x^2-\kappa_1y^2=0\bmod p^j\), with at most one simple root in the specified second residue. Thus its frequency along the second list is at most \(1+M_I/p^{j-1}\). The identity \(p^{u_*}=1+\sum_{j=1}^{17}(p^j-p^{j-1})\mathbf1_{g\ge j}\) bounds the energy by
\[
2M_I^2\left[1+\frac{681M_I+p^{17}}{R}\right]
     <1.422^2 M_I^2 . \tag{5}
\]
The constant \(681=1+40\cdot17\) includes all increments.

**Zero coarse output, not necessarily literal zero.** Here the two specified residues are opposite, and \(\kappa_1=\kappa_2=\kappa\), because the integer norm residues are distinct. Precisely one second-list clock location is the exact opposite of any first-list date; the equality is an alias of physical delay \(0\) or \(\pm1\), and the location is inside the allowed second index interval or at most one principal-index unit outside it. This follows by matching its residue and applying the full integer aliases in §1; there is no wrap on the interval used here. If \(s=0\) exactly then \(t=0\) exactly; that literal scalar output has been excluded. For \(s\ne0\), \(t=\kappa s/(xy)\), and (4) is a unit times \(s(z-x)(z-y)=0\bmod N\). The factor \(x-y\) is a unit, and only the \(x\) branch is in the first prescribed residue. With \(v_*=v_p(s)\) this gives at most \(1+M_Ip^{v_*}/R\) matches. Condition \(v_*\ge j\) means that the second principal index differs from its exact opposite location by a nonzero multiple of \(p^{j-1}\). The distance is at most \(M_I+1\), so for any \(x\) there are at most \(2(M_I+1)/p^{j-1}\) such choices. The increment sum through \(j=33\) bounds the energy by
\[
M_I^2\left[1+\frac{M_I+2640(M_I+1)}{R}\right]
   <1.001^2 M_I^2,\qquad 2640=2\cdot40\cdot33. \tag{6}
\]
In particular this argument does **not** discard all labels in the zero coarse class; the positive cap is for its nonscalar outputs.

For each coarse residue \(a\in\mathbb F_p^2\), allocate to it the sum \(c_a^+\) of upper bounds for the absolute masses of every raw/date-residue label reducing to \(a\). More explicitly, for a Gaussian integer \(z\) in (2), its mass upper is \(\lceil 10^6|z|\rceil/(4000\cdot10^6)\); add that mass once for each of the five reductions of \(S^j(u,v)\). The use of raw rather than split residues here does not affect dependence or addition, since the split is invertible. Define the coarse weighted convolution
\[
L_d=\sum_{a+b=d} c_a^+c_b^+\,
\begin{cases}
1.001,&d=0,\\
1.422,&d\ne0,\ \det(a,b)=0,\\
1,&\det(a,b)\ne0.
\end{cases} \tag{7}
\]
Triangle within each output residue and orthogonality across residues give at most \(M_I(\sum_d L_d^2)^{1/2}\) for the normalized Hilbert--Schmidt norm of the positive ordered pair coefficient vector with only its literal scalar deleted. Indeed (5)--(6) and the noncollinear bound give exactly the three factors at the \(\ell^2\) level. The verifier checks \(\sum_d L_d^2/25<0.784^2\) strictly.

At every output, the modulus of the **chronological** coefficient of \(P_I\) is at most half the positive ordered distinct-date sum: reversing the two full raw/date inputs preserves their weight and Weyl label, regardless of the changed Weyl phase. For an upper bound we may add equal-date inputs to the full ordered sum afterwards. The same coefficientwise bound holds with the literal scalar deleted. Using \(5M_I\le l+4\) gives
\[
\|P_I^0\|_2\le0.392(l+4),\qquad
\big\|B_I^2-\operatorname{tr}_N(B_I^2)1\big\|_2\le0.784(l+4). \tag{8}
\]
The second statement uses the full ordered support convolution, with no factor \(1/2\). For the full \(m\), the nonscalar part and the actual scalar part of \(B_m^2\) are orthogonal; (3) and (8) therefore prove
\[
\|B_m\|_4^2=\|B_m^2\|_2
 \le \sqrt{\,[0.784(m+4)]^2+[0.643^2m]^2\,}<0.89m. \tag{9}
\]
An upper bound for an absolute scalar pair convolution is neither needed nor substituted for the exact scalar term.

## 3. Chronological assembly with the interval length ledger

The [Cartan interval estimate](physical_native_41_n34_all_raw_cubic_cartan_schur.md) gives a single explicit rational \(A_*<1.785\cdot10^{32}\), applicable to every actual subinterval of the selected clock. Combining it with (3),
\[
\|B_I\|_\infty\le\min(A_*,1.151|I|). \tag{10}
\]
This covers the opposite and mixed rail blocks without assuming that a primitive--primitive factor is always present.

Take the balanced binary tree on the date interval, cutting each nonsingleton into two consecutive blocks \(L,R\) of lengths differing by at most one. A triple is charged at the first split that separates its dates, with its first two dates in \(L\) or last two dates in \(R\). In the original order this is the exact identity
\[
H_3=\sum_{\mathrm{internal\ }J=L\sqcup R}(P_L B_R+B_L P_R). \tag{11}
\]
There is no resampling of dates or change of phase. The maximum child depth is \(155\). At child depth \(d\), both child lengths are at most \(\lceil m/2^d\rceil\), and the parent lengths across that level sum to at most \(m\). Use (8) on the paired factors and (10) on the linear factors. For the length terms of (8), pay \(A_*\) on levels \(1\) through \(47\), and at most \(1.151(m/2^d+1)\) on levels \(48\) through \(155\). The latter geometric/ceiling sum is at most \(1.151(m/2^{47}+108)\). For the separate \(+4\) in each paired bound, the sum of the two linear lengths equals the parent length; using the length part of (10) costs at most \(4\cdot155\cdot1.151m\). The total nonscalar contribution is bounded by
\[
0.392m\left[47A_*+\frac{1.151m}{2^{47}}+728\cdot1.151\right]. \tag{12}
\]
The dyadic estimate uses the sum of true parent lengths, not a triangle sum over putatively independent pair rectangles.

For the peeled scalar in (11), (3) gives the upper bound
\((56/4000^2)\,0.643\sum(l\sqrt r+r\sqrt l)\), where \(l,r\) here are the child lengths. The balanced tree satisfies \(\sum(l\sqrt r+r\sqrt l)\le4m^{3/2}\): at a node of size \(j\) the cost is at most \(j^{3/2}/\sqrt2\) by Cauchy--Schwarz, and the sum of the two child \(3/2\) powers is at most \(\sqrt{2/3}\,j^{3/2}\) since each child has size at most \(2j/3\). A direct induction using \(1/\sqrt2+4\sqrt{2/3}<4\) proves the stated bound. Thus
\[
\|H_3\|_2\le
0.392m\left[47A_*+\frac{1.151m}{2^{47}}+728\cdot1.151\right]
    +4\frac{56}{4000^2}\,0.643\,m^{3/2}. \tag{13}
\]

Finally, extracting the exact coefficient gives
\[
[s^3]\mathcal E_m(s)=-i\left(
H_3+\tfrac12\sum_{i<j}(A_i^2 A_j+A_i A_j^2)
+\tfrac16\sum_i A_i^3-\tfrac16 B_m^3\right). \tag{14}
\]
The common \(-i\) multiplies the whole difference. Fixing the squared date in the double sum leaves one actual contiguous linear interval at either side. By (3) and the operator/normalized-Hilbert--Schmidt product inequality the entire half-weighted double sum has norm at most \(1.151^2\cdot0.643m^{3/2}\). The one-date term costs at most \(1.151^3m/6\). By (9)--(10), \(\|B_m^3/6\|_2<(0.89/6)A_*m\). Substituting these into (13)--(14) proves (1); the verifier uses the rational majorant \(m(\lfloor\sqrt m\rfloor+1)\) wherever \(m^{3/2}\) occurs. No comparison of powers at a different coupling is used in this argument.

## Reproduction

From the repository root, run:

    node computations/verification/replay_native_n34_all_raw_cubic.mjs
    node computations/verification/replay_native_n34_all_raw_cubic.mjs | diff -u evidence/research/native_n34_taylor_sectors/cubic_expected.txt -

The verifier derives the integer clock, raw masses, exact aliases, Cartan tags, single-residue Schur terms, weighted collision convolution, and both final rational caps. Every decision is an integer/rational comparison; printed decimal digits are deterministic downward truncations of the exact *upper-bound expressions*. Strict displayed theorem bounds are checked before printing. The analytic interval and root-count arguments are in the two proofs, not replaced by a simulation or a statistical fit.
