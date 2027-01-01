# Positive determinant ratio density inversion, and one-phase stationary mixture pin

**Source, correction and scope.** BGS-publications snapshot 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, article 01h (papers/01h-positive-dyson-spectral-transport/paper.pdf), §15 Theorem 15.1 printed pp.24–25, exact PDF SHA256 60a29000ff813446d9ed46026ee5b70f9c1c6600fd9d0535259724f0522a7999, Git blob 5b208950f239cbf52c5c6202994c0401b930ea44. The article already proves the sharp logarithmic density inverse and a one-fixed-frequency variance pin within sine-density mixtures (Theorem 15.2 pp.26–28); this proof imports the first result and makes its interface to the new single-phase criterion explicit. **Correction to user-supplied corpus summary §4.1:** exact kernel W_{a,b}=(2a)^{-1}∫_{b−a}^{b+a}K_v dv, not (b−a)^{-1}∫_{2a}^{a+b}K_v dv. This is confirmed by article §15 and Eq.(7.1), and is the kernel with Fourier transform e^{-b|ξ|} sinh(a|ξ|)/(a|ξ|). No native density-one or actual reflection invariance follows without additional data.

## 1. Sharp quantitative density inversion (exact imported statement)

Let Ξ be any stationary point measure of finite intensity ρ≤1, including a finite periodic array of N physical points with one uniform origin. For a>0, b>a, let
  K_v(x)=2v/(v²+4π²x²), W_{a,b}=(2a)^{-1}∫_{b−a}^{b+a}K_v dv,
  B_L(x)=L^{-1} 1_{[-L/2,L/2]}(x), Y=(W_{a,b}*Ξ)(0), X_L=(B_L*Ξ)(0),
  D=E exp(−2aY)−exp(−2a).
All kernels have integral one and transforms in cycles/physical length convention. D≥0 by convexity and E Y=ρ≤1, and D<1. For fixed a,B>0 and b/L≤B,
  E|X_L−1|≤ C_{a,B}/[1+log(1/D)].                                (1)
At D=0 interpret as zero. Conversely for all L>0,
  D≤2a E|X_L−1|+C a ρ L/(b−a).
For b small relative L a direct stronger estimate is
  E|X_L−1|≤C_a√D + Cρ (b+a)/L log(1+L/(b+a)).
The logarithmic order in (1) is sharp even for equispaced arrays with b=θL→∞, fixed θ>0 and θ≤B.

