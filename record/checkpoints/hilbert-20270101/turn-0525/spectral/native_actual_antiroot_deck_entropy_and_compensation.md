# The true anti-root chronology can supply near-maximal deck entropy, but its physical incoming transport exactly compensates the inner test

**Actual question answered.** Does entropy/mixing of lifted chronological integer digits give the genuinely *uncompensated* sparse conditional trace loss of 32b63814…? For a change of lifts along a fixed native path the answer is no, exactly, even with arbitrarily chosen independent full-entropy digits. For genuine anti-compatible root perturbations (which really change the physical background), there is also a precise quantitative distinction, not just this coordinate warning. Independent polynomial outer labels produce arbitrarily accurate uniform ordinary deck cells at the cover scale. The physically correct conditional inner energy, however, is exactly the relative winding operator of (4), not the uniform Weyl pinching. If the true extensive horizontal converse frame exists, the *same* inner gate has mean squared loss ≥(2−o(1))N^(-.9)/|L| against an independently prepared extensive input, versus ≤4N^(-1+o(1)) against its genuine incoming pulse transport. In particular proving a native gap requires an argument beyond the entropy of chronological deck digits. No assumption of existence or nonexistence of the extensive frame is made.

All matrices use the scalar-free ordinary-deck convention. Fix N=41ⁿ, R(V)=Ad(V⊗V) on the d=N⁴ same-sign physical matrix space, Q_z=R(G_z), G_z=W_N(−z₂,z₁). Central ordinary Weyl phases disappear exactly in R. The native pulse placement and opposite-sign counterpart are from the true independent-pulse source (record turn-0009 4c2334ea…; the directly read physical §§1–3 are also preserved in the preceding geometry/sources version fe88b69d…). The projected-lattice fractional-base predecessor is e64cf00d…; its actual Hölder bound is also derived in 81400a45… (8). No addition of a free integer displacement to a physical return is used below.

## 1. Exact no-go on *any* changes of lifts of the original physical chronology

Choose fractional bases y_t in a fundamental domain with L y_t=y_(t+1)+c_t, integer carry c_t, using the usual exact seam on a closed chronology. The physical unitary from y_t to y_(t+1) is projectively B_t=G_(-c_t) U(y_t). Choose any integer offsets z_t, with no restriction on correlations, dependence on the path, or entropy. In the new lifts y_t+z_t the *same* physical transition is

    B_t[z] = G_(z_(t+1)−c_t−Lz_t) U(y_t+z_t)
            = phase · G_(z_(t+1)) B_t G_(z_t)*.                                   (1)

Indeed U(y+z)=G_(Lz)U(y)G_z* exactly. A local winding mean changes by M_(y_t+z_t)=Q_(z_t) M_(y_t) Q_(z_t)*. Consequently for the fully compensated physical product (conditional gate means or individual winding unitaries) every inside Q cancels:

    P[z] = Q_(z_T) P[0] Q_(z_0)*.                                                  (2)

The *entire singular value list* is independent of every lift digit, and the closed trace is unchanged after transforming the seam. In particular if D_t is an incoming prefix covariance, in the new lifts it is Q_(z_t)D_t Q_(z_t)*. The tested loss Tr D_t E(y_t) is unchanged pathwise, not replaced by Tr D_t E_diag(y_t). This holds for the actual scalar-free map and every true anti-compatible root. A maximal-entropy policy choosing every chart digit afresh can literally have zero physical effect. Natural one-step carries of the stated integer cat map in a fixed bounded fundamental domain have bounded alphabet independent of N; accumulated separated deck indices may have much higher entropy, but are exactly determined by the previous *full* fractional base since the base map is deterministic. None of these facts imply freshness relative to the physically prepared prefix.

## 2. Genuine sparse independent labels really are encoded in the shifted anti-root

This is not merely entropy from a redundant parametrization. Let h be a Heisenberg half-period and x in ker(L^h+I) on the torus. An integer pulse vector (b_i) at fixed distinct half-dates t_i changes the physical root to

    x' = x + (L^h+I)^(-1) Σ_i L^(-t_i)b_i    mod Z².                               (3)

Two labelled histories give the same shifted root if and only if their weighted label difference is in (L^h+I)Z², exactly. Furthermore, for polynomial |b_i|≤R₀ and circular separation at least 2J+2 with C R₀ λ_cat^(-J)<1/4 (λ_cat=3+2√2; C a fixed absolute), the map (3) is **injective** on the full product of these bounded alphabets. Here the separation is imposed also on the opposite dates t_i+h in the doubled orbit, as in the actual pulse theorem.

