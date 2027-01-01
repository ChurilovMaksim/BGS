# Actual corrected lift: uniform arbitrary-central-contraction Feshbach bridge for complete marked return determinants

**Native scope and precise advance.** Let U_N be the literal fixed odd quantum propagator and E_N the already proved trace-class corrected lift TRACE765 (`mathematics/fixed-map/physical_native_corrected_prequantum_bridge.md`, §§B,D–G). For EVERY physical contraction Q on C^N, not only a fixed number of insertions, apply the exact central lift Q^sharp=Q⊗I to every step. The resulting complete corrected marked determinant reduces by a fixed vacuum Feshbach block to the physical determinant of Q U_N, with an analytic transverse factor and an additive O(N^-1/2) weighted ℓ² trace error at Heisenberg clocks. For Q=I−E, E a genuine soft positive Husimi aperture of subpower Tr√E, this gives the pressure-free Hardy return cap for the COMPLETE corrected central-marked geometric library, with absolute o(1) transfer of its compact-band trace-square energy. The marked geometric library uses exact Weyl translation insertions on the corrected lift, NOT ordinary scalar multiplication by a base aperture, so no equivalence to the previous unmarked or scalar-color selected W6 excess profiles is claimed. This is a true arbitrary-number-central-mark extension of fixed-r TRACE766; no false fixed-mark remainder multiplied m times.

## 1. Uniform transverse inverse on a disk larger than one

Use the exact packet Hilbert tensor H_0=C^N⊗H_perp (H_perp here includes the whole transverse/vertical packet space). The guiding factor is ordinary physical ℓ². Let J:C^N→H_0 be the bounded vacuum embedding, C:H_0→C^N the bounded vacuum evaluation; CJ=I and P0=JC oblique projection, P1=I−P0. (Do not assume P0 orthogonal.) Both commute with any Q^sharp in the sense it preserves their ranges, CQ^sharp=QC and Q^sharp J=JQ. Work with the uniformly bounded decomposition H_0≃C^N⊕ker C, where inverse sends (v,w) to Jv+w. Fredholm determinants are invariant under this bounded similarity.

TRACE765 §D establishes the uniform polynomial expansion on H_0

    A(ζ)=Σ_(j=0)^3 ζ^j E_j,    ε=N^-1/2,
    ||E_N−A(ε)||≤C ε⁴,                                  (1)

with coefficient op bounds uniform N. The constant coefficient E_0 is a tiny fixed-τ perturbation of U_N⊗D⊗D_v, NOT necessarily block-diagonal along P0. The bare complement powers on ker C are bounded by C0 λ^-m (C0=10^12 suffices in stated packet norm), since (D⊗D_v)^m−JC has this bound. E_0 bare comparison error is ≤10^44 τ=10^-36 by the actual §D kick bound. The fixed oblique projection norms are controlled by the same uniform Gaussian constants; alternatively absorb them in the bare resolvent ceiling used in §F. For Q contraction, define

    A_Q(ζ)=Q^sharp A(ζ),     A_Q=Q^sharp E_N,
    T_Q(ζ)=P1 A_Q(ζ) P1|ker C,   T_Q=P1 A_Q P1|ker C.

At bare coefficient the transverse operator is (QU_N)⊗D_1, with powers bounded C0 λ^-m since QU_N contraction. Thus its resolvent (I−z T_bare)^-1 bounded on |z|≤r0=3/2, by the geometric series (λ>5). The actual tiny perturbation (1e−36) times the fixed resolvent/projection ceilings of TRACE765 is much smaller than one, as in its §F proof at |w|=1/2. Therefore choose one fixed ζ-circle radius ρ>0 sufficiently small, using uniform bounds of E_j, so

    sup_(||Q||≤1, |ζ|≤ρ, |z|≤r0) ||(I−z T_Q(ζ))^-1||≤C. (2)

This also holds for actual T_Q by (1), for large N. To avoid endpoint analyticity wording choose r0=3/2 inside the original safe disk below 2. All constants independent of Q, rank, opacity, mark Fourier support and periods. T_Q is trace class as compression of E_N. Its analytic determinant has no zeros on this disk. Coefficient A(ζ) need only be bounded for the next argument; no determinant of A(ζ) is used before returning to actual trace-class E_N.

