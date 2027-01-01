# Actual joint Gaussian guiding marks: uniform localization envelope and dense translation-interaction bound before classical summation

**Candidate lemma and scope.** Use the actual magnetic translated-cut graph of the corrected W6 lift, arbitrary chronological soft Gaussian AW guiding apertures of spatial width Δ=R/√N, R→∞ slow, and the same original unshifted periodic-root labels. The purpose is to control the ENTIRE many-mark translated response at a **fixed reference root**, including nearby/nonseparated marks, by localized positive Gaussian envelopes, and its difference from product of isolated mark responses by the actual exponentially decaying interaction. No scalar first-return identity, physical determinant cap, or full BGS result assumed. The proof uses the cyclic Green/action analytic extension in 4099284c §§1–3; the complex derivative estimates below specify the needed uniform multidimensional bounds explicitly, so they can be independently audited.

## 1. Exact mark weights and analytic remainder bounds

Let T be any k distinct physical dates in a closed word of length m≤BN (1≤k≤m), and c_i any centers from a fixed selected chart list, one for each marked date. Physical AW of a positive periodized Gaussian width Δ has exact ordinary Weyl Fourier coefficient of form

    ê_{c_i}(d)=c_Δ e^(−d^T G_N d) e(−d·c_i),
    c_Δ≈Δ²,  c Δ² I≤G_N≤C Δ² I,                             (1)

with harmless fixed anisotropy from guiding coherent Gaussian (AW adds a positive quadratic of scale h=1/N). This follows by explicit coherent overlap Fourier Gaussian (ordinary Weyl alias phase already in W_d); one can also simply define the physical guiding aperture by the corresponding exact finite ordinary Weyl Fourier series, using the positive AW construction to ensure contraction. Use cut label |d|∞<M=δ N with a sufficiently small fixed δ below the complex nonlinear graph margin (choose M half-integer). Physical Fourier tails outside cost exp(−cN R²) in operator norm; exact finite folded aliases carry phases of unit modulus. Since number chart colors may be polylog N and k≤BN, such tails beat even exp(O(N loglog N)) extra word counts and exp(O(N)) root absolute mass. No merely polynomial Fourier tail multiplied by exponentially many roots.

For fixed unshifted physical root x of length m, exact translated root with v_i=±h J d_i has same branch via cyclic Green contraction. Extract exact linear character e(Σ d_i·x_(t_i+1)) with correct magnetic-date convention, as in 4099284c. Write remaining normalized root multiplier as

    A_T(d;x)=exp[i N Ψ_T(v;x)+ L_T(v;x)],                    (2)

where Ψ_T(0)=0, DΨ_T(0)=0, Ψ_T real for real v, L_T(0)=0 is the log-amplitude ratio (including actual corrected scalar feedback and vertical determinant). Exact single-date counterparts A_{\{i\}}(d_i;x) defined using ONLY that translation at same original root. On a fixed complex polydisk max |v_i|≤δ0 in each of the 2-coordinate dates, estimates from 4099284c cyclic Green give

    |∂_(v_i)∂_(v_j) Ψ_T| ≤ C e^−c dist_m(t_i,t_j),
    |∂_(v_i) L_T| ≤ C,
    |∂_(v_i)∂_(v_j) L_T| ≤ C e^−c dist_m(t_i,t_j),           (3)

including diagonal, uniform all k≤m and real x; same estimates hold on the fixed complex polydisk. Here are the explicit log-amplitude derivative details. In the fixed actual corrected lift, the unstable slope and all vertical polynomial coordinates satisfy a cyclic contracting analytic recursion with derivative norm ≤ρ<1 on a fixed complex ball, by the literal tiny-kick estimates and strict contraction in TRACE765 G (or higher corrected analogue). The complex moved base path is obtained by the weighted cyclic Green inverse of 4099284c: first mark derivatives localized Ce^-κ dist(t,s). Differentiating twice, the source is D²g(X_t+y_t) applied to the two first derivatives, then the same localized inverse. In particular the ℓ¹ sum over t of mixed second derivative norms is bounded by C Σ_j e^-κ dist(j,s)e^-κ dist(j,r)≤C e^-κ' dist(s,r); use cyclic convolution and weaken κ. The identical argument for vertical recursion (composition with moved base path, inverse of its one-sided cyclic contraction) localizes its first derivatives and gives the same ℓ¹ bound for mixed second derivatives, including in complex polydisk. Every local horizontal log-expansion and scalar feedback term is analytic with uniformly bounded two derivatives there; sum over dates therefore has first mark derivative O(1) and mixed second Ce^-c dist by the chain rule and the two exponential convolution bounds, independent m.

