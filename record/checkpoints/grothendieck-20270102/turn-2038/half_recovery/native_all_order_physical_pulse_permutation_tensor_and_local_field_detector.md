# Exact all-fixed-order physical aperture inclusion–exclusion permutation tensor and local logdet field detector

This generalizes the two-port high-rank detector2d00cb6a and the fixed-origin logdet response165b1327 to arbitrary fixed q. It is an exact algebraic detector on the literal fixed U, with independently chosen physical center translations and phase settings, not Haar substitution of the spectrum, not a complete-frame-to-scalar approximation, and not a native stationarity estimate.

## 1. Physical inclusion–exclusion gives the exact weighted permutation tensor

Fix q independent of N, a physical aperture matrix P=VV*≥0 (V rectangular, rank-one case V=v normalized), and independent uniformly translated V_j=W_{c_j}V (j=1,...,q) on the actual finite ordinary Weyl grid. Let independent phases α_j be uniform on the roots of unity of any integer order K>q. For S⊂[q], define

    Y_S=Σ_(j∈S) e^(iα_j) V_j,    Q_S=Y_SY_S*,
    T_q=Σ_(S⊂[q]) (−1)^(q−|S|) E_(c,α)[Q_S^(⊗q)].

Each Q_S is an actual positive aperture pulse, ||Q_S||≤q²||P||. Expand each tensor factor as V_a V_b* with phase α_a−α_b. Averaging the independent phases forces the ket label multiplicities equal to the bra multiplicities: each exponent difference lies between −q and q, so no nonzero difference survives K>q. Inclusion–exclusion then forces every label [q] to occur in the union of ket/bra labels (sum over supersets equals zero otherwise). As the ket list has only q entries and ket/bra multiplicities match, every label occurs exactly once in each list. Thus both ket and bra orders are permutations; there are q! ket orders per relative permutation π.

To average the surviving tensor, write V_j by columns v_{j,a}=W_cj v_a. In tensor factor i, the expansion of V_{ket_i}V_{bra_i}* has a single common column index a_i. Reorder the bra indices by the relative right permutation π so that each center appears once in its ket and once in its matched bra factor. The remaining matrix tensor is a tensor of column rank-one matrices from independent centers, followed by the corresponding right permutation S_π. Exact Weyl twirl gives E_c |W_c v_a><W_c v_b|=<v_b,v_a>I/N. Summing common column indices along each cycle C of π therefore contracts the column Gram matrix G=V*V around that cycle, yielding Tr G^(|C|)=Tr P^(|C|). The different cycles factor. We obtain the exact finite identity (choose standard permutation action convention; π→π^-1 does not change weights)

    T_q = (q!/N^q) Σ_(π∈S_q) [∏_(cycles C of π) Tr(P^(|C|))] S_π.      (1)

Rank-one normalized aperture has all weights one, and (1) is q! times the standard complex Gaussian Wick permutation tensor with covariance I/N. This is obtained SOLELY from actual physical center twirl and finite inclusion–exclusion, not by treating one coherent center as Haar. For rank-r projection weights are r^(number of cycles); q=2 gives 2/N²[(TrP)^2 I+Tr(P²)Swap] as before. No positive spectral average is implicit in this signed tensor contrast.

## 2. Exact fixed-origin physical logdet derivatives

Fix any |z|<1 at the chosen common origin, B=B_z=zU(I−zU)^−1, p=Tr B, m=p/N. For pulse Q≥0 let

    L_Q(z;t)=−log det(I−z e^{tQ}U),    t=−ε+iφ,

branch analytic at t=0. Physical ε≥0 is passive loss and real φ is phase. Relative determinant identity and cyclicity give for small t

    L_Q(z;t)−L_0(z)= Σ_(j≥1) 1/j Tr([ (e^{tQ}−I) B ]^j),

by factoring I−zU and using cyclic determinant identity; no commutation of Q with U assumed. Hence the exact q-th t derivative is homogeneous degree q in Q:

    L_Q^(q)(z;0)=q! Σ_(j=1)^q (1/j)
       Σ_(n_1,...,n_j≥1; Σ n_i=q)
         Tr(Q^{n_1} B ... Q^{n_j} B)/(n_1!...n_j!).        (2)

For the affine comparison pulse I+tQ only j=q, all n_i=1 survives with coefficient (q−1)!; (2) retains the true exponential same-site terms and needs no unphysical affine phase interpretation.

For a word of composition n, write it as q single Q factors with an insertion B after precisely the end of each run, identity after the others. If B_i denotes these q insertions, the cyclic trace identity is

    Tr(Q B_1 Q B_2 ... Q B_q)
       = Tr_(tensor)[ Q^(⊗q) (B_1⊗...⊗B_q) S_C],