## 2. Feshbach cancellation of all low transverse orders, uniformly Q

Define the physical N×N effective block

    F_Q(z,ζ)=C A_Q(ζ) J
         + z C A_Q(ζ) P1 (I−z T_Q(ζ))^-1 P1 A_Q(ζ) J.    (3)

In the oblique decomposition this is ordinary Schur complement. It is analytic in (z,ζ), bounded uniformly on |z|≤r0, |ζ|≤ρ by (2). For small |z|, inverting block matrices gives exact compressed resolvent

    C (I−z A_Q(ζ))^-1 J = (I−z F_Q(z,ζ))^-1.             (4)

Now use TRACE766 §1 central-insertion vacuum identity (itself the exact scalar allocation cancellation of TRACE765 §E): for every individually fixed integer m≥0 and ANY bounded chronological central matrices inserted at arbitrary dates, all projected transverse coefficients through order3 vanish except order0 equal to the exact physical chronological matrices. In particular with m copies of Q^sharp, it gives

    [ζ^j] C A_Q(ζ)^m J = δ_(j0) (QU_N)^m, 0≤j≤3.        (5)

Although its original constants for m marks need not be uniform in m, (5) is an EXACT formal coefficient identity for each m separately. On a common sufficiently small z disk, (4)'s series converges uniformly on |ζ|≤ρ by bounded A_Q(ζ) (uniform Q). Thus compare Taylor coefficients (Cauchy's integral or uniform geometric sum), obtaining

    [ζ^≤3](I−z F_Q(z,ζ))^-1 = (I−zQU_N)^-1.

Inverting the formal series (constant term invertible on this small disk) shows F_Q(z,0)=QU_N and coefficients 1,2,3 vanish there; divide by z away from0 and use analyticity at0. These equalities extend in z to the ENTIRE disk |z|≤r0 by ordinary analytic uniqueness applied to bounded matrix-valued F_Q. Cauchy in ζ and the uniform bound from (2),(3) then give

    sup_|z|≤r0 ||F_Q(z,ε)−QU_N|| ≤ C ε⁴.

Use actual A_Q in (3) and call its effective block F_Q(z). Uniform inverse via (2) and resolvent difference identity with (1) transfer the same bound to actual operator. Thus

    F_Q(z)=QU_N+R_Q(z),   sup_|z|≤r0 ||R_Q(z)|| ≤ C N^-2. (6)

**Important:** this proves a frequency-dependent effective physical block, not that A_Q's band spectrum can be separated from its transverse spectrum for arbitrary Q (QU may have eigenvalues anywhere in disk). No spectral annulus for marked contraction or near-contraction of full packet lift is needed. It also removes the concern E_0 differs from bare by constant tiny τ: the exact formal cancellation forces the Feshbach correction through degree3 to vanish, despite potentially nonzero E_0 off-diagonal blocks.

## 3. Exact determinant splitting and microscopic L² error

For actual trace-class A_Q, block determinant elimination on |z|≤r0 (T inverse exists) gives exactly

    det(I−zA_Q)=det_kerC(I−zT_Q) det_C^N(I−z F_Q(z)).     (7)

Unipotent off-diagonal elimination factors are finite rank with determinant1; hence Fredholm identity valid by trace-class approximation. This works even if the second determinant vanishes, but below we use a disk where it does not. Fix s>0 independent N, r=e^-s/N. For N sufficiently large depending s, ∥G_Q(z)∥≤(1−r)^-1≤2N/s for G_Q=(I−zQU_N)^-1, all |z|≤r. Consequently X=z G_Q R_Q has op≤C/(sN)<1/2. The second determinant factors exactly as det(I−zQU_N) det(I−X). In particular zero-free on |z|≤r. Use normalized analytic logs at0:

    log D_{A_Q}(z)=log D_{T_Q}(z)+log D_{QU_N}(z)+L_Q(z),
    L_Q(z)=log det(I−z G_Q(z) R_Q(z)).                    (8)

The elementary op bound gives sup|L_Q|≤C/s. Much stronger for energy, use |logdet(I−X)|≤2||X||_1 for ||X||op≤1/2 (convergent log trace series and trace norm submultiplicativity). By Schatten Hölder and (6),

    |L_Q(z)|≤2 ||G_Q(z)||_F ||R_Q(z)||_F
             ≤ C N^-3/2 ||G_Q(z)||_F.