For the exact geometric denominator use the analytic expanding multiplier Λ=exp Σ_t log r_t, where r_t is local horizontal expansion along cyclic complex unstable slope, uniformly close to λ and its branch log chosen near log λ. The determinant of the symplectic 2×2 linearized shifted return has eigenvalues Λ and Λ^-1 from that Riccati invariant line, so the real absolute determinant factor analytically extends as Λ(1−Λ^-1)² with fixed real sign calibrated. Thus its log contribution, combined with expanding half-density, is −½ logΛ−2 log(1−Λ^-1). The latter analytic log series is uniformly convergent because |Λ^-1|≤e^-cm on the complex margin; its first and mixed second derivatives O(e^-cm) times the above bounded local derivative sums satisfy (3), since cyclic distance≤m/2. For the vertical determinant write V=Π_t D_β R_t at the cyclic graph, each factor op≤ρ<1, with first derivatives localized and mixed second derivative ℓ¹ sum bounded just as above. Product differentiation gives ||∂_s V||≤Cρ^(m−1) and ||∂_s∂_r V||≤Cρ^(max(m−2,0)); the factors removed at most twice, sums of local derivative norms bounded. The exact analytic log det(I−V) via inverse norm ≤(1−ρ^m)^−1 has the same O(e^-cm) derivative bounds (small m uniformly bounded). This treats the true corrected vertical determinant without dropping it at arbitrary marks. Scalar correction hB is another bounded analytic local sum and even smaller. In short, all complex log-amplitude Hessian estimates in (3) follow from actual cyclic Green/Riccati/vertical derivatives, not a phase modulus estimate assuming real paths. Stationary action mixed Hessian follows the exact seam midpoint derivative (4099284c) and same moved-base localization. The row sums of (3) are bounded since all marked dates distinct.

For complex d_i=a_i+iη_i, real arrays a,η in that small v polydisk, realness of Ψ on real arrays gives by vertical contour integration and row-sum Cauchy–Schwarz

    |Im N Ψ_T(v)| ≤ C h Σ_i |η_i| Σ_j e^−c dist(i,j)(|a_j|+|η_j|)
                       ≤ C h (||a||²+||η||²).               (4)

Similarly |L_T(v)|≤C hΣ_i(|a_i|+|η_i|). For interaction log difference J_T=log A_T−Σ_i log A_i, integrate mixed derivative with all other marks in the polydisk, as in 4099284c:

    |J_T(d)|≤C h Σ_(i<j) e^−c dist(i,j) |d_i| |d_j|.       (5)

Every interpolated amplitude exp[(1−s)Σ log A_i+s log A_T], 0≤s≤1, obeys the same (4) and linear L bound. Thus A_T−∏ A_i equals J_T times the average interpolated amplitude, exactly. No smallness of total J_T needed for dense mark records.

Define the actual normalized joint mark response at the original root by

    W_T(x)=Σ_(all integer d_i in cutoff) Π_i [ê_(ci)(d_i) e(d_i·x_(t_i+1))] A_T(d;x).

Define isolated product W_sep using Π A_i; it is exactly the product of individual isolated scalar marker sums with the same cutoff. We claim uniformly in k,m,root and chart colors,

    |W_T(x)| + |W_sep(x)| ≤ C^k Π_i ΦΔ(x_(t_i+1)−c_i)+Tail,
    |W_T(x)−W_sep(x)| ≤ (C^k/R²) Σ_(i<j)e^−c dist(i,j)
                           Π_i ΦΔ(x_(t_i+1)−c_i) + Tail,     (6)

where ΦΔ is a periodized positive Gaussian envelope CΣ_n exp(−c|x+n|²/Δ²), and Tail≤exp(−c N R²+C k log R +C logN) (constants fixed). This Tail suffices after all schedules of polylog many colors and even all classical roots, as above. The broadened envelope Φ is deliberately not the original physical aperture; it bounds translated-cut marker amplitudes, not a new randomization.

