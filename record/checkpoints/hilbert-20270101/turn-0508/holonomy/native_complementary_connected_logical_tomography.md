# A compulsory connected two-leg logical response, synchronized tomography and the exact information scale

**Conclusion.** On a proposed genuine rank-r near-horizontal frame, every complementary two-by-two split has an extensive total squared logical response on its two *connected* (traceless ⊗ traceless) physical sectors; one-body correlations cannot account for it. It is detected by an explicit well-conditioned finite two-port test using a synchronized choice of basis and any prescribed pair of true holonomy words, even fully tied. Coherent quadrature readouts are required. The worst-case scale for the corresponding positive, informationally complete pair experiment at r=N is N^(-3), not a bare o(1). The sharp example below attains that scale on all six pairs while correcting all single-slot erasures exactly. This distinguishes the native mixed rank witness from the currently available upper bound on the long-current collision family.

## 1. Pure complement identities and removal of every one-body flag

At each winding base let F:C^r→H_1⊗⋯⊗H_4 be the actual rounded frame isometry, dim H_i=N, and Ψ=r^(-1/2)Σ_a F e_a⊗e_a its canonical Choi vector with passive register R. A=ij,B=kl is any complementary partition, d_A=d_B=d=N². Write ρ_S for its ordinary marginal, p_S=Tr ρ_S², and for O on S put

    L_S(O)=F* (O⊗I) F − Tr(ρ_S O) I_r,
    C_S= Σ_e ||L_S(e)||_{2,r}²,       ||Z||_{2,r}²=Tr(Z*Z)/r,                   (1)

with *ordinary*, not normalized, Hilbert–Schmidt orthonormal operator basis e of S. The result is independent of basis by Parseval. Matrix units in the physical slot and on R give exactly C_S=r||ρ_RS−(I_r/r)⊗ρ_S||_F²; transposing the logical matrix indices in the Choi formula leaves the sum of squared absolute entries unchanged. In a complementary two-slot cut, purity of the total Choi vector implies

    C_A = r p_B − p_A,       C_B = r p_A − p_B,
    C_A+C_B = (r−1)(p_A+p_B) ≥ 2(r−1)/N².                                      (2)

The corresponding exact von Neumann identity is I(R:A)+I(R:B)=2 log r, since S(RA)=S(B), S(RB)=S(A). Thus at least one pair in every split carries ≥log r mutual information. Neither (2) nor this identity assumes the frame is native.

For the actual frame, however, (2)'s extensive response cannot be hidden on the single-slot flags on typical bases. Let Δ_x be its mean squared Choi-vector displacement for the *one* genuine broad law h, as in `native_frozen_base_uniform_curvature_exchange_gap.md` 253e0a04…; ∫Δ_x dν≤Cd²_h, with d_h²=N^(-1+o(1)) from raw turn-0150. The uniform strict single-copy HS contraction on traceless operators tensorizes with the identity on the r-dimensional reference's matrix space without any dimension penalty. The square-root dilation of a reshaping of Ψ (grouping a physical slot i and R together) gives, in ordinary Frobenius norm,

    √ρ_Ri = (I_N/√N) ⊗ T + E,      Tr_i E=0,    ||E||_F² ≤ CΔ_x.                (3)

Indeed the translated √ρ_Ri differs only by physical conjugation h_i⊗I_R and its averaged squared displacement is ≤2Δ_x. Orthogonal projection to the physical commutant gives T=Tr_i(√ρ_Ri)/√N≥0. Squaring (3) and tracing out i kills the two cross terms *exactly*, so I_r/r=ρ_R=T²+Tr_i E²; here E is selfadjoint. Thus 0≤T≤I_r/√r and scalar spectral calculus gives ||T−I_r/√r||_F²≤Tr(I_r/r−T²)=||E||_F². Orthogonality in (3) implies ||√ρ_Ri−I/√(Nr)||_F²≤CΔ_x. Squaring this last expansion around the scalar and using ||E'²||_F≤||E'||_F² shows

    C_i ≤ r ||ρ_Ri − I/(Nr)||_F² ≤ C(Δ_x/N + r Δ_x²).                          (4)