where C is the chosen q-cycle orientation matching trace order. Apply (1). For each π the resulting tensor trace is the product over cycles D of the permutation obtained by composing π with C (or the matching opposite order convention), of the traces of the products of B_i around D. Here all B_i are B or I and commute, so each cycle yields exactly Tr B^{k_D}, k_D the number of B insertions in that cycle; if k_D=0 this is N. The aperture weight ∏Tr P^{|cycle(π)|} is exact. This gives a finite explicit combinatorial formula for the q-th derivative contrast

    C_q(z)=Σ_S(−1)^(q−|S|) E L_QS^(q)(z;0).

Its highest scalar local-field monomial p^q occurs ONLY in the j=q term with all n_i=1 and the permutation canceling C to the identity (all B insertions in singleton cycles). That π is a q-cycle, weight Tr P^q. The exact coefficient is (q!) (q−1)! Tr(P^q)/N^q. All other terms are finite known contractions containing either fewer factors Tr B, or actual higher-cycle traces Tr B^k, possibly N factors and other aperture moments. Let E_q(z) denote the explicit finite sum of all those other contractions (obtain by (1),(2), excluding the single highest configuration). Then exactly

    [C_q(z)−E_q(z)] / [q!(q−1)! Tr(P^q)] = m_z^q.         (3)

There is no combinatorial asymptotic or missing normalization. When Tr(P^q)>0 this applies at any N. Higher-cycle traces are *not* approximated as products of scalar fields; they are known lower-cycle observables to subtract explicitly. For q=2 it gives the previously derived Tr(B²), same-site and p² terms with exact aperture weights.

## 3. Mixed real/imaginary responses on fixed-origin good events

For any complex target T evaluated on the same fixed unperturbed spectrum (possibly a product of local fields at other prescribed heights and their conjugates), hold T fixed in each pulse derivative. The physical mixed derivative ∂ε^a∂φ^b, a+b=q, of 2 Re(L_Q(z;−ε+iφ) overline T) at 0 equals 2 Re[(-1)^a i^b L_Q^(q)(z;0) overline T]. Choose b even or odd (e.g. 0 or1) to obtain the real or imaginary component with exact known sign. Apply same inclusion–exclusion and subtract the explicit E_q contribution to detect Re/Im(m_z^q overline T) POINTWISE in the common origin. Arbitrary bounded measurable multiplier, including a BH compact good event Ω, can therefore be inserted BEFORE averaging without using any full-circle clock orthogonality. Other local fields in T are not varied along the pulse, which is essential to this simple exact detector formula.

Consequently every finite complex mixed monomial in finitely many local fields and their conjugates can be detected this way: choose one positive exponent q as the active field and hold the remaining factors as T with the matching conjugation; purely conjugate monomials follow by conjugation and constants need no detector. Explicit shifted/Herglotz center conventions are handled by finite lower-degree polynomial expansion. This identity does not assert that physical probe directions are statistically stationary or that the response vanishes.

## 4. Honest compact approximation of bounded local field tests

Let finitely many complex local field values m_{z_1},...,m_{z_d} lie in a fixed compact set on Ω (e.g. fixed Euclidean cube). Polynomials in their real/imaginary parts form a unital real algebra separating points. Thus by ordinary Stone–Weierstrass (or tensor Bernstein on a cube) a continuous function of these fields is uniformly approximable to any prescribed tolerance on this compact. Every term is an explicitly detected polynomial monomial via (3), with its known single-/higher-cycle subtractions. If one separately establishes the required signed response expectation of each finite detector on Ω, any such bounded compact test then follows by polynomial approximation. For a globally bounded test, the contribution outside Ω is at most its bound times Prob(Ω^c); making that probability small requires the separate actual tightness/good-event premise, not moment UI. No bound of the approximating polynomial outside Ω is needed or claimed, because the cutoff is retained pointwise throughout. Continuous bounded determinant-ratio test functions of the finite field coordinates on a compact avoiding their denominator poles fit this statement. Ratios involving additional physical-direction resolvent matrix elements or arbitrary path data require their own finite coordinate/tightness and response identification; they do not follow from these trace-field monomials alone.

This all-fixed-order detector is complementary to the exact fixed-q stationary sewing representation: it exposes the actual exceptional scalar polynomial responses before any angular cutoff, and uses no complete-frame substitution. The missing dynamical assertion is still the actual native signed value or invariance of these responses, including the coherent between-center terms; positivity, broad relative QE, exact Haar-like tensor algebra of the probes and short trace control do not independently establish it. No J2 or BGS universality follows from the detector/approximation algebra alone.