Indeed on 2h clocks let Δ(q) be the sum of the explicit centered real displacements of the genuine pulse formula: for q−t_i in [0,h) it is L^(q−t_i)(L^h+I)^(-1)b_i, in [h,2h) the negative of its preceding half-orbit, periodically extended. Its projection mod Z² is exactly L^q(x'−x). At each arrival t_i it satisfies Δ(q)=LΔ(q−1)+b_i, and at the opposite date the same formula with −b_i. At all other times Δ follows L exactly. At a quiet date at distance ≥J from every arrival its norm is ≤C R₀ λ_cat^(-J), by the geometric-tail sum of the explicit stable/unstable projections. In each gap choose one quiet integer date m. Then Δ(m) is determined uniquely from the *true torus displacement* L^m(x'−x) as its small centered representative. For consecutive such m_-<t_i<m_+ straddling a single arrival, recover

    b_i = L^(t_i−m_+) Δ(m_+) − L^(t_i−m_-) Δ(m_-).

The same signed formula recovers opposite labels. Thus independent bounded labels have exactly their product entropy in the true displaced root relative to fixed x; for a uniform complete ordinary residue label at each date this is exactly 2k log N, with J a sufficiently large multiple of log N. This is compatible with the cardinality of ker(L^h+I) because the required separation grows logarithmically in the amplitude. It does *not* say an incoming transport conditioned on the exact background stays independent of those labels. Histories outside the radius/separation bound can have nontrivial kernel in (3).

## 3. Exact factorization of a true outer-plus-inner pulse, including the dependent incoming matrix

For any two integer windings w,b (same date), decompose w=s_w−u_w, b=s_b−u_b into stable and unstable displacements. Write S_w=S(y+s_w,y), T_w=T(y+u_w,y), and H_w(y)=S_w G_w T_w*. The leaf transports compose on each common leaf; both have exact integer-deck conjugation. Since y+s_w=y+u_w+w, inserting the composed stable and unstable transports into H_(w+b) gives

    H_(w+b)(y) = phase · S_w H_b(y+s_w) G_w T_w*,
    C_w(y) = R(G_w T_w*),
    C_w(y)* R(H_b(y+s_w)) C_w(y) = R(H_w(y))* R(H_(w+b)(y)).                     (4)

To check the order, S_(w+b)(y)=S_w(y)S_b(y+s_w), T_(w+b)(y)=T_w(y)T_b(y+u_w), and T_b(y+s_w)=G_w T_b(y+u_w)G_w*. Commuting the two ordinary G's costs only the phase. The b=0 identity supplies the left factor R(H_w)*. This is an exact matrix identity in the true lift for every y,w,b, not a local Taylor estimate. To implement it on the actual anti-root ensemble, draw w_i,b_i independently and insert their **sum** as the true single label at each dispersed date; each sum is polynomially bounded. The independent physical pulse theorem applies to these labels without any change of the underlying uniform root average, with its o(√N) RMS return approximation at Heisenberg h. Do not assign independent choices on the opposite half: its actual insertion is H_(-(w+b)) at the opposite base. Equation (4) is exact already on the marginal at each genuine input, including periodic-root bases. This is a separate inside-window split, not the artificial relative offset of 32b63814….

## 4. The actual outer stable projection has as much deck entropy as desired

For every fixed B>0 choose w uniform over the integer box [-W,W]² with W=N^D for sufficiently large fixed D=D(B). Let z=floor(P_s w) componentwise, v=P_s w−z in [0,1)². Then the law of z mod N has TV distance O(N^(-B)) from the uniform deck. This strengthens the predecessor's fractional (mod 1) observation to the **integer label on the N-cover**. For 0≠k∈Z² each Fourier character of P_s w/N on the unit torus has mean at most C N(N+|k|)/W. Indeed P_s^T k has components k₁/2+k₂/(2√2), k₂/2+k₁/√2. Choose one with nonzero irrational coefficient. The distance of that component divided by N from the nearest integer is ≥c/[N(N+|k|)] by multiplying the nonzero integer quadratic numerator (denominator 4N) by the conjugate, of absolute numerator ≤C(N+|k|). Apply the one-dimensional Dirichlet sum on that w coordinate; the other factor is ≤1.

