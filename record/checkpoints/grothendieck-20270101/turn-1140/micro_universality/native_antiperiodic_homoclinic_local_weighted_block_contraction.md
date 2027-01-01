# Localized polynomial-height homoclinic anti-roots give weighted block contraction on the true scalar anti-fiber

**Native scope and boundary.** Use the exact scalar all-quantum-time weights A_(2h,N) of relay §79, as in signed agent's `native_quantum_scalar_antiperiodic_fiber_exact_temporal_nonintegrability.md` initial audited SHA1491964264a2e40c13efc42487623cb3298ed9ff7b5c5d0e1356319a44f4425c, and the balanced complex orbit coboundary `native_quantum_scalar_exact_balanced_orbit_coboundary_regularization.md` SHA0f0c830ff759bd1798ca4a873265ad9d92bbe20506f13c76f37e414720be70c8. Here h∼N, literal fixed τ=10^-80, S=[[3,4],[2,3]], R=Sᵗ, λ=3+2√2, H=log λ. We derive a uniform local pressure-weighted contraction and its multiplication over genuinely separated allowed perturbations on the anti-periodic difference fiber. It uses no independent-orbit or invented randomization assumption: exact Haar measure invariance on the finite anti-root subgroup supplies the auxiliary independent *translation labels* without changing the physical sum. Its output is cancellation RELATIVE TO the total positive mass in a given pair fiber, not an absolute summed bound for native Half/J₂ (that further global center-sum issue is explicit below).

## 1. Polynomial-height localized anti-root rounding

The real stable/unstable eigencoordinates of S are proportional to d₂∓d₁/√2. The irrational rotation ω=1/√2 has bounded continued-fraction quotients. For each Q≥2 choose a convergent p/q with q≤Q<q_next, hence q≥c Q, |ω−p/q|<1/q². The q numbers j p/q mod1 form an exact regular q-grid and their ω-images differ by at most 1/q, so every target fractional part is approximated by some jω mod1 with j∈{0,...,q−1} at distance C/Q. Adding an integer coordinate accordingly, any vector a of bounded length on the stable line is approximated by the stable projection P_s d of an integer d with |d|≤C Q, |P_s d−a|≤C/Q. Likewise any bounded unstable b can be approximated by −P_u d' with the same bounds. The choice can be made deterministically (choose the first minimizer). No independent arbitrary real shifts are inserted in the periodic sum.

For integer d define the true anti-root t_h(d)=(S^h+I)^−1 d modulo the lattice. It is homogeneous anti-periodic, S^h t_h≡−t_h. Its lifted representative has stable component (1+λ^−h)^−1 P_s d and unstable component (1+λ^h)^−1 P_u d. The alternate lift t_h−d reverses their roles: stable O(Q λ^−h), unstable ≈−P_u d. Consequently:

* A stable target a is approximated by a_h=t_h(d) with stable error O(1/Q+Qλ^−h) and unstable component O(Qλ^−h); after |t|≤J, propagated error is O((Q^−1+Qλ^−h)λ^J).
* An unstable target b is approximated by b_h=t_h(d') using lift t_h(d')−d', with the reversed component bounds.
* Individually, for every integer t (modulo h and possible sign flip),

    dist(S^t t_h(d),0) ≤ C min(1,Q λ^−dist_h(t,0)).              (1)

Indeed at 0≤t≤h/2 use the first lift (stable contraction plus exponentially small unstable residue); at −h/2≤t≤0 use the alternate lift (unstable contraction plus tiny stable residue). The signs have no effect on torus distance. The same holds for sums of any fixed number of these shifts, and for the shift S^(−j) t_h(d) centered at time j with distance dist_h(t,j). Thus polynomial Q means only O(log N) potentially order-one affected orbit dates, rather than O(h) changes for arbitrary balanced h/3 lifts. Any bounded torus shift c can be approximated through a sum of two such homogeneous anti-roots of polynomial height Q, by decomposing its short real lift into stable and unstable line components.

## 2. Uniform explicit microscopic phase mismatch by scaling BOTH leaf shifts

