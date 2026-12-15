# Extensive affine hard-aperture compensation with free macroscopic gaps

**BGS-TRACE-771.** This computes large selected signed contributions and their required exterior compensation for the literal fixed physical map at \(\tau=10^{-80}\), odd dimensions and zero boundary character, in both the exact coherent/comb and the explicit corrected unmarked representations. Unlike [TRACE-769](physical_native_growing_ap_cartesian_degeneracies.md), the consecutive macroscopic lengths are free. Unlike [TRACE-770](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md), this aperture is hard and affine, not an intrinsically flattened smooth cutoff. No value of the full unmarked form factor follows.

## 1. Physical subsets and exact count

Use the original actual ports a,b,c in the **affine moving symplectic frame** at a as in [TRACE-769](physical_native_growing_ap_cartesian_degeneracies.md), not the intrinsic smooth chart. In those scaled coordinates let (u,s)=sqrt(N) E_a^-1(b-a), (v,t)=sqrt(N) E_a^-1(c-a), D=u-v, R=N^(1/100). Keep good roots and both primitive shores. Use free d1,d2 independently in [7m/25,3m/10], d3=m-d1-d2; source A,B,C -> target A,C,B, all anchors and all target roots. All signed statements use symmetric ordered sets: the selected rooted pairs union their disjoint transpose. Denote canonical squared-tent signed and absolute sums by W_N(K), W_N^abs(K), where K is the hard condition imposed on a valid forward description. Let
  B = {R<=u<=2R, -R<=v<=3R, |s|,|t|<=R/4},
  A_D = {R<=u<=2R, |D|<R/2, |s|<=R/4, |t|<=1/(4v)},
  A_v = {R<=u<=2R, |v|<R/2, |t|<=R/4, |s|<=1/(4D)},
  K(H)= {R<=u<=2R, 4/R<=D<R/2, |s|<=H/D, |t|<=1/(4v)} for 0<H<=1.
Both A gates lie within B and are exactly disjoint since u=D+v>=R. The half-open right endpoint in K(H) ensures exact inclusion within A_D on actual pairs, even when equality occurs at a hard boundary.

Here is why the AP proof transfers **geometrically to the entire broad box**, hence delivers true disjoint subsets under free timing. The 3 target-to-source translations are c0,c0+d2,c0+d1+d2 with positive cyclic gaps d2,d1,d3; the largest gap d3 (>=.4m) pins c0, and the same translation overlay forces any duplicate presentation to recover d1,d2 and synchronously slide by fewer than 3B_0 dates, B_0=ceil(100 log N). This uses the good source's exclusion of two unequal translations on a length-B_0 overlap, and arc 0 of length d1<m/2 as in [TRACE-770 §2](physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md#2-source-regularity-primitive-pairs-and-unrestricted-timing-count). At the C→B cut the two compared tracks are exactly the original port 0 and port 1 tracks during the common slide. No lattice wrap since the two matchings keep them O(R/sqrt N)-close at all intermediate dates (endpoint via single-step prediction or the hard jump). In the broadened box |s|<=R/4 and the bare relative slopes <.001 put the earlier difference in the invariant .3 unstable cone, with positive scaled bare component between .999R and 2.001R at both admitted endpoints. Expansion >=5 forbids one step of slide. This does not depend on signs or sizes of D,v. The obvious inverse has length order (d2,d1,d3) in the same box, port order B,A,C, and first-port difference (-u,t)+o(R) from the three local bracket positions, so its bare unstable sign is negative in the cone. If reverse membership existed its own good source would force the same overlay and synchronized slide; the opposite signs prohibit this. This uses exactly the widened-box AP argument §1 (finite-track local seam estimate scales uniformly) and the free-timing translations. Same-orbit pairs are absent by good-source exclusion. Source-to-fixed-target-root injection under each schedule uses expansivity after undoing the same permutation; imprimitive shore removal and absence of duplicate rooted rotations therefore remain as before.

