# Actual one-sided boosted digit products access the complete polynomial mixed-sign winding library from fixed-label clocked observations

**Native scope and main mechanism.** This is an exact-to-near-inverse-dimension word reduction for the literal scalar-free deformed Weyl family of the companion `native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md` (SHA81400a4538307d3de6fc3b711b7cc427568dc9987e0c028a533fdddb5bf51743). An arbitrary polynomial-size ordinary label box can first be given one common hyperbolic boost, so its label displacements have bounded stable projection. Every winding in that elongated box is a bounded-digit sum of only positive boosts, **ordered from highest to lowest boost**. Exact leaf concatenation and relative-base covariance, together with the fast fixed-winding flatness, approximate its full physical holonomy by the corresponding product of boosted fixed-label holonomies with error $o(N^{-1/2})$, even though individual labels may be supercritical. The same digit product with all negative signs describes the true *negative winding* (not the inverse holonomy) at the same accuracy. With a joint Floquet near-eigenvector hypothesis this gives quantitative access to the actual full mixed-sign two-tape winding library from fixed-label observations. No full approximate paired design or complete broad two-leg gap is asserted: a joint gap on that actual library is still needed.

## 1. Exact arbitrary-base scalar-free loop identities

Retain the real-lift $U(x)$ and exact stable/unstable transports $S(x+a,x)$ and $T(x+a,x)$ of the companion. For $z\in\mathbb Z^2$ put $s_z=P_s z$, $u_z=-P_u z$, so $z=s_z-u_z$. At any real base $x$ define
\[
 H_z(x)=S(x+s_z,x)G_zT(x+u_z,x)^*.
\]
All matrices concern the same translated exact physical gauge. At $x=0$ this is the original exact $H_z$. Deck covariance of the forward/backward products telescopes to
\[
 S(y+a+z,y+z)=G_z S(y+a,y)G_z^*,\qquad
 T(y+a+z,y+z)=G_z T(y+a,y)G_z^*,
\]
for the appropriate leaf directions: the finite products acquire the same endpoint $G_{L^{\pm p}z}$ for both lifted paths, which cancels inside the relative transport before the limit. The earlier exact relative leaf covariance gives $H_{Lz}(Lx)=U(x)H_z(x)U(x)^*$ by cancellation of $U(x+s_z)^*G_{Lz}U(x+u_z)=G_z$. Iterate for any integer clock. There is also the following exact concatenation (with a scalar $\omega(z,w)$ of modulus one, the ordinary Weyl cocycle):
\[
 H_{z+w}(x)=\omega(z,w) S(x+s_z,x)H_w(x+s_z)S(x+s_z,x)^*H_z(x).     \tag{1}
\]
To check the order, split the stable transport of $s_z+s_w$ into $S(x+s_z,x)S(x+s_z+s_w,x+s_z)$, and split the adjoint unstable transport as $T(x+u_z+u_w,x+u_z)^*T(x+u_z,x)^*$. Replace $G_{z+w}$ by the scalar multiple of $G_w G_z$ and push $G_z$ through the first unstable factor by exact deck covariance, replacing its two base lifts by their shifts by $z$. The remaining product is exactly the right side of (1). Adjoint actions remove this known scalar. No approximation of a long physical propagator enters these formulas.

## 2. Bounded stable-conjugated comparison in the actual translated gauge

For any fixed finite label list $d$ and bounded stable displacement $a$, uniformly arbitrary real base $x$,
\[
 \|S(x+a,x)H_d(x+a)S(x+a,x)^*-H_d(x)\|
                   \le C(1+\log N)^2 N^{-b_*}=:C\varepsilon_N .     \tag{2}
\]
Here $b_*>.99$ is the exponent of the fast flatness companion. First, its (10) replaces $H_d(x+a)$ by $H_d(x)$ to this precision: apply its separate stable and unstable relative-base comparisons to the two factors, with ordinary deck $G_d$ unchanged. To commute the remaining bounded stable transport $S(x+a,x)$ through $H_d(x)$, same-leaf composition and (10) give the needed approximate commutator with the stable factor; its commutator with the fixed ordinary deck has the same homogeneous seminorm estimate as in companion §3, uniformly arbitrary bases. The mixed stable/unstable estimate (13) there holds at a common arbitrary base $x$ rather than 0 as well: factor each true finite relative transport using the exact translated forward or backward clock along the common reference orbit of $x$. To compare one positive and one negative dated factor, conjugate away their common earliest clock. The remaining transport is the actual shifted physical product through at most $j+k+O(1)$ dates of that same reference orbit, so the exact homogeneous seminorm propagation by $\Lambda$ per date gives precisely the relative commutator bound $C|a||u_d|N^{-1}(\Lambda/\lambda)^{j+k}$ used there in (12). Unit norm telescopes and the same geometric tails and cutoff prove (13) verbatim for this common base. This does not compare unrelated reference clocks. Combine these three commutators and the already established bounded-base $H_d$ comparison to obtain (2).