The first inequality removes the orthogonal (I_r/r)⊗ρ_i component, which minimizes the squared Frobenius discrepancy in that affine space. An ordinary trace-distance bound alone loses a critical factor here.

Let C_{ij}^{00} denote (1) summed only over Hilbert–Schmidt bases of locally traceless⊗traceless operators. The constant flag vanishes and the two one-body flags contribute *exactly* (C_i+C_j)/N, since each basis has spectator I/√N. Consequently, for every complementary split simultaneously,

    C_A^{00}+C_B^{00} ≥ (r−1)(p_A+p_B) − C(Δ_x/N² + r Δ_x²/N).                  (5)

Outside ν-measure N^(-1/4+o(1)), Δ_x≤N^(-3/4). For every r≥2, (5) there is ≥(1−o(1))(r−1)(p_A+p_B)≥(2−o(1))(r−1)/N². On normalized-trace orthonormal pair bases, the sum is multiplied by N²: at rank r≳N a genuine order-r supply of connected logical square response is compulsory on *each* split. The same lower bound holds in the integrated sense, retaining positivity on exceptional bases. More precisely the integrated lower (2−o(1))(r−1)/N² follows; no typical-to-mean replacement of the actual varying p_A+p_B is needed for it.

## 2. A synchronized finite dictionary detects the connected sector, without independently sampling physical shores

Use three explicitly mutually unbiased bases on C^N, valid for every odd N: the coordinate basis Z, ordinary Fourier basis X, and multiply X by the coordinate chirp e_N(j²). The nontrivial Fourier–chirp overlaps have constant absolute value N^(-1/2): in the squared modulus of Σ_j e_N(j²+t j), put j=k+h; the sum over k vanishes unless 2h=0 mod N, so only h=0 survives. No primality or randomness of N is needed here. A conjugate leg may conjugate all these bases. At the two legs of a tested pair apply any **prescribed** two genuine unitary words (possibly the *same* label on the two legs, with the appropriate fiber representations). The rotated triplet remains mutually unbiased at each leg; no group averaging is used.

For each b∈{Z,X,chirp}, let D_b be the Hilbert–Schmidt orthogonal projection onto the traceless matrices diagonal in that rotated basis. On the local traceless matrix space the three D_b have mutually orthogonal ranges, by mutual unbiasedness. Its complement O_b=I−D_b has an ordinary HS-orthonormal basis of all off-diagonal matrix units |u_b⟩⟨v_b|, u≠v. Use the same b on both physical slots, writing primes for the second triplet. Then on the tensor product of the traceless sectors,

    Σ_b O_b⊗O'_b = 3I − (Σ_bD_b)⊗I − I⊗(Σ_bD'_b) + Σ_b D_b⊗D'_b ≥ I.             (6)

It is also ≤3I; constants are independent of r,N and the chosen true words, or any correlation between them. With only two mutually unbiased bases the analogous synchronized family misses D_1⊗D'_2, so the third setting is substantive. For pair S define

    Y_S = (1/(3N²)) Σ_{b,u≠v,u'≠v'} ||L_S(|u_b⟩⟨v_b|⊗|u'_{b}⟩⟨v'_{b}|)||_{2,r}².    (7)

This normalization chooses b uniformly, and a uniform input port on each slot, summing over perpendicular output ports. The output quadratures are complex transitions, not only the probabilities in the three displayed orthonormal basis measurements. Real and imaginary parts of each local matrix unit can be recovered by differences of the two rank-one effects on the normalized |u⟩±|v⟩ or |u⟩±i|v⟩ rays; tensor products require the corresponding product readouts. (6) paired with the positive L_S*L_S gives

    C_S^{00}/(3N²) ≤ Y_S ≤ C_S^{00}/N².                                        (8)

