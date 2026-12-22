# Sharp affine Hessian rank at a native first-rank-zero six-date point

**Claim:** BGS-TRACE-1010.
This is a finite geometry result for the six-distinct-date sector of the unweighted Taylor coefficient defined in [BGS-TRACE-1008](native_n34_sixth_date_sectors.md), for the original zero-character map of [FM-001](fixed_model_symmetry_theorem.md). It neither estimates that sector's signed subtotal nor changes the time cut or the kick. The [exact witness verifier](../../computations/verification/replay_native_n34_sixth_J0_affine_rank.cjs) and its [reference stdout](../../evidence/research/native_n34_taylor_sectors/J0_affine_rank_expected.txt) are separate from the proof of the universal upper bound.

## 1. Statement

Let \(p=41,\ N=p^{34},\ R=p^{33},\ \beta=N10^{-80}\), and \(m=5\lfloor(42000\beta^2)^{-1}\rfloor\). Choose six nonzero native raw Fourier labels, one at each of six distinct dates in \(\{0,\ldots,m-1\}\), and a cyclic word in those marked labels. Use the actual finite Cartan split and a unit two-target closure chart. There are three free physical relative high clocks and two true Fourier spectator variables, the other three dual variables being additive clock pivots. On a stationary first-rank-zero patch, take the normalized affine Hessian of the next phase over \(\mathbf F_{41}\) as a function of its three physical clock digits and two spectator-lift digits. The dimension of its linear image in \(\operatorname{Sym}_3(\mathbf F_{41})\) is at most four.

The bound is sharp. For the physical sextuple in §5 the original word coefficient is nonzero, the stationarity and closure congruences hold at their full moduli, both the first Hessian and the next scaled Hessian vanish at the point, and the respective ranks of the three clock columns, the two spectator columns, and their combined matrix are \(3,2,4\).

The upper bound is structural for the nonparallel local charts described below and does not depend on sampling tags or frequencies. The witness verifies an actual next-Hessian-zero starting point; it does not assert that every subsequent scalar subtype is populated or that this point survives a signed sum.

## 2. Native Hessian and the affine columns