Let $k=L^j d$, $j\ge0$, and $c$ any integer label whose stable lift satisfies $|L^{-j}s_c|\le C_0$. Write $x'=L^{-j}x$ and $a=L^{-j}s_c$. Exact relative stable covariance and full holonomy covariance give
\[
 \begin{split}
 S(x+s_c,x) H_k(x+s_c) S(x+s_c,x)^*
 =P_j(x')\{S(x'+a,x')H_d(x'+a)S(x'+a,x')^*\}P_j(x')^* .
 \end{split}                                                       \tag{3}
\]
Indeed the transports from the two shifted bases at the endpoints telescope independently; the middle shifted product cancels exactly. Apply (2) to the braces and use the exact covariance for $H_k(x)$. Thus (1) shows, uniformly over these arbitrarily large boosted labels and bases,
\[
 H_{c+L^j d}(x)=\omega(c,L^j d) H_{L^j d}(x)H_c(x)+O_{op,C_0,d}(\varepsilon_N).                     \tag{4}
\]
Only the displacement after the common inverse boost, not the physical length of the winding $c$ or $L^j d$, is required bounded. This is the mechanism allowing the long, one-sided word reduction.

## 3. Exact bounded digits and the correct descending order

Fix a polynomial radius $R_N\le N^A$, $R_N\ge1$, and $J=\lceil\log_\lambda(2+R_N)\rceil$. For every integer $l_0\in[-R_N,R_N]^2$ let $l=L^J l_0$. Then $|P_s l|\le C$ and $|P_u l|\le C(2+R_N)^2$. More generally any integer l with these two bounds has an exact decomposition
\[
 l=\sum_{j=0}^{M} L^j d_j,\qquad |d_j|\le C_1,\qquad M\le C_2(1+\log R_N).                           \tag{5}
\]
For every integer $j\ge0$, round $v_j=L^{-j}P_u l$ to an integer vector $r_j$, using symmetric rounding (choose ties consistently under sign reversal). For $j>M$ the exact rounded vector is zero by expanding-eigenline contraction. Put $d_j=r_j-L r_{j+1}$, whose unrounded equivalents cancel and whose integer rounding error is bounded by $C(1+\|L\|)$. Adjust $d_0$ by the bounded integer $l-r_0$ (stable projection plus rounding error); the sum telescopes. One may pad the sequence by zeros. For the negative label take the explicit negative of this sequence rather than choose independent digits. These are exact integer sums, not approximation of l by the expanding line.

Insert the digits in descending $j$. For any prefix $c=\sum_{r>j}L^r d_r$, exact linearity yields
\[
 |L^{-j}s_c|=|\sum_{r>j}L^{r-j}P_s d_r|\le C C_1\sum_{n\ge1}\lambda^{-n}\le C_0.                \tag{6}
\]
Thus (4) applies at every stage with one uniform constant. Starting from $H_0=I$, exact unitary telescoping gives for some scalar $c(l,x)$,
\[
 \boxed{\ H_l(x)=c(l,x)\,H_{d_0}(x)H_{Ld_1}(x)\cdots H_{L^M d_M}(x)+O_{op}((M+1)\varepsilon_N).\ }       \tag{7}
\]
The matrix order is displayed low-to-high **from left to right**, because the prefix starts with highest boost and (4) inserts each new digit factor on its left. Both the coefficient order and the direction of building prefixes matter. For $-l$ the identical ordered formula uses $-d_j$. There is no assertion of independence of the order (in particular the commutator of two differently boosted anchors may be macroscopically nontrivial). No mixed large stable/unstable base comparison is needed: the entire box was first given one common exact boost.

## 4. Actual mixed-sign library access: eigenvectors and the affine moving phase

On the two adjoint tapes at base 0 write $R_z=\operatorname{Ad}H_z(0)$ and $Q=(\operatorname{Ad}U_0)^{\otimes2}$. Let $D_z=R_z\otimes R_z^{-1}$ and $E_z=R_z\otimes R_{-z}$ (these are **not** identified for large z). By the fixed-label result of the companion, $\|D_d-E_d\|\le C\varepsilon_N$ for the finite bounded-digit set in (5), and then by exact covariance the same holds at every common boost of that finite set. Formula (7) for positive and negative l in the identical factor order gives
\[
 \|E_l-\prod_{j=0}^M E_{L^j d_j}\|\le C(M+1)\varepsilon_N.          \tag{8}
\]
Here no reversal of inverse order is made. Indeed it is the full **negative winding** family that (7) constructs in the second tape. Extrapolating (8) to $D_l$ would be false as an inference: $H_{-l}$ may differ substantially from $H_l^*$ at large independent windings.