## 2. Analytic Poisson cutoff avoiding illicit discrete contour shifts

We give precise way to make multidimensional Poisson summation/contour deformation legitimate despite action definition only inside a complex polydisk. For each of the 2k real label coordinates choose M=half-integer≈δ N (δ sufficiently below δ0), and analytic taper

    P_M(z)=[1−(z/M)^(2L)]²,  L=floor(a0 N R²),              (7)

with fixed small a0>0. It equals essentially 1 in the central label range, vanishes to order two at ±M, and is entire. Multiplying by its product over coordinates changes the original truncated integer sum by ≤exp(−cNR²+Ck) in absolute response. Indeed for any coordinate with |d|≤M/2 the factor differs by O(2^−2L), while |d|>M/2 has Gaussian penalty exp(−cΔ²M²)=exp(−cNR²). On the real slice A_T phase unit modulus and |A_T|≤exp(C hΣ|d_i|), absorbed by the gaussian per coordinate (complete squares), so multiply all other integrated/summed Gaussian factors c_Δ with C^k. Same for W_sep and their difference. Large tails from not-truncated physical Weyl sums, if needed, are separately handled by the actual expansion/graph bound; no root-count multiplication of a merely inverse-polynomial edge error.

Extend the real tapered integrand by zero outside [−M,M]^(2k); it is C¹ at each boundary since P_M has double zero, with piecewise analytic second derivatives. Its Fourier transform is absolutely summable on the integer lattice (integrate by parts twice per coordinate; the mixed derivative norms for fixed N,k finite, which is all needed for the Poisson identity). Center linear phase e(Σ d_i·w_i) with w_i=x_(t_i+1)−c_i (modulo torus, chosen centered). Exact Poisson gives sum of continuous box integrals with alias linear phases e(Σ d_i·(w_i+n_i)), n_i∈Z². The finite-N continuous extension used is precisely the analytic action ratio after linear phase extraction; no shifting a discrete sum directly and no extension of winding integer choices in complex d except the periodic local remainder already justified.

For each alias and real-coordinate frequency l=w+n choose imaginary shift η=sign(l) min(κ |l|/Δ², κ0 M), with κ,κ0 fixed sufficiently small. In each coordinate deform the box interval to its horizontal translated segment plus its two vertical sides; all complex label arrays stay in analytic v polydisk since M and cap small enough. The 3^(2k) products are legitimate exact multivariable holomorphic contour deformation (iterated one-variable Cauchy). On any shifted segment the taper has bound

    |P_M(a+iη)| ≤ C exp[c0 Δ²(a²+η²)]                     (8)

with c0 as small fixed as desired by reducing a0 in (7), independently of N,k. Indeed for |z|≤M/2 trivial, and above use log(1+|z/M|^(2L))≤C L |z/M|² plus constant, with L/M²≈a0 R²/N≈a0 Δ². This also covers vertical sides. Gaussian modulus in (1), (4), linear L and (8) together are bounded by C^k exp(−c1 Δ²Σ a²+C1 Δ²Σ η²), since h/Δ²=R^-2→0, and completing square absorbs C hΣ|a| (per-coordinate factor C). Multiply linear phase modulus exp(−2πΣ|l| |η|): on horizontal segments chosen shifts, selecting κ small gives exponent gain ≤−c min(|l|²/Δ²,N|l|) in each coordinate. Integrate real a Gaussian; prefactor c_Δ≈Δ² per 2-coordinate mark exactly cancels scale Δ^-2 of each Gaussian integral. Sum all aliases separately; large alias branch exponential N|l| dominates, small alias branch gives ordinary periodized Gaussian e^−c|l|²/Δ², with uniform C^k factor. This is the main bound of first line (6) for the all-horizontal contribution.

Boundary products: a vertical side has Re d=±M, so retain Gaussian exp(−cΔ² M²)=exp(−cNR²) per such coordinate. For alias frequency |l|≤C R², at most O(R²) choices and side length ≤κ0 M=O(N); all extra polynomial factors per vertical coordinate absorb into exp-small boundary penalty. For large |l|, near endpoint y=0 use the double zero explicitly:

    |P_M(±M+i y)| ≤ C (L/M)² y² exp(C L|y|/M), 0≤|y|≤κ0 M.