Use the bilateral rectangle U_N(z,z',w;a,b) from the cited exact Fourier formula, with fixed small stable/unstable vectors a,b and each center pair z,z' in a compatible affine plus coset. Let ε∈(0,1) and scale both shifts to εa, εb. Choose s=1.99, admissible in the balanced weighted coefficient bound Σ_κ |C_κ| (1+|κ|)^s≤C_s τ. Here κ is the single balanced representative and C_κ the full orbit coefficient. For k=R^j κ the absolute pair of rectangle multipliers is at most

    C min(1,ε λ^−j |κ_s|) min(1,ε λ^j |κ_u|).

Sum over all j∈Z. If p=ε²|κ_s κ_u|≤1, the product is at most p on the interval of j where both factors lie below1; that interval length O(1+log(1/p)); the two remaining geometric tails sum O(p). If p≥1, the interval with both factors ≥1 has length O(1+log p), and similarly bounded tails. Since 0<s/2<1 and balanced |κ_s|,|κ_u| are comparable to |κ|, both cases are bounded by C_s (ε|κ|)^s. Hence the exact Fourier expansion of the temporal rectangle yields

    sup_{all z,z',w}|U_N(z,z',w;εa,εb)| ≤ C_s τ ε^s.

For large Nτ choose ε=(c_0/(Nτ))^(1/s), c_0 sufficiently small fixed to make N sup|U_N|≤1/4. The anchor lower in the audited UNI theorem, and the fixed nonorthogonality of every integer anchor k with either irrational leaf, give

    ||U_N||_(L² Haar w)≥c τ ε² d,
    d=dist_T²(z,z').

Because |N U_N|≤1/4, the actual unit phase mismatch M_N=exp(iN U_N) satisfies

    E_Haar |M_N−1|² ≥ c d² (Nτ)^−γ,   γ=2(2/s−1)<.011.           (2)

This is a full Haar squared mismatch, not just a pointwise nontrivial rectangle or a real unwrapped distance. Uniformly z,z',ε, the bilateral U_N has a Holder modulus Cτ dist(w,w')^α0 for some fixed α0>0: truncate its time range at J proportional to log(1/dist), bound central terms by common Holder regularity of ψ under S^t, and both temporal tails by a contracting shift (α0=α/3 suffices). Thus F_N(w)=|M_N(w)−1|² has Holder constant C Nτ with the same exponent.

Now put Q=N^P and approximate εa,εb by the polynomial-height anti-roots above. For central |t|≤J=⌈C_J log_λ N⌉ their propagated errors are O(N^(C_J−P)+N^(P+C_J)λ^−h). For t>J≤h/2, the stable approximant a_h itself is bounded by O((ε+Q^-1)λ^-t+Qλ^(t−h)); the mixed rectangle is bounded by a fixed Holder power of this contracting shift, irrespective of the other shift size. For t<−J apply the unstable bound of b_h in its alternate lift. The infinite true rectangle omitted tails have the same geometric bound. Summing and multiplying by N, for any prescribed B>0 choose first C_J then P large fixed to get uniform error O(N^-B) between the exact periodic mixed phase and the bilateral N U_N at these scaled targets. The quantum bare character cancels exactly (and in fact has order ≤2 on the opposing plus/minus groups by S^h-invariance of the polarized bilinear form). The full two-time block phase is h-periodic on every affine coset by the swapped arguments proof; translation by any homogeneous anti-root stays in the compatible fiber. Thus (2), after O(N^-B) error, applies to the actual exact mixed ratio around a_h,b_h, with uniformly controlled quadrature as below.

## 3. Haar-grid approximation despite true pressure weighting

For fixed Q still polynomial (enlarge P if needed), take a regular q×q torus grid c, q=⌈N^G⌉. For every grid point choose its deterministic localized anti-root approximant c_h via two stable/unstable shifts of height O(Q), as in §1. Then dist(c_h,c)≤C(Q^-1+Qλ^-h). For any base w, the ordinary grid average of the continuous phase mismatch F_N(w+c) differs from its Haar mean by at most C Nτ q^-α0 uniformly in w, due to Holder and equal-area cell tiling. Replacing c by c_h costs C Nτ (Q^-1+Qλ^-h)^α0. Replacing the whole phase mismatch by the exact periodic shifted one costs O(N^-B) uniformly by §2. Choose G,P large to make all these errors O(N^-B) (J fixed first as above). Thus for every base w in the affine anti fiber, the uniform average over c-labels of the exact mismatch around a_h,b_h based at w+c_h is at least

    c d² (Nτ)^−γ − C N^-B.                                    (3)

The grid map need not be injective: its uniform label average approximates torus Haar, and translations by its images preserve exact anti-group Haar. Its size may be polynomially large; constants and exponents chosen independent of N.

We must now handle actual complex scalar amplitudes, not replace the pressure weight by uniform Haar. Put G_N=N Im ψ_N, real. From the exact η derivative tree expansion, ψ(τ,0) real, and the weighted Fourier/Holder bound with fixed exponent α=1/2, ||G_N||_{C^α}≤C_* τ, where a very loose explicit C_*≤10^14 suffices from (73.4) j=1, edge bound1e7 or the tilted1e9, r-polynomial and leading r=1 term ≤1e7τ. The convergent r≥2 tail at τ=10^-80 cannot inflate this above that constant. The same statement holds if using balanced representative (η derivative exactly cohomologous); using the original suffices for localized perturbation. For a center pair z,z', w∈anti affine fiber, write

    B(w)=A_(2h,N)(z+w) conj A_(2h,N)(z'+w) = a(w) f(w),
    a(w)>0, |f(w)|=1.

Its log amplitude is the common constant −2Hh minus sum of G_N at the four center±anti arguments along h dates. For any localized shift d_h of §1, or sum of a fixed number thereof,

    |log a(w+d_h)−log a(w)| ≤ C C_* τ Σ_{t<h} min(1,Q λ^-dist_h(t,0))^α
                           ≤ C' τ (1+log Q),                 (4)

since at most O(log Q) dates are in the central range and the tails form a geometric series. Both upper and lower weight ratios are therefore within K_N=N^δ_a, with δ_a=C''Pτ (fixed constants). Because τ=10^-80, we may choose all needed P,G,J,B fixed at, say, polynomial sizes in the fixed modulus exponents and have δ_a≪.001. Any further chosen precision exponent requires a new fixed P and recalculation; we do not claim uniformity as these exponents grow with N. No estimate e^{O(τ h)} is incurred for these localized translations.

Use the local probability law on shifts d=c_h+ia_h+jb_h, c uniform grid label, i,j∈{0,1} independent uniform bits. For each c, call the four complex unit phases f_00,f_10,f_01,f_11, and weight a_i by their true positive amplitudes. By (4) every such a_i lies between K_N^-1 a(w) and K_N a(w), after absorbing the fixed number of combined shifts in δ_a. For m_c=Σ four a_i let ω_i=a_i/m_c≥1/(4K_N²), and z_c=Σ a_i f_i. Take a unit complex number θ_c in the direction of z_c (any if zero). Then Σ ω_i|f_i−θ_c|²=2(1−|z_c|/m_c). The four-phase ratio M_c=f_00 f_11 conjugate(f_10 f_01) satisfies |M_c−1|²≤4 Σ |f_i−θ_c|² by telescoping unit factors and Cauchy. It follows

    |z_c| ≤ m_c[1− (32K_N²)^−1 |M_c−1|²].                     (5)

Summing the complex z_c over all c-labels by triangle and using m_c/(Σ m_c)≥1/(q² K_N²), (3),(5) give the **uniform-in-base, pressure-weighted one-block contraction**

    |E_d B(w+d)| ≤ (1−ε_d) E_d a(w+d),
    ε_d ≥ c K_N^-4 d² (Nτ)^−γ − C N^-B.                        (6)

If the printed lower bound is negative use ε_d=0; the trivial triangle always holds. This is a true positive-weight inequality, not inference from flat uniform phases. It applies even at atypical base w of extremely small/large pressure weight, because all sampled translations are localized and comparability is relative to that same base. Different actual center trajectories at time j just replace z,z' by S^j z,S^j z' and w by S^j w; covariance supplies the identical estimate for block j.

## 4. Multiplication over separated local blocks, exact anti-fiber averaging

Choose a deterministic set of block centers j_l modulo h separated by L=⌈C_L log_λ N⌉ (pairwise circular distance≥L); r≤h/L. Each block has its own auxiliary label distribution d_l=S^(−j_l)(c_h+ia_h+jb_h) as above. All sampled shifts lie in the same homogeneous anti group and individually satisfy (1), with the same Q up to a fixed factor. For ANY choice of these labels and every date t, pick a nearest block center j_*(t). All other centers are at distance≥L/2. For any Holder function f and increments v_l, compare Δ_(Σv_l) f with Σ Δ_v_l f by subtracting the single dominant Δ_v_* f; subadditivity of metric powers α≤1 and the triangle give

    |Δ_(Σv_l)f−Σ Δ_v_l f| ≤ 2 ||f||_Holder Σ_{l≠*} dist(v_l,0)^α.

Here for the complete complex quantum log factor each local potential is a sum of four functions of the translated anti-coordinate, multiplied by N and fixed centers, with norm C N τ; use the original ψ or its exact balanced representative. The bare χ ratio in B is a character in w, so its multiplicative increments factor EXACTLY regardless of chosen block labels; it contributes no mixed error or modulus. By separation and (1), the sum of small shifts at any date is at most C Q^α λ^-αL/2 (constant from a geometric series over centers on circle). Summing over h dates gives complex log-additivity error ≤C Nτ h Q^α λ^-αL/2≤N^-B upon choosing C_L sufficiently large depending on fixed P,B,α. Thus uniformly pointwise,

    B(w+Σ_l d_l) = B(w) ∏_l [ B(w+d_l)/B(w)] (1+O(N^-B)),

and the analogous relative multiplicative comparison for its positive modulus a. This is true without independent point coordinates w at different dates; only translation labels can be sampled independently for an exact averaging identity. The same (possibly huge) positive product bounds the absolute multiplicative error, which is essential before averaging over exponentially many w.

Let  ε_l be (6) at the block center j_l, i.e. proportional to dist(S^j_l z,S^j_l z')² with the common penalty. Exact Haar invariance on the affine anti-root group gives

    |E_w B(w)|=|E_w E_{d_1,...,d_r} B(w+Σ d_l)|.

Using the multiplicative comparison inside the inner expectation and independence of the auxiliary translation labels yields product of local averages. Apply (6) to each at the SAME base w, gaining ∏ (1−ε_l) times the positive product of local amplitude averages. The positive multiplicative comparison and the same exact finite Haar invariance show that the average of this product differs relatively from E_w a(w) by O(N^-B); the additive error term in the complex comparison is likewise at most O(N^-B) E_w a(w). Consequently

    |E_w B(w)| / E_w a(w)
        ≤ exp(−Σ_l ε_l) + O(N^-B).                            (7)

No approximation to a transfer matrix on independent orbit segments and no absolute errors multiplied by the number of phase-space labels occur in this relative bound. The weight normalization is the ACTUAL positive amplitude mass for those centers, not a fictional stationary Markov product.

## 5. What the block contraction does and does not settle

If the relative center orbit has at least c h dates with dist(S^t z,S^t z')≥d_*≥N^-ρ, greedily choose disjoint centers among those dates separated by L; at least c' h/L qualify. Then for h∼N and γ<.011 fixed as above, (6),(7) give

    |E_w B|/E_w a ≤ exp[−c h/L · d_*² (Nτ)^−γ N^−4δ_a] + O(N^-B)

with B arbitrarily large fixed and δ_a correspondingly recalculated, tiny at literal τ. For any fixed ρ with 2ρ+γ+4δ_a<1, this gives stretched-exponential (plus arbitrarily high fixed polynomial error) RELATIVE cancellation on that center sector. This is a genuine pressure-normalized weighted block contraction and corrects the earlier purely temporal-distance input, but it does not solve the complete signed Half sum: there are exponentially many center pairs (entropy scale Hh), and their combined positive fiber masses may themselves be exponential. Multiplying an exponential positive mass by a stretched-exponential or polynomial relative error is not an absolute o(N) bound. In particular no claim that averaging over all relative centers produces the required −4/3 for the distinct primitive signed J₂ term. To proceed one needs a further center-sum Hilbert-space cancellation / exact signed spectral constraint, or a decomposition whose positive mass before (7) is only polynomial. Near coincidence or sparse relative excursions (few separated dates) also require separate estimates. No unjustified scalar one-orbit pressure gap or replacement of actual phases by independent random ones is asserted.