Exact Parseval for finite matrix resolvent, contraction QU, and r=e^-s/N:

    ∫ ||G_Q(re^{iθ})||_F² dθ/(2π)
        = Σ_(m≥0) r^{2m} ||(QU_N)^m||_F²
        ≤ N/(1−r²) ≤ C N²/s.

Hence uniformly ALL Q contractions,

    ||L_Q(r·)||_{L²} ≤ C/(sqrt(s N)).                     (9)

This is the actual microscopic marked determinant bridge with additive vanishing square-root error; no m-dependent expansion. On any fixed compact m/N≤B, extract exact trace coefficients via trace-log germs at zero and (8),(9), use r^-m≤e^{sB}. For example

    Σ_(m≤BN) |Tr A_Q^m−Tr T_Q^m−Tr(QU_N)^m|²/m²
                ≤ C_{s,B}/N.                            (10)

No unsupported uniform pointwise fixed-m residual accumulated over Heisenberg time.

## 4. True soft aperture and pressure-free central marked geometric return cap

Let 0≤E≤I any physical positive aperture (later actual Husimi), Q=I−E. For Q_t=I−tE with 0≤t≤1 all contractions, (2) applies. TRACE765 D gives uniform positive radius gain of E_N on packet space. Factor it through two separated inclusions H_{δ2}→H_{δ1}→H_0, δ2>δ1>0, each tensor of guiding identity and transverse HS inclusion. Since E^sharp commutes with radius inclusions, write E^sharp E_N as product of these two inclusions each composed with (E^1/2)^sharp and the uniformly bounded gained-radius E_N map. Each weighted inclusion HS norm = sqrt(Tr E) times its fixed transverse HS norm. Schatten Hölder yields

    ||T_Q−T_I||_1 ≤ C ||E^sharp E_N||_1 ≤ C Tr E.         (11)

Oblique compression norms cost only constants. Since each transverse determinant zero-free |z|≤r0, integrate its exact t derivative (Fredholm trace log derivative), using uniform inverse (2):

    G_T(z):=log D_{T_Q}(z)−log D_{T_I}(z),
    sup_|z|≤r0 |G_T(z)|≤ C Tr E.                         (12)

Thus G_T analytic light factor, |[z^m]G_T|≤C Tr E · r0^-m. Let actual central corrected induced log G_lift(z)=log D_{A_Q}−log D_{A_I}. The exact soft physical log G_phys=log D_QU−log D_U satisfies the pressure-free cap

    ||G_phys||_{H²}≤C Tr sqrt E

from `spectral_positive/general_soft_Husimi_induced_return_Schur_and_Hardy_log_energy_cap.md` §§1–2 (proved for arbitrary soft positive apertures, all intermediate contractions). Subtracting (8) at Q and I gives EXACT relation

    G_lift(z)=G_phys(z)+G_T(z)+L_Q(z)−L_I(z).              (13)

Hence on any fixed high band m/N∈[a,B], a>0, the weighted ℓ² norm of the trace-difference sequence from corrected central induced log differs from physical one by at most

    C_w [N^-1/2 + (Tr E) sqrt(N) e^-c aN],               (14)

using (10) for two L, (12) for G_T, and normalizing each trace by N (m/N≤B). Therefore actual corrected central return trace-square energy satisfies uniform O((Tr sqrt E)^2+N^-1), and differs additively from physical return trace-square energy by O((Tr sqrt E+1)N^-1/2)+exp-small. For actual Husimi aperture from a union of sparse mesocharts of effective dimension D=O((log N)^C), the proven Gaussian analytic estimate Tr sqrt E≤C D yields ABSOLUTE o(1) energy transfer, with pressure-free bound O(D²). No large-m Gaussian action error sum over exponentially many orbits used. A single Planck aperture D=O(1) has uniform pressure-free bound and absolute transfer.