This follows from |(1+i y/M)^(2L)−1|≤C(L|y|/M) exp(C L|y|/M) by line derivative. Since L/M=O(R²), for |l|>C R² the linear phase e^−2π|l||y| beats this exponential; integrating y² gives C R⁴/(1+|l|)^3, summable over aliases. Uniform cross-interaction terms are already absorbed as in (4) by quadratic sums; on vertical side their positive imaginary-quadratic contribution absorbed into its retained Gaussian and for horizontal coords into main gain. With k≤BN, summing all horizontal/vertical product terms (at least one boundary coordinate for an error) yields Tail≤exp(−cNR²+C k log R+C logN): per horizontal alias sum already constant; per vertical polynomial N factor can be absorbed separately into its own exp-small penalty, and the combinatorial 3^(2k) cost exp(Ck). This proof keeps the alias series absolutely summable after deformation, not a conditional harmonic endpoint summation.

For the second bound of (6), insert the interaction factor (5) with the interpolated amplitude in the same integrals. For each selected pair i,j the Gaussian real integral of h|d_i||d_j| after shift costs C h/Δ² times (1+|w_i+n_i|/Δ)(1+|w_j+n_j|/Δ) on its two horizontal localizations; use broadened Gaussian to absorb these two polynomial factors uniformly, including capped large shifts. h/Δ²=R^-2. Sum pairs with exact e^-c dist. Boundary terms have additionally h k² M² polynomial in N,k, absorbed into Tail. Taper replacement errors for interaction same superexp bound. This proves (6) from the stated exact analytic root-response derivatives. The proof is uniform all k and allows interleaved two-dimensional marks, with no artificial phase independence.

## 3. Consequence for full soft exterior record expansion at a fixed root

For a sparse group of Gaussian centers, let g_tot=Σ_c g_c with coefficients scaled by fixed positive constant ensuring 0≤g_tot≤1 (separated centers, sum uniformly bounded; actual AW soft aperture E_tot positive ≤I). Let Φ(x)=Σ_c ΦΔ(x−c), uniformly O(1) if centers separated by CΔ. For fixed attenuation 0≤θ≤1, expand all chronological marks of Q=I−θ E_tot on the fixed reference root using the exact translated graph bijections. Whenever keeping the unmarked reference weight factored, the difference between the exact summed mark multiplier and the product of isolated scalar markers obeys, by (6) and expanding subsets T,

    |W_full(x) − Π_t[1−θ χ̃(x_t)]|
      ≤ (C/R²) Σ_(s<t)e^−c dist(s,t) Φ(x_s)Φ(x_t)
                      · exp(C Σ_t Φ(x_t)) + negligible Tail, (9)

where χ̃ is the exact sum of isolated mark responses (with its chirps), and C absorbs θ, per-index Gaussian constants and product expansion. Indeed fix a pair of marked dates in the interaction envelope, sum freely over all other marked dates with positive factor CθΦ; the resulting product ≤exp(CΣ Φ). Tail remains negligible after 2^m subset choices and polylog chart colors per mark because R²=(loglog N)^2 dominates loglog N; also before summing root absolute pressure. Isolated marker approximation (spectral peer's local complex Gaussian calculation) still needed if one wants replace χ̃ by a positive classical mark; (9) itself does not.

This makes precise why a rare chart union with actual return-free horizon T=c log N could control dense quantum translation interactions in a positive selected-family envelope: enlarge Gaussian supports by √log N to lose superpolynomial tails, then pairs of hits within T are absent and far pair factor e^−cT is polynomial small; more refined classical rare-hit exponential moments or flight endpoint conditioning can be used to average exp(CΣ Φ). At sparse effective dimension D_tot=(logN)^α<logN, the known slow-range source/clock/label absolute envelope is N^o, so a polynomial saving can beat it without exponential root pressure. However to apply (9) to the actual **signed completed** geometric numerator/denominator excess-profile selection, one must still justify grouping marked trace-log cycles by unshifted primitive profiles, including proper repeats, and control scalar marker relative approximation at the relevant cutoff parity. Full quantum Q survival and generic noncommon-flight cancellation are not proved here. This lemma is the local dense-mark localization bridge, stronger than sparse separated mark factorization alone.