There are m²[(m/50+O(1))²] schedules including both anchor clocks, with the weighted root sum performed separately; multiply by 2 for the transpose. Thus with w the canonical squared tent and integral s^4 w(s)ds=46117/3360, the free leading multiplier in the canonical sum is **C_* N** relative to the single scaled spatial integral, where C_*=46117/4200000. In particular nothing was conditioned on equal consecutive lengths. The band factor changes by one full N from AP.

## 2. Absolute error after the extra N, literal exact beta

Write rho_m=Lambda_m^-1 and delta=R/sqrt N. The [broad-box proof, TRACE-769 §§1–2](physical_native_growing_ap_cartesian_degeneracies.md) derives on every physical selected pair
  overline(beta(x)) beta(y) = rho_m(x)[ e(-D s-v t)+O(R^(5/2) N^-1/4) ].
Uniform in d1,d2: only three joins, each arc length >=.28m, so local Taylor/holonomy errors and the sum of tracking tails are unchanged, the old C^(99/100) literal b_1 jet from TRACE-599 §4 controls the same localized correction, and raw moment scalar normalization has O(N^-1) relative error. Unlike the o(1) intrinsic smooth claim, that latter O(N^-1) is safe for the **extensive** accuracy below. No explicit-to-implicit local coefficient matching is assumed. The three-log-window Gibbs product test and height-enlarged collars work uniformly in the new timing box: the marked dates are still separated by macroscopic gaps, and all cutoff functions have at most polynomially growing slopes (including O(R²) on K(H) with D>=4/R). The orbit-product error must be multiplied by the positive selected support mass, not by an orbit count. At each schedule that mass is O(N^-2) times the scaled volume, namely R^4 for B, O(R²) per gate, O(log R) for K(H). The good/primitive exclusions are exp-small or O(N^-20) per schedule.

Let I_R(K) be the actual elementary flat scaled integral of e(-D s-v t) on K, and |K| its scaled volume. The error in
  W_N(K) = C_* N I_R(K) + error
is O(N R^(5/2) N^-1/4 |K| + |K|) plus faster boundary/pressure errors. Here |K| also bounds the ordinary d rounding and canonical Riemann contributions. For B, A gates, K it is respectively O(N^.815), O(N^.795), and O(N^.775 log N), at R close to N^.01. These are all o(N) and even o(N/R²); this verifies that the additional time sum is not silently discarded. The same volume comparison gives W_N^abs(B)=(C_*+o(1))N R^4.

## 3. Evaluated extensive signed sectors and unconditional compensation

