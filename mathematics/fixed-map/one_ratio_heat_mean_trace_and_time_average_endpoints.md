# Full one-positive-ratio heat contraction into shifted mean traces and time-averaged endpoint control

This is a companion to `poisson_pair_heat_global_complement.md` in the same packet. It extends its exact Poisson-pair mechanism to the *full* nonpolynomial one-positive-determinant-ratio observable, not just its quadratic variation. Scope: arbitrary finite odd N including multiplicities, all t≥0. All spectral quantities are evaluated at the actual starting unitary; there is no native limiting-law evaluation and no p≥2 assertion.

## 1. Exact two positive mean-trace energies for one full ratio

Use the source `mathematics/fixed-map/native_full_positive_ratio_finite_hole_character_cancellation.md` (its equation (4), proved there by two exterior Toeplitz rows and the exact boundary tridiagonal inverse). Fix 0<a<c, A=exp(-(c+a)/N), C=exp(-(c-a)/N), α=2c, β=2a, x=AC=exp(-α/N), y=A/C=exp(-β/N). Let

    Z_{a,c}(U)=e^{-2a} ∫_{|z|=1}|D(Cz)/D(Az)|² dz,

normalized angular measure. Its exact finite Haar mean is Z_CUE,N=e^{-2a}[1+(A−C)²(1−C^{2N})/((1−A²)(1−C²))]. Define
    k_N=(A−C)²(1−AC)²/[AC(1−A²)(1−C²)],
    κ=lim N² k_N=4 a² c²/(c²−a²).

Let S_d(t)=P_t p_d(U) as in the main source. Then the exact full-ratio identity is

    P_t Z_{a,c}(U)−Z_CUE,N
      = k_N sum_{d≥1} [ e^{-αd/N}|S_d(t+β/d)|²
                          − e^{-βd/N}|S_d(t+α/d)|² ].           (13)

All terms are absolutely convergent at every fixed N, all t≥0, because the two shifted times satisfy td/2+β/2≥a>0 and the positive exponential weights decay for large d. In particular no inverse Vandermonde estimates are required.

**Proof.** Denote the signed hooks of (4) in the main source by F_{d,j}, and group their quadratic terms by
    H_{d,Q}=sum_{0≤j,k<min(d,N), j+k=N+d−1−Q} F_{d,j} conjugate(F_{d,k}).
An empty sum is zero. In particular Q>0 and |Q−d|≤N−1. For M>n≥1, let E_{M,n} be the signed two-hole secant block from the cited full positive ratio source. We prove exactly
    H_{M,n}−H_{n,M}=E_{M,n}.                                  (14)

Indeed, multiplying the sea alternant Δ with exponent set {0,...,N−1} by p_d amounts to summing over positive shifts by d of a single exponent column, by the permutation expansion. This first shift must move a column i to i+d≥N, otherwise the resulting columns coincide and the determinant is zero. Multiply by p_{−d}. A negative shift in the same column returns the sea, with min(d,N) choices. A negative shift in another column k produces zero if k−d remains in the sea: it would duplicate a retained column, except if k−d=i, but k=i+d≥N is impossible. The other surviving terms move a distinct column to k−d<0. Thus the centered |p_d|² has exactly these two-hole exterior replacements, all clocks. A state whose ordered hole indices are i<j and whose upper and lower exterior indices are u≥N, v<0, neutrality u+v=i+j, has the two clock descriptions
    M=u−i=j−v, n=u−j=i−v, M−n=j−i>0.
