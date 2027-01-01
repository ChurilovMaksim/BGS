# Actual split-cycle Beta–Schur compensation in the Haar rank-one phase curvature: Heisenberg threshold

**Literal and precise scope.** Main fa83288b, original N=41^n, fixed τ=10^-80, true all-lap W6 and original one-body trace. We use the return-free chart construction and complete actual connector analytic theorem in sibling `signed_cycle/native_return_free_complete_partner_all_order_Beta_Schur_resummation_superlinear_positive.md`, and its geometry-audited predecessor `native_return_free_mesochart_complete_physical_partner_cycle_sign_compensation.md`. The new physical sector is not merely another selected pair: one shore is one true primitive orbit of total clock m, the other shore is an ORDERED PAIR of genuine distinct primitive orbits whose lengths sum to m. This is precisely the triple trace product in the second derivative of an actual fresh Haar rank-one phase reflection. Complete signed split-cycle chart integrals have an analytic Beta–Schur resummation with opposite leading sign to the complete one-cycle partner. The combined phase curvature of these selected sectors changes sign at t=m/N=1, with exact leading cancellation there and a positive subleading residual. It does NOT prove vanishing of the complete phase curvature, of any full nonzero phase Fourier coefficient, or BGS universality. The result localizes an actual cross-order sign mechanism and its remaining complement.

## 1. Exact finite phase curvature and physical triple-trace interface

For arbitrary U∈U(N), Haar unit vector v independent of U, P=vv*, V_φ=exp(iφP)U, write p_m=Tr U^m. Differentiating the product at φ=0 (cyclic trace combines m insertions at each separation) gives

    p_m'(0)=i m v*U^m v,
    p_m''(0)=−m Σ_{d=0}^{m−1}(v*U^d v)(v*U^(m−d)v).

The exact Haar two-quadratic-form identity E[(v*A v)(v*B v)]=(Tr A Tr B+Tr AB)/(N(N+1)) gives

    ∂²_φ E |Tr V_φ^m|² |_(φ=0)
      = 2m/[N(N+1)] [mN−N|p_m|²−Re(bar p_m Σ_{d=1}^{m−1}p_d p_(m−d))].    (1)

Thus with P_m=|p_m|²/N² and C_m=Re(bar p_m Σ p_d p_(m−d))/N³ the normalized curvature is

    ∂²_φ E |Tr V_φ^m/N|² |_(φ=0) = 2m²/[N²(N+1)] − [2m/(N+1)] (P_m+C_m).   (2)