Let \(\omega((x,y),(x',y'))=xy'-yx'\) denote the split alternating form. Choose \(\sqrt2\equiv17\pmod p,\ \lambda=3+2\sqrt2,\ \rho=\lambda^5\), and \(\log\rho=p\epsilon\) with \(\epsilon\) a unit. The Cartan lifting identity is the one used in [TRACE-1008, §“Quantitative actual lag bound”](native_n34_sixth_date_sectors.md#quantitative-actual-lag-bound). For the raw label \((a_i,b_i)\) at date \(d_i=5Y_i+r_i\), the actual split vector is
\[
 v_i(Y_i)=\bigl((a_i+\sqrt2 b_i)\lambda^{r_i}\rho^{Y_i},
              (a_i-\sqrt2 b_i)\lambda^{-r_i}\rho^{-Y_i}\bigr).
\]
Cyclic word order is used for the sums below; it need not agree with the physical chronological order. The closed phase has \(\sum_i v_i=0\) modulo \(N\), and all six vectors are nonzero modulo \(p\). The trace phase in the split form has multiplier \(\kappa=-1/(4\sqrt2)\), since the Weyl law uses one half of the raw alternating form and the split matrix has determinant \(-2\sqrt2\).

Subtracting the constant modulo \(p\), the phase on the closed sheet is the cyclic wedge divided by \(p\), with its multiplier, plus the linear Fourier phase \(\sum h_iY_i\) modulo \(R\). A unit target pair permits solving the two closure equations after division by \(p\), uniquely and analytically in the other clocks. This follows by the unit determinant Hensel theorem: if \(J_*=\operatorname{diag}(1,-1)\), the two normalized closure derivative columns are \(\epsilon J_*v_i\) and \(\epsilon J_*v_j\). After fixing a common clock, the five relative clocks thus give a three-dimensional chart in the three free actual clocks. Their corresponding original \(h_i\)'s enter exactly linearly. The two target frequencies are the genuine spectator variables. Frequencies are understood modulo the common-shift condition \(\sum h_i=0\).

For leading jets, strip the common unit factors and take the natural derivative of the \(i\)-th vector to be \(J_*v_i\); this amounts to the ordinary Taylor derivatives of \(\exp(J_*u_i)v_i\) in split coordinates after removing the common factor \(p\epsilon\) from each native clock derivative. Terms through degree three have unit factorials in \(\mathbf F_{41}\). Let \(G_i\) be the \(i\)-th natural derivative of the cyclic wedge \(\sum_{i<j}\omega(v_i,v_j)\). At a stationary point the stripped Fourier coefficients have the form \(\theta\cdot J_*v_i-G_i\), for a two-component closure multiplier \(\theta\). In actual units they are \(\kappa\epsilon(\theta\cdot J_*v_i-G_i)\). The constrained Hessian, after stripping \(\kappa p\epsilon^2\), is the restriction to
\[
 T=\{x=(x_i):\ \sum_i v_i x_i=0\}
\]
of the symmetric form with quadratic polynomial
\[
 D_\theta(x,x)=\sum_{i<j}\omega(v_i,v_j)(x_i-x_j)^2
                  -\sum_i(\theta\cdot v_i)x_i^2.                 \tag{1}
\]
Indeed the second natural closure derivative is \(\sum_i v_i x_i^2\), and the native second wedge derivative has the first displayed quadratic polynomial. Lagrange subtraction accounts for the acceleration of the eliminated clocks. The common shift \(\mathbf 1\) is a radical direction of the restriction: the wedge differences cancel and \(\sum_i v_i x_i=0\). Thus the physical Hessian is a form on \(\overline T=T/\langle\mathbf1\rangle\).

Write \(J=0\) for vanishing of this first normalized Hessian modulo \(p\). At this point the next scaled Hessian has five affine columns. In natural units the three clock columns are the three coordinate derivatives of the Hessian of the constrained homogeneous cubic. The two spectator columns are the two quadratic forms
\[
 x\longmapsto -\eta\cdot\sum_{i=0}^5 v_i x_i^2,\qquad
 \eta\in\mathbf F_p^2.                                          \tag{2}
\]
These prescriptions are intrinsic. To see the clock normalization explicitly, the second derivative in the phase modulo \(R\) has valuation at least one, and its next digit is the derivative of (1) under the first natural clock displacement; the leading third derivative carries precisely one further factor \(p\epsilon\). A target-frequency lift by one digit varies the multiplier in (2), by the invertible target Jacobian. The three Fourier pivots remain exactly additive in the free-clock chart, hence do not contribute Hessians. Equivalently, at stationarity the differentiated gradient determines those three pivot variations from the target variations. A change of unit target pair or common-clock slice induces only invertible coordinate changes on these columns and their common Hessian space: the extra derivative terms of a change of stationary clock chart multiply the zero restricted gradient or \(J=0\). We may therefore calculate in any convenient natural tangent basis and use elementary deformations as follows.

**Deformation criterion.** Suppose a first-order deformation preserves closure, \(J=0\) and stationarity, with a nonzero physical clock tangent in \(\overline T\). Then the five columns are dependent. Indeed choose stationary Fourier coefficients at the moved point from its multiplier as above. Their first variation annihilates the original physical tangent: differentiating the stationary gradient in a fixed clock chart gives the product of the old zero Hessian with the displacement, plus the differentiated Fourier gradient. Hence these variations are exactly the two spectator variations with their pivot variations determined by the zero gradient. Differentiating \(J=0\) now gives a nontrivial linear relation among the three clock and two spectator columns. Only dual numbers over \(\mathbf F_p\) are needed; a nonzero physical direction means a direction not equal to the global shift. If (2) already has dimension at most one, the upper bound follows without a deformation.

## 3. Ordered reduction to a few slope patterns

A run is a maximal cyclic group of consecutive collinear vectors in the chosen Weyl word. It is not a group of consecutive physical dates. If there are two independent vectors anywhere, there is an adjacent independent pair in cyclic order. Rotate the word to put such a pair at indices \(0,1\); rotating does not change the wedge phase on the closed sheet. Write \(w=\omega(v_0,v_1)\ne0\) and write each of the other four vectors as \(\alpha_i v_0+\gamma_i v_1\). With \(d_0,d_1\) the two diagonal entries of \(D_\theta\), a direct evaluation of (1) on the two tangent vectors with respective free components \(i<j\) gives the ordered offdiagonal entry
\[
 d_0\alpha_i\alpha_j+d_1\gamma_i\gamma_j-2w\alpha_i\gamma_j.       \tag{3}
\]
For example, the tangent supported at targets and \(i\) has target components \(-\alpha_i,-\gamma_i\). Substituting these into the offdiagonal wedge entries \(-\omega(v_s,v_t)\) for \(s<t\), the cross-target terms together give \(-w(\alpha_i\gamma_j+\gamma_i\alpha_j)\); the direct \(i,j\) term gives \(-w(\alpha_i\gamma_j-\gamma_i\alpha_j)\). This proves (3).

All the ordered entries (3) vanish by \(J=0\). If its triangular pairing matrix
\[
 \begin{pmatrix}d_0&-2w\\0&d_1\end{pmatrix}
\]
is invertible, the first of the four marks forces all later marks onto one line and the last forces all earlier marks onto one line. The four are therefore collinear. Their aggregate is \(-v_0-v_1\ne0\), so use the common shift to set their weighted clock moment to zero. Closure of tangent vectors then forces both target clock components to vanish. Consequently (2) has dimension at most one.

Otherwise the pairing matrix has rank one and factors as \(\ell(u)\,r(v)\) with distinct kernel lines (its upper-right entry is nonzero and its lower-left entry is zero). The ordered condition for the other four vectors means they are a prefix on \(\ker\ell\), then at most one intervening vector, then a suffix on \(\ker r\): take the first index with \(\ell\ne0\). Thus four remaining successive vectors cannot all have consecutive slopes distinct. This holds for every adjacent independent pair, unless one gives the invertible case just handled. With six cyclic runs all six slopes are consecutively distinct; removing an adjacent pair would leave four with that forbidden property. With five runs choose the targets across the boundary from the unique doubled run to its next run, again leaving four successive distinct slopes. With four runs, two consecutive doubled runs are likewise forbidden by taking their boundary pair. Up to cyclic rotation there remain only \((3,1,1,1)\) and \((2,1,2,1)\) for four runs, or at most three runs.

## 4. Proof for the remaining run patterns

For a run write its marks as \(a_i e\), its aggregate as \(A=(\sum_i a_i)e\), and \(T_A=\sum_i a_i x_i\) for its weighted clock moment. Put \(P_i=\sum_{j<i}v_j\). If \(\theta\cdot v=2\omega(v,z)\), the diagonal entry in (1) is
\[
 -2\omega(v_i,P_i+z).
\]
It is \(c_Aa_i\) for all marks in the run, where \(c_A=0\) exactly when its supporting line in the closed edge polygon contains \(-z\). The within-run offdiagonal entry is zero; between-run terms factor through the two weighted first moments. If \(A\ne0\) and the run has at least two marks, the nondegenerate weighted diagonal form on its internal zero-moment times forces \(c_A=0\). This is because the all-ones vector has nonzero norm under the weighted form, so its orthogonal complement is nondegenerate and has positive dimension. If \(A=0\), the same restriction has radical equal to the common run shift and rank equal to the run length minus two. In length at least three it again forces \(c_A=0\). For any zero-aggregate run its common shift pairs against a tangent with moment \(T_A\) by \(c_A T_A\).

**Four runs, one triple.** If the triple aggregate is nonzero, split off its two-dimensional internal zero-moment space. Its cross terms with common-run clocks vanish, and after quotienting by the global shift there is one common-run degree of freedom. Thus \(J=0\) is exactly the vanishing of the internal coefficient \(c_A\) and one common-run scalar curvature. If the aggregate is zero, the internal space again has dimension two, includes the common triple shift, and forces \(c_A=0\). At that value it lies in the full restricted radical (cross terms factor through its zero moment), leaving one scalar equation after taking the global quotient. At fixed shape, if the two affine equations in \(\theta\) have dependent linear parts then (2) has dimension at most one: all Hessian dependence has just those two possible form coefficients, including the terms proportional to \(c_A\). Otherwise retune \(\theta\) along a non-global run-common closure deformation to preserve the two zero equations. In the nonzero case the four common-run variables have a two-dimensional closure tangent, one dimension of which is global; independent aggregate targets allow its infinitesimal deformation with closure. In the zero case move only the triple run in common, which leaves it closed and does not alter the singleton closure. The deformation criterion proves the bound.

**Four runs, alternating doubles.** Denote the two doubled runs by \(A,C\). Both satisfy \(c_A=c_C=0\). For a collapsed doubled run this follows by pairing its common shift against a tangent with nonzero moment in that run. Such a tangent exists: with only one collapsed run the other three nonzero aggregates make a nondegenerate triangle and span the plane; with two collapsed runs the singleton marks are opposites, and one can solve closure with both doubled moments nonzero. For the latter, if the two doubled directions are independent, the singleton has nonzero components in both; if they are parallel, choose opposite nonzero moments on that common line.

Once the two coefficients vanish, both doubled supporting lines pass through \(-z\) and cannot be parallel: coincident supporting lines would make the intervening singleton parallel too. Use their intersection as translated origin and their directions as axes, ignoring their common nonzero alternating-form scale. The four aggregate vertices are \((a,0),(b,0),(0,c),(0,d)\). Write \(x_B,x_D\) for the times on the two singleton edges. Closure on the tangent gives
\[
 T_A-bx_B+ax_D=0,\qquad cx_B+T_C-dx_D=0 .
\]
Substitute into half of (1). Its diagonal part is \(bcx_B^2-adx_D^2\), and its subtracted cross part is
\[
 T_A(cx_B+T_C-dx_D)-bx_BT_C+(bd-ac)x_Bx_D-aT_Cx_D .
\]
The term with \(T_A\) is zero, and substituting \(T_C=dx_D-cx_B\) into the rest gives \(bcx_B^2-adx_D^2\). Hence the remaining curvature is identically zero, even when either aggregate vanishes. Preserve run collinearity and closure along a non-global common-run deformation, and choose the moved multiplier from the intersection of the two supporting lines. A nonzero pair of doubled aggregates, together with the two singletons, gives four common-run variables with rank-two closure; if a doubled aggregate vanishes simply move that run alone. This yields the required Hessian-preserving deformation.

**Three runs, all aggregates nonzero.** The three slopes are distinct and the three aggregates make a nondegenerate triangle. The only common-run closure tangent is the global shift. For lengths \((1,1,4)\), (2) is confined to the single longer run, so has dimension at most one. Lengths \((2,2,2)\) are impossible: the three triangle supporting lines would all contain \(-z\). For lengths \((1,2,3)\), the remaining tangent splits into the one-dimensional and two-dimensional internal zero-moment spaces of the two longer runs. Each internal tangent \(x\) satisfies \(D_\theta x=0\) even as an ambient covector, because its run coefficient vanishes and inter-run terms factor through the zero first moment. Thus no constraint-acceleration contribution survives in the constrained cubic. The direct cubic has no mixed terms between the two spaces: expanding \((x_i-x_j)^3\) for cross pairs yields mixed terms each containing one of the vanishing weighted first moments. The two spectator forms also split over the same spaces. If the one-dimensional cubic is zero, at most two cubic Hessian columns and two spectator columns remain. If it is nonzero, its derivative spans all the quadratic forms on that one-dimensional space, and the space of quadratics on the two-dimensional part has dimension three. The bound is four either way.

**Three runs, all aggregates zero.** These are three inverse pairs, of lengths \((2,2,2)\). The alternative of some zero and some nonzero aggregate is impossible for three distinct slopes. In the three-dimensional tangent quotient the two-dimensional pair-common plane lies on exact closed balanced curves with wedge zero, so the stationary restricted phase is constant on that plane. In particular its homogeneous cubic is divisible by the imbalance coordinate \(d\) defining the plane. Both spectator forms are divisible by \(d\) as well, since opposite marks with equal clock have zero weighted square sum. Therefore the two derivatives of the cubic along the plane and the two spectator forms lie in the same three-dimensional quadratic space \(d\cdot\operatorname{Lin}(\overline T)\). Adding the third cubic derivative raises rank by at most one.

**Two nonparallel runs.** Their aggregates must both be zero. In lengths \((2,4)\) the two-mark run has equal tangent clock components, and contributes zero to (2); thus (2) has dimension at most one. In lengths \((3,3)\) both internal weighted forms force their diagonal coefficients zero. With the cyclic word starting at a run boundary their two supporting lines pass through the initial origin and intersect there, so \(z=0\) and \(\theta=0\). Closure forces both weighted first moments zero. The full ambient Hessian annihilates these internal tangents; and the direct mixed cubic terms vanish by the weighted first moments and the zero aggregates. The remaining intra-run cubics depend only on differences of the clocks in their respective runs. They therefore have no cubic derivative in the relative common-run direction, leaving at most two cubic Hessian columns and at most two spectator columns. A one-run word is parallel and falls outside the stated nonparallel geometry.

These cases prove the upper bound without any count of actual chronological cells, spectral averaging, or assumption on how signed phases add.

## 5. Sharpness at a physical closed sextuple

List raw labels, residues, and physical dates in cyclic word order:
\[
\begin{array}{c|c|c|r}
 i &(a_i,b_i)& r_i & d_i\\ \hline
0 &(0,-7)&3&3\\
1 &(-1,-6)&0&4248808932713036919122886104984744499361568010\\
2 &(0,1)&4&8497617988314271298848997488221769898402000854\\
3 &(-1,-1)&4&12746426790210978997481628475796626042089187419\\
4 &(0,-5)&3&21244045032943442165439051821822482167648551343\\
5 &(0,5)&3&16995236007226603236981444642743259892167580068
\end{array}
\]
The physical chronological order is \(0,1,2,3,5,4\), and all dates lie below \(m=25492853897873143394576969197433324306070761515\). These six rails have respective raw numerators over \(4000\) equal to \(1800,\ 3-4i,\ 200-20i,\ -6+8i,\ 5i,\ -5i\), from the centered kick in [TRACE-939](physical_native_bare_canonical_curvature.md) (also tabulated in the [five-date companion](native_n34_sixth_five_date_annex.md)). In particular none is a synthetic zero-amplitude label.

The direct split formula at these literal dates closes modulo \(N\). Choose unit targets 1 and 2, anchor index 0, and let the multiplier be \(\theta=(1545,1528)\). Take \(h_i=\kappa\epsilon(\theta\cdot J_*v_i-G_i)\) modulo \(R\); the relative high-date condition holds since \(\sum_i v_i=0\) and \(\sum_iG_i=0\). This is a genuine choice of the five original Fourier frequencies, since anchoring a clock or passing to the difference variables of the chronological simplex is a unimodular linear change. The three exact stationary gradients vanish modulo \(R\). Evaluation of (1) on the three tangent columns gives the six zeros modulo \(p^2\), so \(J=0\) and the next affine Hessian vanishes at this center. Changing to the free actual clock coordinates cannot alter this congruence at the stationary point.

For verification of all five linear columns, let \(x\in T\) be a true tangent in the chosen anchored basis. Take the natural second acceleration \(q\) supported in the two target slots solving
\[
 \sum_i v_i q_i=-\sum_i J_*v_i x_i^2.
\]
The constrained cubic coefficient in that direction is
\[
 \frac16\left[
 \sum_{i<j}\omega(J_*v_i,v_j)(x_i-x_j)^3
 -\theta\cdot\sum_i J_*v_i x_i^3
 +3D_\theta(x,q)\right].
\]
The last term follows by differentiating the constrained Lagrange phase along the closed curve to third order; the term involving the third acceleration is zero at stationarity. Polarizing the cubic and taking (2) for the last two columns, in entries \(00,01,02,11,12,22\) the five columns modulo \(p\) are
\[
\begin{pmatrix}
24&18&23&19&40\\
18&31&20&4&30\\
23&20&11&37&11\\
31&35&1&36&0\\
20&1&35&18&34\\
11&35&21&10&14
\end{pmatrix}.
\]
Exact row reduction gives \(3,2,4\) for the physical-clock, spectator and combined ranks.

Finally, the cyclic word in actual chronological labels is \(012354\), not the all-increasing word. To check its coefficient, expand \(\operatorname{tr}_N(K_0^*K)\) in the distinct-date monomial after factoring the common \(i^6\) and the product of the six raw amplitudes. A term with \(r\) unordered-comparison factors uses an arbitrary permutation in the prefix, with weight \((-1)^r/r!\), followed by an increasing chronological suffix. The counts among the six cyclic representatives for \(r=0,\ldots,6\) are \(0,1,2,3,4,6,6\). The coefficient of this cyclic class is therefore
\[
 720^{-1}(-720+720-360+120-36+6)=-270/720.
\]
The factor \(-2\operatorname{Re}\) from the exact trace identity and the common \(i^6\) are not included in this number. Equality of some actual phases or cancellation with other cyclic words is not excluded by the witness. The result is a genuine occupied finite geometry and rank certificate, not a signed lower bound.