The two assignments of the upper/lower replacements to the holes give opposite determinant signs, since the column lists differ by one transposition. The heat rate in either description is Mn/N from the sum of squares of centered sea exponents (the explicit class generator/alternant proof is in `native_high_clock_exact_two_particle_hole_heat_and_cross_covariance.md`; the same algebra applies at all clocks). Therefore for every a'>0,
    P_t (E_origin X_{a'}²)−E_CUE X_{a'}²
       =(2/N²) sum_{M>n} E_{M,n} e^{-tMn/N}
                         (e^{-2a'M/N}−e^{-2a'n/N}).
Comparing with (8) in the main source proves (14) by uniqueness of the absolutely convergent power series in e^{-2a'/N} at fixed t>0, then independence of the finitely many exponentials e^{-tdQ/N} for each d. In detail the coefficient of degree d is sum_Q e^{-tdQ/N}(H_{d,Q}−H_{Q,d}); each Q is in a finite interval, with distinct rates; the coefficient on the two-hole side is sum_{Q<d} E_{d,Q} e^{-tdQ/N}−sum_{Q>d} E_{Q,d} e^{-tdQ/N}. This yields (14) for every M>n, and repeated spectra follow by polynomial continuity.

The cited full one-ratio (4), after applying heat, is
    k_N sum_{M>n} E_{M,n} e^{-tMn/N}(x^M y^n−y^M x^n).
Use (14), now regrouped over all d,Q:
    k_N sum_{d,Q} H_{d,Q} e^{-tdQ/N}(x^d y^Q−y^d x^Q).
Since |S_d(t)|²=sum_Q H_{d,Q} e^{-tdQ/N}, this is (13). Fixed-N polynomial growth of the hooks and exponential weights justify regrouping even at t=0. The sign of E is the one from the exterior assignment with upper replacing the earlier hole (M clock). For N=1 every Q=d and Z is already equal to its Haar rooted value. Haar orthogonality also gives exact global cancellation by the d,Q involution, not cancellation of each d.

## 2. A spectrum-uniform radial modulus with no pair moment hypothesis

Write B_h(z)=sum_{d≥0} β_d(h) z^d for the actual inner function in the main source; β_0(h)=overline(a_N)e^{-h}. Define the analytic Herglotz function
    C_h(z)=1+(2/N) sum_{m≥1} p_m(U)e^{-hm/N} z^m
which has positive real part on the disk, by averaging the elementary Herglotz kernels of all the roots, and C_h(0)=1. The derivative formula (10) of the main source implies on the unit circle
    ∂_h log B_h(z)=−i Im C_h(z).
For δ>0 put F(z)=δ^{-1}∫_h^{h+δ}C_v(z)dv, which still has Re F>0 and F(0)=1. Here is an elementary weak-L¹ estimate with a numerical constant. Its Cayley transform g=(F−1)/(F+1) is Schur with g(0)=0. On |F|≥T≥2, |1−g|=2/|F+1|≤2/T, using Re F>0. Put w=1−1/T; then |1−wg|≤3/T and
    Re[(1+wg)/(1−wg)]=(1−w²|g|²)/|1−wg|² ≥ T/9.
The real part has circle mean one by harmonicity (F and g extend past the circle at h>0). Thus Pr(|F|≥T)≤9/T. The boundary difference |exp(−iδ Im F)−1|² is at most min(4,δ²|F|²). Integrating its tail probability, for 0<δ≤1 it is bounded in mean by 4δ²+9δ∫_{4δ²}^4 v^{-1/2}dv≤40δ. For δ≥1 use the trivial bound 4. Hence
    ||B_{h+δ}−B_h||²_{H²}≤40δ.                                (15)
Consequently
    sum_{d≥0} ||β_d(h+δ)|²−|β_d(h)|²|
       ≤2 ||B_{h+δ}−B_h||₂ ≤2 sqrt(40δ).                     (16)
This uses only positivity and the normalized root count, including repetitions, not bounded unheated variance. In particular the fixed-height Fourier probability measures ν_{N,h}=sum_d |β_d(h)|² δ_{d/N} are uniformly continuous in total variation as h varies over positive heights (with the stated universal modulus).

## 3. Time-averaged low endpoint is an actual fixed-height atom, not an unknown diagonal sampling

Fix 0<b_0<b_1 and take t=b/N uniformly over the interval. Use u=d/N and h_γ=γ/2 for γ>0. For a single positive term in (13) (γ=β, λ=α or vice versa) define
    T_N(λ,γ;B) = (b_1−b_0)^{-1} ∫_{b_0}^{b_1}
      sum_{d/N∈B, d≥1} k_N exp(−λd/N)|S_d(b/N+γ/d)|² db.
The moving-height formula (6) rewrites the summand as
    [k_N/(4 sinh²((h_γ+bu/2)/N))] exp(−λu)|β_d(h_γ+bu/2)|².

Uniformly in all mapped spectra, for 0<ε≤1,
    T_N(λ,γ;(0,ε]) =
      [k_N/(4 sinh²(h_γ/N))] sum_{1≤d≤εN}|β_d(h_γ)|²
          +O_{fixed probes,b interval}(√ε).              (17)

Proof: partition (0,ε] into disjoint dyadic intervals (v/2,v], v=2^{-j}ε. For d/N in this interval, h=h_γ+bu/2, db=2dh/u≤4dh/v and h lies in [h_γ,h_γ+b_1 v/2]. By Tonelli and (16),
    ∫_{b_0}^{b_1} sum_{v/2<u≤v} ||β_d(h_γ+bu/2)|²−|β_d(h_γ)|²| db
      ≤(4/v)∫_{h_γ}^{h_γ+b_1v/2} sum_{d≥0} ||β_d(h)|²−|β_d(h_γ)|²| dh
      ≤C √v.
Sum the geometric series. The scalar multiplier k_N exp(−λu)/(4 sinh²((h_γ+bu/2)/N)) is uniformly bounded and differs from its fixed-height value by O(ε): N²k_N bounded, and for h in a fixed compact positive interval the derivative of [N sinh(h/N)]^{-2} is uniformly bounded. The total time-averaged mass of the moving coefficients in the band is at most 1+O(√ε) by the just-proved comparison. This proves (17).

The upper tail d/N>R is O(R^{-2}) uniformly, by the time-averaged estimate of the main source with shifted height h_γ and no exponential multiplier needed: use k_N N² bounded, db≤b_1 dh/(h−h_γ), h−h_γ≥b_0R/2, and Parseval. Thus no extremes of the moving diagonal are hidden in the full one-ratio test.

## 4. Identification of the fixed-height zero atom along any unheated weak limit

Suppose along a subsequence common-origin unheated spectra converge weakly, as locally finite point processes, to a stationary random measure Ξ of mean intensity at most one (Fatou). This allows nonergodicity and loss of intensity; no assumption of Sine or simplicity is needed. Write X_v=K_v*Ξ, where K_v is the line Cauchy probability density with Fourier transform exp(−v|ξ|). For every h>0 and R>h the exact finite identity is
    ∫ e^{-2Ru} ν_{N,h}(du)
      = E_origin exp[−∫_{R−h}^{R+h} X_{N,v} dv].              (18)

Derivation: the left is circle Parseval at radius exp(−R/N). Evaluate log |B_h|² there using the determinant logarithm, whose two arguments lie strictly inside the disk (R>h). The constant term is −2h; the remaining term equals
    −2 Re sum_{m≥1}(p_m/m)
        [e^{−(R−h)m/N}−e^{−(R+h)m/N}] e^{imθ},
which is precisely the negative integral on the right, with the harmless reflected-origin convention. Reflection can be fixed throughout and does not change the law of Λ below.

The right hand side converges to the same functional with Ξ: its finite weighted Cauchy tail outside a large spatial interval has uniformly small expected mass by exact intensity one, and compactly supported approximants are continuous for weak vague convergence. The limit has intensity at most one and the same tail bound. The Fourier measures are probability measures of mean u=1 by the finite Blaschke winding number (integrate the boundary phase derivative against dθ/(2π), or use Parseval of B and zB'). They are thus uniformly tight. Uniqueness of Laplace transforms on R>h implies their weak convergence to a probability ν_h. This identification holds simultaneously for each fixed h; total variation modulus (16) passes to the limits by testing continuous bounded functions and measure regularity.

Let Λ be the conditional intensity of Ξ given the translation-invariant sigma field. Broad Cauchy averages X_v converge in L¹ to Λ as v→∞. For precision, this is the mean ergodic statement for the spatially smoothed finite-mean stationary random density: smooth once by a fixed Cauchy kernel, apply the L¹ ergodic theorem to its interval averages, then represent broad Cauchy averaging as a positive mixture of symmetric interval averages. The mixture weights escape every bounded interval scale as v grows, and the interval averages converge in L¹ by truncation to bounded variables and the ordinary mean ergodic theorem. The Cauchy semigroup yields exactly the required broader convolutions of Ξ. It follows that
    ν_h({0})=lim_{R→∞}∫ e^{-2Ru}ν_h(du)=E exp(−2hΛ).          (19)
Indeed the exponent integral in (18) tends in L¹ to 2hΛ for fixed h. In particular the extra zero atom beyond the exact zeroth coefficient e^{-2h} vanishes if Λ=1 a.s., but not by macroscopic equidistribution alone. Jensen and EΛ≤1 show that the extra atom is nonnegative, with equality only if Λ=1 almost surely.

Combining (17) and (19), first N→∞ and then ε↓0 through continuity cutoffs, the exact low-clock endpoint of the averaged full-ratio residual (13) is
    κ [ (E e^{−2aΛ}−e^{−2a})/(4a²)
          − (E e^{−2cΛ}−e^{−2c})/(4c²) ].                  (20)
This explicitly isolates all hidden low-clock mass under the very weak hypotheses of subsequential local convergence. It assumes neither intensity retention nor ergodicity; either property must be proved for the native sequence if used. In particular Λ=1 a.s. removes the endpoint. Moreover (20) is always nonnegative and strictly positive unless Λ=1 almost surely. To see the sign, set s=2h and take the Taylor integral about λ=1 of exp(−sλ), averaged at λ=Λ:
    (E exp(−sΛ)−exp(−s))/s²
      =(1−EΛ)exp(−s)/s + ∫_0^∞ W(x) exp(−sx) dx,
where W(x)=E[(Λ−x)1_{1<x<Λ}+(x−Λ)1_{Λ<x<1}]≥0. The left function is strictly decreasing s>0 if either term on the right is nonzero, and is identically zero otherwise. Indeed a nonzero Taylor remainder weight has positive mass at x>0, and 1−EΛ≥0. This proves the claimed sign because a<c. The compact-band contribution may still cancel it; there is no assertion of a sign for the total residual.

## 5. Compact-band exact time-averaged limit and unresolved native term

For 0<ε<R<∞, for fixed γ,λ the corresponding compact-band limit of T_N is
    κ/[2(b_1−b_0)] ∫_{h_γ}^∞ dh/h²
      ∫_{ε≤u≤R, 2(h−h_γ)/b_1≤u≤2(h−h_γ)/b_0}
                         e^{-λu}/u ν_h(du).                 (21)
The factor is obtained exactly from db=2dh/u in the expression defining T_N. The relevant h lie in a fixed compact positive interval; the rescaled scalar k_N/(4 sinh²(h/N)) tends uniformly to κ/(4h²). Choose ε,R outside the union of atoms of ν_h on the height interval. This union is countable: by total variation continuity from (16), any atom of ν_h remains positive at some sufficiently close member of a countable dense set of heights. Each of those measures has only countably many atoms. In particular the two nonconstant moving-boundary points 2(h−h_γ)/b_i meet the union for only countably many h. Thus weak ν_{N,h} convergence yields the indicated inner integral for almost every h, and the compact-band multiplier is bounded there. Dominated convergence proves (21).

Equations (20) and (21) with the uniform high-tail estimate give the exact time-averaged one-positive-ratio limit along every subsequential unheated weak limit, through its fixed-height Laplace distributions (18). The native compact-band contraction is the difference of (21) for (λ,γ)=(2c,2a) and (2a,2c), together with (20). The argument removes diagonal sampling and any need for fixed-height pair-moment UI. It is not a proof of signed cancellation on this band: the true fixed-map ν_h are not evaluated. Even proving the full one-ratio family agrees with the reference would not evaluate the p≥2 positive-ratio products required by the complete point-process criterion. No full microscopic law or J2 value is claimed.