For clarity, partition the unit torus into N² half-open squares of side 1/N. For each square bracket its indicator pointwise by a compact smooth mollifier of radius η applied to its 2η-shrinking/enlargement, 0<η<1/(8N). Summed over the squares, the differences of their Lebesgue integrals are O(Nη). Each bracket has Fourier coefficients at k bounded by C_m(1+η|k|)^(-m), since the unsmoothed indicator has Fourier coefficients ≤1. Summing the Fourier errors and then over all cells costs O(N³[ N η^(-2)+η^(-3)]/W). Set η=N^(-B-3), then choose fixed D>4B+15. This proves the total variation bound, uniformly under a deterministic translate. The associated near-uniform relative entropy deficit 2 log N−H(z) is O(N^(-B)log N+h₂(O(N^(-B)))) by the elementary maximal coupling/entropy-continuity inequality. Independence of the introduced w_i makes these particular ideal z_i independent across separated windows. This statement does not assert independence from the incoming C_(w_i).

## 5. Independent extensive input and physical input give polynomially incompatible inner losses

Use the logarithmic library L, λ_N=N^(-.9), s_N=O(N^.988 polylog N) from 46f193c3…. Choose B>4 in §4. For fixed y and every input density 0≤ρ≤I/r, Tr ρ=1, r≥cN, **independent of this w**, the uniform-in-base winding modulus gives

    E_(b,w) Tr ρ |R(H_b(y+s_w))−I|² ≥ (2−o(1)) λ_N/|L|.                            (5)

Here b is a uniform inner label in L, independent of w, and |V−I|²=(V−I)*(V−I). Indeed replace y+s_w=y+z+v by y+z, controlling the RMS operator difference by C max|b| log²N N^(-b₁)≤N^(-.49+o(1)), with b₁>.99, max|b|≤N^(.5−.0003). For |v|>1 split the bounded change into two steps. The integer covariant gate at y+z is Q_z R(H_b(y))Q_z*. The TV cost O(N^(-B)) on squared unitary displacements is negligible. Its expectation under independent uniform z is at least 2λ_N(1−s_N/r)/|L| uniformly in the chosen input; use reverse triangle in the joint RMS norm of the purified (or square-root weighted) input to absorb the fractional error. All constants are uniform in y, including the actual finite root set.

Now suppose the genuine extensive converse frame F_y exists, normalized by ||F_y||_F²/r=1. Write μ for its proved (Haar winding-base) measure. Its tested squared Hilbert–Schmidt displacement averaged over y is ≤e²=N^(-1+o(1)) for every polynomial winding, uniformly on the fixed polynomial box containing w,w+b. By (4) exactly,

    ∫E_(b,w) ||[R(H_b(y+s_w))−I] C_w(y)F_y||_F²/r
     = ∫E_(b,w) ||[R(H_(w+b)(y))−R(H_w(y))] F_y||_F²/r
     ≤ 4e².                                                                        (6)

The equality is pointwise before averaging; the inequality follows by subtracting F_y twice and summing the true uniform-in-label bounds. No regularity of F, transport of its values between distant y, conditional independence of chronological terminals, or unproved quadrature replacing a Haar frame by finitely sampled roots is needed. More generally (6) holds for any chosen base law whenever its corresponding two tested winding defects are bounded there. In contrast, (5) holds equally for the mixed input E_(w') C_(w') F_yF_y* C_(w')*/r from an **independent copy** of the outer label w': rank cap is preserved under convex mixing. Thus the same physical family of inner gates has polynomially greater loss once its incoming matrix is decorrelated from its own actual outer pulse. The difference is real chronological preparation, not a lack of entropy, a fractional seam error, or dephasing on opposite shores. This distinguishes the two operations even when the counted deck cells are nearly perfectly uniform. Equations (1)–(6) identify rigorously why a Bernoulli argument about the bare integer digits alone cannot imply the required uncompensated conditional trace loss in the original problem.

**Limit.** Nonzero pulse labels change the actual root, so their correlations do not in general cancel the entire full return as a change of chart would in (2). Their *effective local observable* is the genuine relative operator R(H_w)*R(H_(w+b)), whose quantitative spectral properties may still yield an unmodified proof by other means. We do not conclude that native survivors exist, that finite roots exhibit the hypothetical Haar-base defect, or that the actual unmarked J₂ or Sine₂ law is settled.
