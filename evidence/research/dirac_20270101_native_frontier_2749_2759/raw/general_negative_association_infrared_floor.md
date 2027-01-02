# Universal positive infrared slope floor for all stationary negatively associated point processes on the line

**General theorem, not native convergence.** Let P be any stationary simple point process on R of intensity one, negatively associated on disjoint bounded sets: bounded increasing functions of the restricted configurations on disjoint domains have nonpositive covariance, with the usual approximation extension to finite second moments. No determinantal, fermionic, translation-ergodic, insertion-tolerant, or mixing assumption. Its diffraction including self pairs has form δ₀+S(t)dt for a continuous even S≥0. In the Fourier convention exp(2πitx),

    β(η)=η⁻²∫₀^η S(t)dt ≥ 1/10000,         every 0<η≤1/16.             (1)

The same bound holds for every classical mixture of such stationary unit-intensity processes, even if the mixture itself is not negatively associated. In particular S(t)=o(|t|) is impossible. Bounded count variance at all window lengths is also impossible. Neither the optimal constant nor classification of equality at any scale is asserted. The constant here is explicit but deliberately nonsharp. This floor is separate from the sharp scalar-Slater one: forgetting matrix-valued fermionic colors can preserve the exact unit infrared slope without yielding Sine₂, as the counterexample at the end shows.

## 1. Positive pair deficit and all-scale comparison at the selected low bandwidth

For disjoint bounded A,B, NA gives E C(A)C(B)≤|A||B|. On a bounded window, partition by successively refined dyadic cells and sum only cross-cell pairs. Simple distinct labels are eventually in different cells. Monotone convergence bounds the full compact factorial moment by its independent-density value and gives finite count second moments. More generally on disjoint rectangles the ordered pair measure is dominated by Lebesgue product, hence on the entire off-diagonal by a monotone class (countably partition it into disjoint dyadic rectangles locally). There is no diagonal factorial mass by simplicity. Stationarity in first coordinate gives the reduced pair law ρ₂(t)dt with 0≤ρ₂≤1 almost everywhere. Write h=1−ρ₂, even nonnegative. Then

    Var C([0,L])=L−∫(L−|x|)_+ h(x)dx ≥0.

Divide by L and send L→∞ by monotone convergence, giving ∫h≤1. Thus the full pair diffraction is δ₀+S(t)dt with

    S(t)=1−ĥ(t) = ε₀+∫(1−cos(2πtx))h(x)dx,       ε₀=1−∫h≥0.         (2)

The atom δ₀ is the Fourier transform of the disconnected constant pair density, while the self-pair gives the one in S. Furthermore for any nonnegative square-integrable compact test g, variance ξ(g)≤||g||₂² by the nonnegative h.

Put A=η⁻¹∫₀^η S=ηβ. For real y,

    1−sin(2π y)/(2π y) ≥ ½ min(1,y²).

For |y|≤1/π integrate 1−cos(2π y u)≥2(2π y u)²/π² over u∈[0,1]; for |y|≥1/π the sine quotient is at most 1/2. Integrate (2) over t∈[0,η]; this yields ∫h(x)min(1,(ηx)²)dx≤2A. Also for all t,x, 1−cos(2πtx)≤2π² min(1,(tx)²). Comparing the two min functions and retaining ε₀ gives

    0≤S(t)≤4π² A max(1,(t/η)²),        ∫_{|x|≥1/η} h(x)dx≤2A.        (3)

Thus a very small selected mean ramp controls both smooth large-window variances and the covariance of separated ramps, not merely a punctured value at t=η.

## 2. Integer plateau and the two incompatible phase relations

Set L=1/η and φ(x)=min(1,(2−|x|)_+), i.e. height-one plateau on [−1,1], linear ramps outside up to ±2. Let φ_L(x)=φ(x/L). Parseval and (3), with ||φ||₂²=8/3, ||φ′||₂²=2, give

    Var ξ(φ_L) ≤ 4π² β ∫(1+u²)|φ̂(u)|²du
                 = ((32π²)/3+2) β <110 β.                          (4)

No count-variance approximation or smoothness of h is used. The Fourier variance identity follows directly by integrating the finite signed covariance δ₀−h dx against the autocorrelation of φ_L; the piecewise-linear φ is in H¹.

Write F_L for the left ramp supported in [−2L,−L), G_L for the right ramp in (L,2L], each nonnegative, maximum one, and their sum plus the central interval indicator equals φ_L up to endpoints of zero intensity. Put A_L=ξ(F_L), B_L=ξ(G_L), U=e^{2πiA_L}, V=e^{2πiB_L}. The central interval count is an integer; therefore exactly UV=e^{2πiξ(φ_L)} almost surely. By (4), comparing the latter to the phase of its mean,

    |E UV| ≥ 1−2π sqrt(110 β).                                       (5)

We now bound the same expectation from above without any phase mixing hypothesis. Let r_L(x)=min(1,max(0,(x+2L)/L)); then F_L=r_L−1_{x≥−L}, up to harmless endpoints. Translate the observation by δ=1/2. The difference of F_L is the nonnegative function d(x)=r_L(x+δ)−r_L(x), minus an integer jump indicator on the interval crossing −L. Exactly ∫d=δ and sup d≤δ/L, so Var ξ(d)≤δ²/L by §1. The integer jump gives no phase. Hence, denoting spatial shift by T_δ in the convention that arguments increase,

    E|U(T_δ ξ) − e^{2πiδ} U(ξ)| ≤2π E|ξ(d)−δ|≤2πδ/sqrt L.