Proof. For f(y)=e^{-2ay}, tangent gap at one gives exact decomposition
  D=2a e^{-2a}(1−ρ)+ E[f(Y)−f(1)−f'(1)(Y−1)].
The brace is ≥c_a min((Y−1)^2,|Y−1|) for all nonnegative Y: strong curvature on [0,2], asymptotic positive linear slope and compact continuity elsewhere. Thus E|Y−1|≤C_a√D (small D by Cauchy and tangent gap; D<1). This works with no second count moment.

Use Fourier convention hat f(ξ)=∫e^{-2πixξ} f(x)dx. Rescale to unit length W̃(x)=L W_{a,b}(Lx), hat W̃=e^{−(b/L)|ξ|} sinh((a/L)|ξ|)/((a/L)|ξ|). Let η fixed even smooth compact cutoff in [−1,1], η(0)=1, and g_M inverse transform of η(ξ/M), M≥1. Translation modulus of box B_1 gives ||B_1*g_M−B_1||_{L1}≤C/M even if g_M signed, since integral g_M=1 and ∫|x||g_M(x)|dx=O(1/M). Define the inverse filter
  h_M(ξ)=sinc(πξ) η(ξ/M) e^{(b/L)|ξ|} ((a/L)|ξ|)/sinh((a/L)|ξ|).
It is continuous at zero of value one. The scalar z/sinh z and derivative bounded for z≥0, so h_M and its first weak derivative bounded by C_B e^{BM} on [−M,M] (even cusp at zero contributes no delta since function continuous). Cauchy with (1+x²)^−1 and Plancherel bounds ||h_M∨||1≤C_B√M e^{BM}. Exact W̃*h_M∨=B_1*g_M. Rescaling and Campbell for signed integrable kernels yields
  E|X_L−1|≤C/M + C_{a,B} √M e^{BM} √D.
Choose M=log(1/D)/(4(B+1)) for small D or M=1/trivial bound for larger D. For D=0 send M→∞.

For the converse, ||K'_v||1=2 K_v(0)=4/v so translating W by box average gives ||W*B_L−W||1≤C L/(b−a). Since E|(W*(X_L−1))(0)|≤E|X_L−1| and exp(−2a y) Lipschitz ≤2a on nonnegative axis, reverse estimate follows. For small b/L use ||B_L*K_v−B_L||1≤2∫K_v(h)min(1,|h|/L)dh≤C(v/L)log(1+L/v); average v and monotonicity of x log(1+1/x). Then convolve Y−1 with B_L. All signed kernel exchanges justified by Campbell absolute expectations and integrals.

For sharpness let Ξ=Z+uniform phase in [0,1), L=n+1/2, b=θL. The count takes n or n+1 with equal probability, so E|X_L−1|=1/(2L). Exact Fourier series
  Y−1=2Σ_{j≥1}e^{-bj} sinh(aj)/(aj) cos(2πjU).
Variance =2e^{-2b}(sinh a/a)^2+O_a(e^{-4b}), and ||Y−1||∞=O_a(e^{-b}); tangent Taylor yields D=4a²e^{-2a}(sinh a/a)^2 e^{-2b}(1+O_a(e^{-b})), thus log(1/D)=2θL+O_a(1). Same exact periodic clock has finite Blaschke deficit (1−e^{-2a})²e^{-2b}/(1−e^{-2(a+b)}), agreeing with leading term. This is a comparator sharpness example, not native data.

## 2. Positive heat readout and component density

For a finite common-origin native or arbitrary U, article Eq.(7.1) identifies Z_{a,b}=E exp(−2aY) with the positive degree-law transform ∫e^{-2b u} μ_{N,a}(du). Article §15 exact readout: if H_j=N^{-1} E Var(Tr V_{aN/(c j)}^j | U_N) in its fixed normalized microscopic conventions, then H_j=E min(j/N,X), X∼μ_{N,a}; H_0=0. Thus with r=e^{-2b/N},
   Z_{a,b}=1−N(1−r)² Σ_{j≥1}r^{j−1}H_j.
This is sums of exact positive variances, no sign change or independent noise across physical legs. The relation is the existing degree-law variance identity in article §§7,15; this note uses the same conventions as the source, not a renormalized matrix-time formula. Together with (1) it gives inverse-log finite control of relative local counts directly from positive data. The desired parent condition is dimension-first broad deficit
  lim_{b→∞} limsup_{N→∞} D_N(a,b)=0
at one fixed a. For any stationary weak subsequential limit P, bounded positive probes converge by truncation of integrable tails and exact prelimit unit intensity. Broad W_{a,b}*Ξ tends in L1 to conditional component intensity Λ by stationary ergodic averaging (usual Poisson mixture). Consequently E e^{-2aΛ}=e^{-2a}, and strict Jensen with EΛ≤1 gives Λ=1 a.s. This density-pin implication itself is already in the earlier degree-law component-density formula; (1) is the new finite quantitative inverse exposure. If the true native broad deficit and one actual fixed-phase rank-one stationarity are established, the new general Palm–Huber uniqueness passes to full weak Sine2. J2 still needs prelimit square-count UI.

## 3. Sine mixture: the same ONE positive ratio pins the density

If a tagged fixed-phase law argument instead proves that the actual weak limits are Sine-density mixtures with EΛ≤1, a SINGLE fixed positive ratio datum suffices; no separately chosen detector is needed. By the exact Sine1 formula in article §7 and scaling Sine_d(x)=d^{-1}Sine1,
  Z_d(a,b)=(b²e^{-2ad}−a²e^{-2bd})/(b²−a²), d≥0, 0<a<b.
This formula also appears in BGS TRACE2612 scalar mixture analysis. It is strictly decreasing (b>a), strictly convex on d>0 since
  Z_d''=4a²b²(e^{-2ad}−e^{-2bd})/(b²−a²)>0.
Strict Jensen gives E Z_Λ≥Z_1, with equality only Λ=1. Thus the same bounded positive ratio family used in stationarity can supply the native one-datum density pin via a limsup≤Z_1. This conditional combination is useful; do not infer sine mixture merely from observing the datum, or infer native stationarity from value equality.

A quantitative extension is immediate: define ε=E Z_Λ−Z_1≥0, tangent gap G(d)=Z_d−Z_1−Z'_1(d−1); G≥c_{a,b} min((d−1)^2,|d−1|), by strict positive curvature near one, positive linear slope at infinity, compact positivity off one. Then ε≥c(1−EΛ+E min((Λ−1)^2,|Λ−1|)). This is the same scalar tangent-gap structure as 01h Theorem15.2 conditional variance pin and the companion 17c detector. In the verified Sine-mixture class, the gauge-fixed local determinantal covariance derivative estimate from article Theorem15.2 (rank-one derivative of fermionic quasi-free state, repeated same rank-one derivative zero) yields local TV≤min{1,C_{a,b}(L+L²)ε}; it requires only replacing that article's q tangent gap by Z gap, not changing its operator argument. No TV conclusion for arbitrary weak limits outside the mixture class.

**Status:** exact publication proof verified and transported with correct normalization, no unsupported native estimate. Primary source locator printed pp.24–25 Thm15.1, pp.26–28 Thm15.2; the fixed-phase uniqueness and its tagged extension are separate new sources.