The geometric meaning is exact: any finite Q admits the finite mod-N Weyl expansion in the ordinary odd convention; on corrected lift every term W_d⊗I is the genuine translation mark of TRACE766 §1 with its exact scalar deck phase and vertical variables unchanged. For each fixed N,m, expand (Q^sharp E_N)^m as finite word sum over these marks. TRACE765 §G fixed-N graph trace and TRACE766 §2 apply to each translated-map word (the proof by real mark translations/heat factors holds for any finite m and number of marks; it is only the *uniform approximate band comparison* that formerly required fixed mark count). No absolute approximation over these words is made. Thus (13),(14) bound the complete signed central-marked *translated-trajectory* library with genuine actual soft-return interpretation, including all short/repeat marks. Central mark is NOT scalar base multiplication: in exact split base harmonic=e(d·x)→W_d⊗D_d while central mark is W_d⊗I. The scalar Gaussian color refinement of the signed peer is different; no contractivity of that full base-multiplied lift or equality of their selected geometric profiles is inferred. A further isolated seam comparison is needed to relate physical open-flight products to the central translated library; also nonunitary soft aperture is not self-inversive and cannot use the unitary finite triangle without a separate identity. The present bridge is a proved genuine whole-marked-determinant link, not the complete unmarked exponent/sign cancellation.

## 5. Direct SP prefix transfer to true soft physical exterior (any Q=I−E)

This independent simple consequence is useful for actual density escape. For contraction B=QU use A_v^B(z)=D_B(z)/D_B(cz), c=1−v, v=t/N (N>2t), and coefficients a_p^B. Same for U. For any eigenvalue |λ|≤1 and |z|<1,

    |1−czλ|²−c|1−zλ|²=(1−c)(1−c|zλ|²)≥0.

Thus c^{N/2}|A_v^B(z)|≤1 for arbitrary B contraction; U identical. Normalized analytic logs give log A_v^B−log A_v^U=G_phys(z)−G_phys(cz). For any complex X,Y, |e^X−e^Y|≤max(e^ReX,e^ReY)|X−Y| by segment integration. Apply, scale by c^{N/2}, angular L² Parseval at r=e^-s/N and Hardy cap:

    [Σ_(p≥0) c^N r^{2p}|a_p^B−a_p^U|²]^(1/2)
        ≤ sup_m r^m(1−c^m) ||G_phys||H²
        ≤ C (t/s) Tr sqrt E,                             (15)

since 1−c^m≤tm/N and max_{x≥0} x e^-sx=1/(es). In particular for p≤δN choose s=1/δ and r^{2p}≥e^-2. This gives

    [Σ_(1≤p≤δN) c^N |a_p^B−a_p^U|²]^(1/2)
                       ≤ C t δ Tr sqrt E.                (16)

Constant p0 same1. For fixed Planck aperture D=O(1), the SP extra-zero atom/density escape detector c6cc40b6 transfers UNCHANGED to the physical soft exterior, without assuming that exterior has a unitary spectrum or a stationary local law. More generally use a δ-dependent family of apertures with Tr√E=o(1/δ), uniformly N at each δ; order fixed δ then N→∞ then δ→0. Thus one may prove the same positive SP low-prefix vanishing on a genuinely damped exterior if that bound is accessible. This does not claim damped spectrum automatically has the bound; localized finite-rank apertures can leave huge exact or approximate dark eigenspaces on nonnative clustered comparators. It also does not evaluate the actual mixed small-clock density slope c123d953. The exact marked determinant and SP transfer are separate rigorous inputs toward that native step.

## Independent-form finite checks and precise boundary

`verify_all_clock_central_marked_feshbach.py` SHA `5560e026dc1872dc1553764c0dd8a40315eddc8b10ce08db4b865e779b88d0f9` uses a rational finite vacuum model with NONZERO constant outer-to-transverse and transverse-to-outer blocks, but all closed excursions require two ζ² edges, so exact formal vacuum coefficients through3 vanish for arbitrary inserted Q. 756 exact formal identities (n=1,2,3 guiding), 144 independent complex determinant/Feshbach tests with quartic bound (max relative determinant error 1.04e−15), 7200 log-resolvent evaluations (max L² bound ratio .064), 36 finite coefficient SP prefix comparisons (max .270 of bound). Normal and optimized replay output byte-identical SHA `e347028272716b74fb587b2dc55e9db8273bc701de180b6dd800a09fba81295a`. These test algebra including non-vacuum-block-diagonal constant term, not analytic TRACE765/766 packet inputs anew. The latter are invoked exactly at their proved norms/formal coefficients; no independent scalar-color mark equality, actual SP-prefix absence, or complete BGS result.