The integral of each A gate tends to log 2/pi. Indeed the narrow stable integration is the positive factor 1/(pi v) or 1/(pi D), and the broad one produces the remaining sinc; after integration in u one has pi^-2 integral_{-1/2}^{1/2} (sin(Kx)/x) log((2-x)/(1-x)) dx, K=pi R²/2. Subtract the value log 2 at zero and integrate the smooth residual by parts to see the O(R^-2) error; the Dirichlet integral gives the main term. The broad B two-dimensional sinc integral is O(R^-2 log R), controlling both degenerate axes as proved in [TRACE-769 §2](physical_native_growing_ap_cartesian_degeneracies.md#2-weight-transfer-with-polynomial-collar-and-nonstationary-estimates). Hence, with C_+=C_* log 2/pi>0,
  W_N(A_D)= W_N(A_v)= C_+ N+o(N),
  W_N(B)=o(N),
  W_N(B minus (A_D union A_v))= -2 C_+ N+o(N).
The combined positive gate coefficient is \(2C_+=0.00484526284\ldots\). All set differences are differences of once-counted symmetric actual distinct-primitive pair sets, not of formal schedules. The [unmarked ledger, TRACE-768 §5](physical_native_negative_ap_relinked_primitive_family.md#5-accounting-consequence-using-the-prior-unmarked-diagonal) gives V_N=4+C_N+o(1), with C_N the **full** corrected or exact unmarked different-primitive sum. The unconditional bound V_N=O(N/log N) from [TRACE-115/116](../trace-bridge/microscopic_unitary_stability_20261027.md) makes C_N=o(N). Therefore the full unmarked distinct-primitive complement outside A_D union A_v also has signed total -2 C_+ N+o(N), unconditionally. This does not evaluate that remainder at the O(1) scale relevant to CUE; it identifies a real extensive cancellation.

For K(H) the two symmetric stable integrals give sin(2pi H)/(pi² Dv), so at H=3/4 the actual total is
  W_N(K(3/4)) = -c_* N log N+O(N),
  c_* = (46117 log 2)/(210000000 pi²)>0,
using integral_{4/R²}^{1/2} log((2-x)/(1-x)) dx/x=2(log 2)log R+O(1). Since A_D=K(3/4) disjoint union [A_D minus K(3/4)] on actual pairs, the latter piece contributes +c_* N log N+O(N), with exact combined leading C_+ N. The same opposite leading divergence is required in the full signed complement outside K(3/4). These are selected extensive masses, not several independent additions to the full trace; no cross-width additivity is asserted.


## 4. A separate stable-dominant double-resonance collar

With the same free schedules, \(R=N^{1/100}\), and \(1/100\le M\le
R^2/16\), consider instead
\[
 S(M)=\{|D|,|v|\le M/R,\quad 1\le s/R\le2,\quad -2\le t/R\le-1\}.
\]
This is a new selection, not a disjointness assertion relative to
the unstable-annulus gates. The free translation overlay of Section 1
still recovers both lengths and makes any putative duplicate a
synchronized slide. Here \(|u|\le R/8\) and the first stable
separation is positive in \([R,2R]\); in the broad reverse-stable
cone its bare component is in \([.999R,2.001R]\) after scaling.
Use the same two short seam tracks throughout the slide, with the
one-step endpoint forecast. The inverse dynamics preserves that
stable sign and expands the bare stable component by at least five
per step from the later endpoint, so a nonzero slide cannot satisfy
the same annulus at the earlier endpoint. The obvious reverse
description has first gap \((-u,t)+o(R)\), hence negative stable
sign in the same broad cone. A proposed reverse description would
be good and would have to match by the same translation overlay and
synchronized slide, which cannot change the stable sign. Thus the
two orientations are disjoint and the increasing masks \(S(M)\)
give nested physical pair sets. Primitivity and injectivity under
a fixed schedule have the same proofs.

The scaled volume is exactly \(4M^2\); the linear boundary collar
and uniform local phase estimate of Section 2 apply even when
both \(D,v\) approach zero. With \(x=s/R,\ y=t/R\), integrate
the two symmetric horizontal intervals first. The integrands
for the stable variables are even, giving the square
\[
 I_s(M)=\pi^{-2}\left(\int_1^2\frac{\sin(2\pi Mx)}x\,dx\right)^2,\qquad
 W_N(S(M))=C_*N I_s(M)
          +O\!\left(NR^{5/2}N^{-1/4}M^2+M^2\right)+o(1).
\]
Here the final \(o(1)\) accounts for the uniform code collars and
exclusions; the first displayed error may be larger. At \(M_0=1/100\),
\(|Ds+vt|\le4M_0<1/4\), so positivity is certified without
numerical integration. The fixed core contributes
\(c_sN+o(N)\), \(c_s=C_*I_s(M_0)>0\).
At \(M=R^2/16\), integration by parts on \([1,2]\) gives
\(I_s(M)=O(M^{-2})\); the uniform physical error is \(o(N)\).
The exact collar \(S(R^2/16)\setminus S(M_0)\) therefore contributes
\(-c_sN+o(N)\), with \(c_s\) numerically about \(0.0000043786265313\).
Neither piece is asserted disjoint from the other aperture families.


See [finite verification receipts](../../evidence/research/20261215_free_time_hard_aperture_compensation/README.md). Only the leading gate, broad-box and nested logarithmic statements are asserted.