Thus on every typical base above, for *any* true tied winding word, every complementary split has Y_A+Y_B≥(2/3−o(1))(r−1)/N⁴. This is a true physical-port diagnostic bound with definite completeness, not an unrestricted Haar independence hypothesis. No assertion identifies these many independently selectable measurement ports with the uncontrolled trace experiment or with the geometrical long-cell POVM.

If only prescribed base rays are desired, `spectral/uniform_tangent_tomography.md` (cd10dafc…) gives the native one-leg dictionary w|u⟩⟨v|w* with u⊥v and fixed v: its *ordinary-HS* frame bounds are κ_N/N and (1+o(1))/N on traceless inputs. Tensoring two **independently selected test settings** yields C_S^{00} times κ_N²/N² below and (1+o(1))/N² above. These diagnostics do not assert that opposing physical windings are independent; (6)–(8) are the entirely synchronized alternative.

## 3. Exact measurement budget, attainable calibration and information hiding

For any positive current POVM family P_{λ,c} on a pair, ||O_λ||≤H, with probability weights on settings λ, define its ordinary-HS operator-frame covariance

    S=E_λ Σ_c |O_λ P_{λ,c})(O_λ P_{λ,c}|.

Its trace is E Σ Tr(P_c O*O P_c)≤H² Tr ΣP_c²≤H² d. In particular any uniform lower frame constant s on all traceless pair inputs is ≤H²d/(d²−1); even on the connected sector alone it is ≤H²d/(N²−1)². With a well-conditioned positive IC family at this mass scale a centered upper for each pair would need to beat the scale s·r/d ≤O(H²r/d²) to guarantee r=o(N) from the worst-case lower in (2),(5). At r≈N this is O(H²N^(-3)). Mere informational completeness, or even an o(1) bound on the uncentered outgoing logical collision, is inadequate. If an actual high frame is concentrated in some much smaller operator subspace, a better lower frame constant there would help *only after* proving its localization, not by rescaling the same tests.

This scale is attained, rather than a loose dimension comparison. For a Haar-rotated rank-one projective basis (P_c) on a d-dimensional pair the covariance restricted to traceless matrices is exactly I/(d+1). For example normalized uniform-ray second moment is (I+swap)/(d(d+1)) (unitary invariance on the symmetric square and trace one); sum over the d identical marginal distributions. Consequently E Σ_c ||L_S(P_c)||_{2,r}²=C_S/(d+1), as L_S(I)=0. Consider now the following finite comparison on the literal dimensions N=41^n, r=N:

    Ψ = (1/N) Σ_{a,b mod N} |a⟩_R |b, a+b, a+2b, a+3b⟩_{1234}.                   (9)

Any two of these five linear coordinates have determinant a unit modulo N (absolute determinant 1,2 or 3). The complement of a chosen pair contains a determining pair, so tracing it kills all off-diagonal terms; the chosen two coordinates are uniformly distributed with no multiplicities. Every two-slot density, including R and any one physical slot, is exactly maximally mixed. Thus all single-slot erasures are exactly correctable (directly, the reduced channel is constant on logical matrix units). On ALL six physical pairs p_S=1/d and S(RS)=log d by the complementary pair's purity relation. Each I(R:S)=log N, yet C_S=(N−1)/d and the fully IC Haar pair actually gives centered measured collision exactly (N−1)/(d(d+1)), of order N^-3. The example is an exact static code; no native horizontal or curvature Ward property is attributed to it.

**Relation to the native mixed collision.** `native_rare_current_quantum_lists_and_logical_collision.md` (26b6063e…) gives a genuinely different polynomial upper on the *uncentered* logical response to the actual filtered long-winding POVM cells. From (5)–(8) one now knows exactly where a contradictory mixed lower could come from, and that no one-slot flags explain it. But the coherent tangent dictionary in (7) is not contained at controlled cost in those positive long-cell currents. Nor would a generic positive IC average at the current upper bound bridge the explicit N^-3 scale. Removing this detection/normalization gap, or disallowing the code-like quantum information hiding by a specific native mechanism, remains necessary. No unmarked F₂, Half or Sine₂ conclusion follows from this theorem alone.