Both P_m,C_m are actual signed orbit sums when expanded by W6; C_m is a genuine mixed neutral triple with two clocks on its lower shore. The first-derivative ensemble pair balance is zero universally (mean p_m'=i m p_m/N), whereas (1) is the first nontrivial curvature. It is not a stationarity assertion and not a bounded microscopic ratio equation.

## 2. General split-cycle character sum

Fix σ=(1 … k). As in the sibling, for real proper-cycle weights Z_l with Z_1=0, define

    S_k=Σ_{π full k-cycle} ∏_{γ cycle(σ^−1π)} Z_|γ|.

Define the NEW signed weighted class sum over two cycles with their order distinguished:

    T_k=Σ_{π with exactly two cycles C_1,C_2, ordered} |C_1| |C_2| ∏_{γ cycle(σ^−1π)} Z_|γ|.     (3)

Z_1=0 automatically excludes every common directed edge with σ. Frobenius expansion and class convolution as in the sibling leave only hook partitions λ_r=(k−r,1^r). For ordered cycle lengths a,b=k−a, there are k!/(ab) ordered cycles with those lengths; this remains true when a=b (the two assignments of identical-size cycles are both included). Their weighted class sum therefore has the same k! prefactor for every 1≤a≤k−1. For a hook, the standard exterior-power character polynomial on the standard permutation representation is

    Σ_{r=0}^{k−1} χ_λr(a,b) t^r = (1−(−t)^a)(1−(−t)^b)/(1+t).

This follows from the eigenvalues of the permutation matrix on the two cyclic blocks after removing exactly one trivial representation. Since χ_λr(σ)=(-1)^r, the product χ_λr(σ)χ_λr(a,b) equals 1−1_{r≥a}−1_{r≥b}; the term of degree a+b=k cannot contribute. Summing a=1,…,k−1 gives k−1−2r. The exact character formula is therefore

    T_k = k! Σ_{r=0}^{k−1} (k−1−2r) s_λr(Z)/binom(k−1,r).    (4)

Let A_k=S_k/[k(k−1)!], B_k=T_k/[k²(k−1)!]. In the notation of the sibling H(z)=exp(Σ_{l≥1} Z_l z^l/l). The hook kernel and beta integral used there give

    G(z)=Σ A_k z^k=∫_0^1 [H(z(1−u))/H(−zu)−1]du,
    G_1(z)=∫_0^1 (1−2u)[H(z(1−u))/H(−zu)−1]du.              (5)

Under the beta weight proportional to u^r(1−u)^(k−1−r), the mean of u is (r+1)/(k+1), hence (k+1) E(1−2u)=k−1−2r. Thus exactly as finite coefficient identities,

    B_k=(k+1)[z^k]G_1(z),
    Σ_{k≥1} (B_k/k)z^k=G_1(z)+I_1(z),
    I_1(z)=∫_0^z G_1(s) ds/s.                              (6)

The integrand at zero is removable since G_1(0)=0. These equations compare full-cycle and weighted two-cycle class sums with their exact signs. They are not sums of arbitrary relative permutations; cycle-type constraints are essential. In the actual analytic disk from the sibling all series converge and |B_k|≤C(k+1)e^(C D_c) r_0^−k by Cauchy. The low k=1,2 terms can be added/removed in later series at polynomial-in-D_c cost, negligible relative to the selected exponential rate below (Z_1=0, A_1=A_2=0, B_2=Z_2/2=O(D_c)).

## 3. Physical split partners are once counted, with exact duration weights

Use exactly the sibling chart packing, its kept fine cells with collars, intrinsic long-run/cut recovery, and k∈[3,K_N], K_N=floor(A R²), R=loglog(N+10), D_c≍R². For m/N in a fixed compact positive interval C (canonical band admissible, also intervals containing t=1), use ALL source durations d_i≥L=ceil[(1−ε)m/k], Σ d_i=m, s=m−kL=εm+O(k), with ε small fixed. Thus each d_i≫√N and the uniform exponential source/collar transfer is unchanged. For the upper order σ take one genuine primitive shadow. For each lower permutation with two cycles and no common edge with σ, take one true primitive periodic shadow separately on each cycle, in the ORDER indicated by the assignment in (3). Both periods l_1=Σ_{i∈C_1}d_i and l_2=m−l_1 are ≥d_*≫√N. A singleton lower cycle is allowed (the original true source orbit); the other shore still has a noncommon seam on both sides by the proper-color rule.

Here are details of the extension of exact physical recovery, which matters because this is now a triple rather than a pair. The original source-goodness predicate excludes all nonaligned length-J0 false matches on distinct sources and distinct offsets of one source, J0=ceil√N. Hence on each lower cyclic shadow no nontrivial within-orbit reroot can give an entire long match: every source appears exactly once in that cycle. Each lower orbit is primitive. The two lower geometric orbits are distinct: if their periods differ they cannot be identical primitive orbits; if their periods coincide, an identification modulo cyclic shift would compare long pieces of disjoint source lists, contradicting source-goodness by tracking each true source at O(Δ). The upper orbit is likewise distinct from each lower orbit (periods differ).

Apply the same intrinsic comparison of the upper orbit with EACH of the two lower orbits. At aligned source interior dates its two targets match within the close threshold except for D=O(log R) endpoint collars, and at its incoming/outgoing seam the actual distance is ≥c ε_gap because the predecessor/successor cells are distinct. These facts are independent of whether the lower permutation has one or two cycles: they are the isolated local seam estimates with minimum duration d_*; a singleton lower cycle just has its own source as predecessor/successor. A comparison run ≥5J0 cannot contain solely wrong-source/offset dates by the same partition argument in the sibling: this remains valid if a lower comparison crosses its periodic seam, since that seam is simply one of its block partitions and each block is much longer than 5J0. A matched aligned source fixes the relative cyclic shift on the whole block, and its own seam dates prevent the run crossing its endpoints. Therefore the list of long runs across BOTH upper-to-lower comparisons consists of exactly one per common source. Corresponding cuts are recovered within D. The return-free enlarged union of chart balls excludes any alternative cuts at different dates within 2D+O(1) and excludes distinct charts at coincident cuts. Thus all exact durations, source-root tuples and color labels recover just as in the sibling; choosing the upper starting seam leaves exactly k cyclic relabelings. Ordering the two lower orbits in the triple is precisely the ordering counted in (3); there is no further quotient even if l_1=l_2. The rooted rotation factor is now m l_1 l_2 rather than m². This is the actual multiplicity of the primitive trace coefficients in the original convolution over d.

For the local physical product, the isolated connector phase, amplitude and corrected feedback telescope PER CYCLE (TRACE1486 Eq. (1)–(3) and the original exact isolated-defect telescope). Apply the per-cycle formula separately to the two lower cycles and multiply. Every source occurs exactly once on each grouped shore, so source actions and feedbacks cancel, source half densities combine to the same positive weight and upper/lower connector product is exactly the same product-area kernel integral for the two permutations as in the sibling. Endpoint gauge terms telescope in EACH closed cycle, with no orientation change. The true winding-refined principal phase remains this same prequantum holonomy by the one-step calibration in `native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md`, Part III §1 (one-step unit phase raised to total period). The exact W6 formula in `physical_micro_logdet_covariance_signed_protected_20261204.md`, §1, has common scalar ζ_N^m, i.e. genuinely multiplicative over clocks; it cancels in ̅p_m p_l1 p_l2 because l1+l2=m. This check is essential and would not follow from a generic 'common phase at a fixed clock'. The real-Planck first phase jet and half-density comparison are the same uniform per-orbit expansion as in the literal W6 transfer of the sibling: all lower periods ≥d_* and ≤m, the total matched number of dates is m, the difference of the summed first jet along the grouped shores is O(kΔ^γ+m e^(−c d_*)), and the factor h_N=1/(2πN) multiplies it. Both lower corrected feedback telescopes sum the same k seams. The relative modulus correction O(m/N²+e^(−c d_*)) is still O(N^−1). Thus the genuine W6 triple coefficient, in the real opposite-charge product, differs from the corrected local integrand by the same O(N^−1+o(1)) relative modulus budget as the balanced pair. No wavelength-varying twist or independent phases are used. The needed uniform expansion for sublinear lower clocks is the all-time real-h graph/sector expansion, not a new long-time Egorov estimate.

The positive source-area transfer error and goodness bounds remain uniform: here the number of ordered lower two-cycle choices is at most k·k! (instead of (k−1)!), so the crude total choice entropy is still exp(O(K log N))=exp(o(√N)); each of the k sources is transferred independently against the same fixed-order local connector marks. The summed absolute physical contribution per chart and clock is at most N^−1+o(1): the product-area absolute integral ≤C^k Δ^(2k) over the disjoint proper cells, duration count ≤m^(k−1)/(k−1)!, ordered split choices ≤k·k!, and rooted normalized triple factor m l1 l2/(kN³) ≤C/k. The resulting per-chart bound is N^−1 exp(O(K log R))=N^−1+o(1). The corresponding normalized corrected/W6 error is N^−2+o(1) per chart per clock, even after the two lower cycles are included. Summed over ≤CN charts this is N^−1+o(1), negligible compared with the resummed sign magnitudes. This is a relative comparison only on these physically once-counted common-source triples, not a transfer of arbitrary trace products.

## 4. Exact symmetric duration average and closed generating functions

Let n_(m,k)=binom(s+k−1,k−1) be the number of allowed duration lists. For any two different labels i,j, the uniform composition of s over k nonnegative integers has E r_i=s/k and E r_i r_j=s(s−1)/(k(k+1)). These follow by differentiating the generating product (1−z)^−k with one or two separate marked coordinates, or elementary stars-and-bars. Since d_i=L+r_i,

    E d_i d_j = (m²/k²)[1−s(s+k)/(m²(k+1))].               (7)

For lower cycle sizes a,b, the sum of l1 l2 over all durations is exactly ab n_(m,k) E d_1 d_2: the subsets are disjoint, so only distinct-label products appear. This exact exchangeability is why the weighted character identity (4) applies even though lower physical periods vary independently with the durations.

Write t=m/N and z=εt. For a fixed selected chart let P_(m,c) be its actual selected single-cycle contribution to P_m of (2) (unweighted per clock). Let C_(m,c) be its actual selected ORDERED split triple contribution to C_m. The count factors just proved give, up to N^−2+o(1) per chart errors (and higher-order Cauchy tails below),

    P_(m,c)= Σ_{k=3}^K [m²/(kN²)] n_(m,k) N^−k S_(k,c),
    C_(m,c)= Σ_{k=3}^K [m/(kN³)] n_(m,k) E(d_1d_2) N^−k T_(k,c).      (8)

There is exactly one factor of m for the full upper trace and the two genuine lower period factors, not two independent spatial origins. The real part sign needs no extra factor because the completed connector sum is real (opposite orientation conjugates the product). Using S_k=k(k−1)! A_k, T_k=k²(k−1)! B_k and (7), this becomes

    P_(m,c)=(t²/N) Σ_{k=3}^K A_(k,c) ∏_{j=1}^{k−1}(s+j)/N,
    C_(m,c)=(t²/N) Σ_{k=3}^K (t/k) B_(k,c)
                     [1−s(s+k)/(m²(k+1))] ∏_{j=1}^{k−1}(s+j)/N.       (9)

All durations retained are balanced-fraction lists, not unrestricted free duration. As in the sibling, the product equals z^(k−1)[1+O(K²/N)]; and the bracket equals 1−ε²/(k+1)+O(K/[N(k+1)]) uniformly since s=εm+O(k). Both replacements have absolute cost N^−2+o(1) per chart after Cauchy coefficient bounds on the actual analytic disk (K=O(R²)). Truncating k>K costs N^−1 exp(−cD_c) when A large, and restoring omitted k=1,2 costs at most N^−1 O(D_c) for the split (pair low terms vanish). Thus (6) gives the complete analytic resummation

    P_(m,c) = (t²/(N z)) G_c(z) + N^−1 O(e^(−cD_c))+N^−2+o(1),
    C_(m,c) = (t³/(N z)) [G_(1,c)(z)+(1−ε²) I_(1,c)(z)]
                                    + N^−1 O(D_c)+N^−2+o(1).       (10)

The omitted split low term and signed tail are included in these errors. The conjugate phase convention only conjugates the real sums, not their sign. All heights and physical clocks are kept fixed as specified, and ε is chosen so z lies in the proven small disk, never continued to free-duration z=t>1.

## 5. Genuine relative cancellation at the Heisenberg threshold and sign above/below

The sibling proves uniform analytic convergence on a fixed disk:

    D_c^−1 log H_c(z) → h(z)=z−log(1+z+z²).

On a compact positive z interval in a sufficiently small disk define

    g_c(z,u)=D_c^−1[log H_c(z(1−u))−log H_c(−zu)],
    g(z,u)=h(z(1−u))−h(−zu).

The real analytic branches and derivatives converge uniformly in z,u by Cauchy on the smaller disk. As in the sibling, g is strictly increasing in u on [0,1] and its endpoint g(z,1)=z+log(1−z+z²)>0 is strictly increasing in z. Its derivatives at u=1 obey the exact identity

    g_u(z,1)=z²(1+z)/(1−z+z²) = z g_z(z,1)>0.             (11)

Let D=D_c. The endpoint Laplace limit (uniform on fixed positive z intervals) gives

    G_(1,c)(z)/G_c(z) → −1,
    D [G_c(z)+G_(1,c)(z)]/G_c(z) → 2/g_u(z,1),
    D I_(1,c)(z)/G_c(z) → −1/[z g_z(z,1)].                (12)

For full rigor in this use of uniform log convergence: on compact z intervals, ∂_u g_c is uniformly bounded above and below by positive constants, so changing v=D(1−u) and dividing by exp[Dg_c(z,1)] reduces both moments to dominated exp(−c v) integrals, with endpoint derivative convergence. G+G_1=2∫(1−u)exp[Dg_c]du−1, while G=∫exp[Dg_c]du−1; the constants are negligible. For the integral I_1 near z, change also q=D(z−s), since ∂_z g_c>c near u=1 and s on a positive compact interval; both variables have uniform exponential domination there. Terms with u away from 1 or s≤z−η are exponentially negligible by compact gaps in g. Near s=0 the uniform analytic bound |log H_c(s)|≤C D |s|² (Z_1=0, Cauchy estimate) controls ∫G_1(s)/s by a polynomial times exp(CDδ²), with δ chosen small enough that this exponent lies below the minimum positive endpoint g(z,1). This supplies the missing small-s integrable bound and avoids relying on unquantified o(D) errors near the endpoints. The two-variable dominated limit gives the third equation of (12), including the density factor 1/z. No convergence rate of g_c derivatives beyond uniform convergence on compact sets is needed.

Equations (10)–(12) give uniformly over the actual selected charts and fixed positive t intervals,

    C_(m,c)/P_(m,c) → −t,                                  (13)

and in fact

    D_c [(P_(m,c)+C_(m,c))/P_(m,c) − (1−t)]
              → t(1+ε²)/g_u(εt,1)>0.                     (14)

At m=N (t=1) the two genuine selected signed sectors cancel to relative order D_c^−1, with a strictly POSITIVE subleading coefficient for P+C. For fixed t>1 their sum has a strictly negative leading sign (1−t)P, while for fixed 0<t<1 it is positive. Consequently their contribution to the actual Haar-reflected normalized pair phase curvature in (2) has the opposite leading sign and crosses threshold at the Heisenberg time. On the canonical t∈[5/4,7/4] band, the mixed split sector is genuinely negative, more than compensates the positive complete balanced pair class, and the selected curvature from the minus sign in (2) is positive. The chart packing number ≥cN/R^C and log G/D→g(z,1)>0 make the magnitudes superconstant per clock. At t=1 the residual P/D is still superconstant over all charts; (14) is a relative cancellation, not evaluation of that curvature to zero.

This sign mechanism is cross-order: one cannot directly cancel two terms of different polynomial degree in U except in an actual perturbation identity such as (1). We have supplied precisely that identity and both once-counted physical families. It does not show that they exhaust either primitive sum, that the remaining signed terms have any particular sign, or that complete phase curvature is small. A nonzero phase Fourier coefficient of a bounded microscopic ratio cannot be inferred merely from a finite phase derivative of an unbounded pair; nor can phase-flatness be inferred from this selected cancellation. The native closed weak law and J₂ remain open.

## 6. Additional unconditional per-clock sign compensation from unitarity (same selected pair class)

Independently of (1)–(14), the maintained exact all-lap W6 formula p_m=Σ_{γ:dγ|m} X_{γ,m}, X=dγ Tr Tγ^(m/dγ), and positive diagonal pressure sum give

    N^−2 Σ_{γ≠η} Xγ,m bar Xη,m = |p_m/N|²−(m e^(mP_h)/N²+O(e^(−cm)))
                              ∈[−C/N,1]                    (15)

on fixed positive m/N bands, where |P_h|≤Ch² (see `native_w6_exact_scalar_pressure_matched_factorization.md` §2), so m e^(mP_h)/N²=m/N²+O(N^−2). This uses exact equality, not the desired bounded J₂. The complete per-clock selected pair subtotal Σ_c P_(m,c) from (10) is positive and ≥c e^(c' R²)/R^C →∞ uniformly there. Therefore its actual complementary signed distinct-primitive sum equals

    −Σ_c P_(m,c)+O(1)                                        (16)

at EACH physical clock, i.e. relative cancellation to 1−O(R^C e^(−c'R²)) without a BGS premise. Repeat laps cannot generate that compensation: the aggregate repeated primitive amplitude is O(1), since r=2 uses d Σ|αγ|²≤C, while r≥3 costs q^((r−2)d)≤q^(m/3) and there are at most m divisors. Its cross with the entire primitive amplitude O(N) and its own squared terms cost O(1/N) after normalization, even in absolute aggregate bound; repeat-positive-diagonal terms are exponentially small. Thus (16) necessarily occurs among the genuine remaining exact-period-m distinct geometric primitive pairs. This is a concrete per-clock signed obligation, not a geometric identification of the negative complement. It illustrates how exact unitarity already forces cancellation of the superlinear selected class, regardless of the conjectured bounded integrated canonical value; the new split-cycle theorem (13)–(14) identifies an additional specific negative family in the ACTUAL different-order phase curvature, not in that pair complement itself.