For clarity, suppose a unit vector $X$ in the actual tensor Hilbert space obeys $\|(Q-\zeta I)X\|\le\delta$, $|\zeta|=1$, and $\|(D_d-I)X\|\le\delta$ for all bounded digits in (5). By exact covariance and the unitary telescope $\|Q^{\pm j}X-\zeta^{\pm j}X\|\le j\delta$, each boosted $D_{L^j d}$ has defect at most $(2j+1)\delta$ on X. Replace by E, then use (8) and the elementary telescope of a product of contractions on one fixed input vector (no accumulated intermediate defect is assumed). We obtain $\|(E_l-I)X\|\le C(1+\log R_N)^2\delta+C(1+\log R_N)\varepsilon_N$ uniformly in l in the boosted box. Undo the common boost $L^J$ using the actual Q covariance and one more $O(J\delta)$ cost. Thus
\[
 \boxed{\quad\max_{|l_0|_\infty\le R_N}\|(R_{l_0}\otimes R_{-l_0}-I)X\|
       \le C_A(1+\log N)^2(\delta+\varepsilon_N).\quad}             \tag{9}
\]
This conditional bound works for every fixed polynomial aperture exponent A, including one above the nearcritical one-copy box exponent; $\varepsilon_N=o(N^{-1/2})$. The same-sign version is immediate, as well as a fixed number of tapes with independent fixed signs (replace each sign by its own positive or negative digit product, preserving the common order). It is not a paired-design theorem; it quantitatively brings the **actual full polynomial library** into consideration on a literal near-Floquet vector from a finite anchor test.

For a moving trajectory $X_t$ in the actual broad mask, the affine phase version can be written without any eigenvector hypothesis. Let $X_{t+1}=P_{t+1}QX_t$, $g_t=QX_t-X_{t+1}$, and suppose on a date range the actual fixed-digit defect at t for each d is $e_{d,t}=\|(D_d-e(d\cdot y_t))X_t\|$, where the exact real center phases satisfy $y_{t+1}=L^{-\mathsf T}y_t$ on the torus (transpose coordinate convention consistent with $QD_zQ^*=D_{Lz}$). At a central t, $\|Q^jX_{t-j}-X_t\|\le\sqrt{j\sum_{s=t-j}^{t-1}\|g_s\|^2}$, so for each j,
\[
 \|(D_{L^jd}-e(L^j d\cdot y_t))X_t\|
 \le e_{d,t-j}+2\sqrt{j\sum_{s=t-j}^{t-1}\|g_s\|^2}.              \tag{10}
\]
The affine phase identity follows by $y_{t-j}=(L^{\mathsf T})^j y_t$. Use the digit path (5) for l: the product phases multiply to $e(l\cdot y_t)$ exactly. Formula (8) and the triangle/Cauchy inequalities give the sum-over-interior-dates bound for each fixed l (and therefore for any deterministic probability on l in the boosted box):
\[
 \sum_{t\,\mathrm{interior}}\|(E_l-e(l\cdot y_t))X_t\|^2
 \le C (1+M)^2\sum_{s,d} e_{d,s}^2
    + C(1+M)^4\sum_s\|g_s\|^2
    + C T(1+M)^2\varepsilon_N^2.                                  \tag{11}
\]
Indeed each shifted defect contributes at most its full sum in s; for each j each true squared loss is counted at most j times in the shifted intervals, and the initial Cauchy factor is $M+1$. The last factor also uses $\|X_t\|\le1$. Here T is the total number of dates; the initial/final interior exclusion allows the needed $M$ dates before t. If the moving-center convention uses transpose/inverse axes, change both the phase and the boost consistently; the algebra is the same. To undo the common boost for such a path one can apply exact Q covariance and compare the date t to t−J using the same loss bound; the analogous (11) then holds with a harmless enlarged endpoint excluded range and polynomial factors. Thus a true polynomial-box mixed-sign norm gap for $R_l\otimes R_{-l}$ with all affine scalar characters, combined with a local squared-defect estimate, could be fed directly into the broad two-leg norm problem. Neither of those further estimates is asserted here. For Heisenberg T the additive last term is already $o(1)$ because (1) has $b_*>.99$.

**Boundary and dependencies.** Exact arbitrary-base concatenation and clock covariance are proved above directly from the scalar-free physical deck and relative leaf transports; (1) is the corresponding exact TRACE1253 same-leaf identity in this gauge. Fast bounded-base flatness and fixed-label multiplication from the companion are used only within bounded translated frames in (2). The descending bounded-digit geometry and common boost are explicit integer operations. The central advance is accessing superlinear true windings with signed same-order products and $o(N^{-1/2})$ error from a fixed alphabet; a general approximate paired design or quantitative mixed-sign complement gap remains an open additional step. No native full signed residual or BGS conclusion is claimed.