Stationarity and e^{2πiδ}=−1 give |EU|≤π/(2sqrt L). The reflected argument gives the same bound for |EV|. This is an approximate half-unit phase relation for each one-sided ramp, independent of the global integer geometry and of ergodicity.

To bound their covariance, use this direct consequence of NA: for nonnegative square-integrable real variables A_L,B_L that are increasing functions of disjoint restrictions, and complex Lipschitz f,g,

    |Cov(f(A_L),g(B_L))| ≤ Lip(f)Lip(g) [−Cov(A_L,B_L)].               (6)

Indeed for nonnegative arguments write each centered function as the integral of its a.e. derivative times the centered upper-threshold indicator. Every cross-threshold covariance is nonpositive by NA. Integration and the corresponding exact formula for Cov(A_L,B_L) give (6), by truncation and integrability of the absolute scalar indicator-covariance integral. The covariance convention here has no conjugation, exactly as needed for UV. The pair formula and the 2L separation of the two domains give

    −Cov(A_L,B_L) ≤ L ∫_{|x|≥2L}h(x)dx ≤2 L A=2β.

Consequently

    |E UV| ≤ π²/(4L)+8π² β ≤ 5/(2L)+80 β.                            (7)

Combine (5),(7). If L≥16 and β≤1/10000, the left lower bound is >1/3 and the right upper bound is ≤5/32+.008<1/3, contradiction. This proves (1), with the Fourier normalization fixed. No FKG assumption on the complex phase functions is used; (6) is the threshold-derived inequality, not a naive application of NA to nonmonotone tests.

For mixtures all component intensities are one, so pair deficits and diffraction are averaged with no additional zero atom. Apply (1) componentwise. If number variance were bounded, (2) and the large-window count formula first force ε₀=0 and then ∫|x|h<∞ by monotone convergence. Now S(t)/|t|→0 by dominated convergence in (2), since (1−cos(2πtx))/|t|≤C|x| and pointwise tends to zero. This contradicts (1). In fact S(t)=o(|t|) would directly make β→0. This quantitative argument requires neither the general lattice-periodicity theorem for bounded number variance nor an assumption of statistical mixing.

## 3. Native deterministic consequence and a sharp caution

Consider any deterministic N-level arrays with common origin, in particular the literal zero-character U_N on the 41 tower. Let p_m=Tr U_N^m and β_* = liminf_{η↓0}limsup_{N→∞} (η² N²)^−1 ∑_{m=1}^{⌊ηN⌋}|p_m|². If β_*<∞, the less-scaled dimension-first B from TRACE2605 vanishes, and that theorem without Ward assumptions gives square-count UI, full pair diffraction and no hidden pair defect on every converging weak subsequence. If at least one such subsequential weak law is a mixture of stationary unit-intensity simple NA processes, its continuous structure factor identified above obeys (1). For each fixed η convergence of the full diffraction on [−η,η], subtracting the literal unit zero atom, transfers the budget bound; thus β_*≥10^−4. Contrapositively a smaller actual low-frequency budget would exclude *every* such NA-mixture weak subsequential law. This statement remains conditional on the actual budget if applied to U_N. Sine₂ would give β_*=1/2; no such value is established.

**Boundary counterexample even at the exact Sine slope.** Let v(p)=(cos θp,sin θp) with fixed θ∈(0,π/2], and consider the matrix symbol P(p)=v(p)v(p)* for p∈[0,1], zero elsewhere, on R×{1,2} with Lebesgue times counting measure. The translation-invariant positive contraction is a projection; its DPP exists by the usual locally trace-class contraction construction. Forget the internal color, retaining locations. It remains simple (joint two-point position density absolutely continuous) and NA (disjoint spatial sets have disjoint preimages in colored space). Its intensity is exactly one and its structure factor is

    S(t)=1−(1−|t|)_+ cos²(θ t)=|t|+O(t²).

This follows directly from pair determinants summed over the colors and Plancherel, since Tr[P(p)P(p+t)]=cos²(θt) on the support overlap. Nonetheless its factorial pair density at zero separation, by continuity, is

    ρ₂(0)=1−Tr[(∫ P(p)dp)²] >0.

The integrated positive matrix has trace one and two strictly positive eigenvalues, since v(p) spans both dimensions on positive-measure subsets. Sine₂ has ρ₂(0)=0. Thus the two laws differ. The exact ramp coefficient and NA alone do not characterize sine; the scalar one-profile closure theorem needs its actual scalar structure (or an additional internal-channel pin). The projection process above is a genuine comparison law, not an actual BGS assertion. Its color degree is finite (two), so escape of carrier frequencies is not the reason for this obstruction.

**Literature context.** The covariance representation and determinantal NA input are standard (Lyons, *Determinantal Probability: Basic Properties and Conjectures*, 2014, arXiv:1406.2707, Thms 3.7–3.8). Bounded count variance and one-dimensional translational periodicity are known in the hyperuniform literature; no first periodicity claim. Here the explicit selected-band lower bound is obtained directly for every stationary simple NA process and every sufficiently small η from a separated integer plateau and its two phase ramps. No literature priority assertion, or a full BGS result, is made.
