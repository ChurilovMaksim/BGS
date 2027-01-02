# Native small terminal Weyl mark: signed Fourier-algebra transfer at Heisenberg
This is an actual marked-trace comparison, strengthening TRACE1524 (exact physical terminal translation ratio) and TRACE1517 (independent-date Wiener extension) by the **localized relative** ℓ¹ contraction, then using TRACE1521's complete signed marked-word estimate. No new unsigned periodic-root entropy estimate is used. It applies at every fixed proportional Heisenberg clock, and to smooth shrinking localized symbols whose fixed-strip Fourier norms grow subpolynomially. It does not evaluate their signed root sums.

## 1. Exact independent-date algebra and local relative displacement
Retain ordinary Weyls of TRACE1496, literal F=L+g_τ, and exact corrected ordinary root coefficient β_m(x)=c_(m,0,x). On one independent formal torus variable X_j at each cyclic date use the smaller algebra A'_m of TRACE1517 §6,
    ||f||_ρ = Σ_(multi-k) |f_multi-k| exp(ρ Σ_j |k_j|_1), ρ=.01.
It is unital, submultiplicative, and real evaluation contractive. Fixed component vector/matrix norms and cyclic sum-of-dates norms are those of TRACE1517. For physical v=Jk/N, small |v|, solve in this algebra
    w_(j+1)−Lw_j = g_τ(X_j+w_j)−g_τ(X_j)−v 1_(j=m−1).
The exact cyclic Green inverse has sum and sup norm at most 3 (TRACE1517 §2). On a fixed small algebra ball (say ||w_j||≤10^-6), the horizontal Picard ODE of TRACE1517 §3 has derivative norm <10^-20 in its input increment; the smaller norm A'_m §6 only improves the real-shift bounds. Thus contraction gives the unique actual relative displacement with
    Σ_j ||w_j||_ρ≤C|v|, sup_j||w_j||_ρ≤C|v|.
For explicit verification, fixed point contraction in the sup norm keeps the solution in the ball for |v| small enough independent of m; summing the equation after applying the ℓ¹ Green inverse gives Σ||w||≤3|v|+3·10^-20 Σ||w||. Evaluation on the true ordinary orbit gives precisely the branch continuation from v=0, by the uniqueness of TRACE1523's relative equation (including its single terminal deck forcing). All quantities here are periodic in X_j; no analytic extension of the global structural conjugacy is assumed.

## 2. Localized relative full vertical graph and rate sums
Use the actual 31-coordinate polynomial ODE of TRACE765 §§C,D and TRACE1517 §3,6. The bare graph push has norm ≤λ^-1<.172 and its exact kick map on the 10^-6 algebra graph ball has derivative perturbation ≤10^-7, by the already given coefficient-sum estimate 10^19, finite support ≤10, and literal τ. These are Banach polynomial evaluation bounds, not conversion of high-dimensional pointwise sup to Wiener norm. The same coefficient-sum proof bounds the derivative in an input base increment by a constant C: differentiate each Fourier factor (cost ≤20π times the bounded L matrix) and use the exact finite Picard variational equation. We only need a fixed finite C, not a sharp τ factor.

Let ξ^0_j and ξ^v_j be the two cyclic vertical arrays constructed in this same algebra by the strict graph contraction, respectively using base X_j and X_j+w_j. Their recurrences have no terminal vertical forcing because pure magnetic translation has identity derivative and acts trivially on the vertical coordinates (TRACE1523). The exact one-step difference gives
    ||ξ^v_(j+1)−ξ^0_(j+1)||_ρ≤.2||ξ^v_j−ξ^0_j||_ρ+C||w_j||_ρ .
Consequently Σ||ξ^v−ξ^0||_ρ≤C|v|, uniformly in m. The integrated scalar rates a_j,b_j of TRACE1517 are analytic functions of the same local base and graph inputs; the identical finite variational coefficient estimates bound their derivatives by C. Therefore
    ||Σ_j(a_j^v−a_j^0)||_ρ + ||Σ_j(b_j^v−b_j^0)||_ρ ≤ C|v|.
This is the crucial relative improvement over the absolute O(m) rate bound of TRACE1517. Every operation is an actual finite cyclic algebra evaluation; no infinite product of Hölder graph Fourier coefficients is taken.
In TRACE1517's exact amplitude convention Λ=λ^m exp(2Σa), B=Σb and A=Λ^-1/2(1−Λ^-1)^-1 exp(B/N). The already established individual rate bound ||a_j||≤10^-7 gives ||Λ^-1||≤(e^(2·10^-7)/λ)^m<.2^m. The inverse determinant factors are convergent Neumann series in A'_m. Hence the exact translated/ordinary amplitude ratio has representation R_amp in that algebra with
    ||R_amp−1||_ρ≤C|v|.
Indeed the Λ ratio uses only the relative sums above, while ||Λ_v^-1−Λ_0^-1||≤C .2^m |v|; exponential and resolvent differences in a unital Banach algebra give the claimed bound. On the true roots this is the exact half-density and corrected vertical scalar ratio, omitting only the same exponentially contracting vertical determinant omitted in β and Z of TRACE1496.

## 3. Exact small terminal phase, on actual root coordinates
Use TRACE1524's exact magnetic triangle and relative connector ribbon formula. In the independent-date algebra define b_j(t)=F(X_j+t w_j)−F(X_j)=tLw_j+δb_j(t), interpreting the difference by the same periodic Fourier ODE, so no nonperiodic X_j appears. The uniform derivative of g_τ in its input yields
    ||δb_j(t)||_ρ≤C t||w_j||_ρ, ||∂_t δb_j(t)||_ρ≤C||w_j||_ρ .
Thus C_j=(1/2)∫_0^1 σ(b_j(t),∂_t b_j(t))dt has norm ≤C||w_j||_ρ², also directly by the exact vanishing of the bare self-wedge. In particular ||Σ C_j||_ρ≤C|v|². The magnetic terminal ratio on the true roots is exactly
    e(k·X_0) exp(iπ k·w_0−2π i N Σ C_j).
All deck factors and the common calibration cancel by the original TRACE1524 chord sign, not by replacing the actual x_0 with a bare orbit point. Hence the finite coefficient ratio on each continuing branch is
    c_(m,k,x_v)=β_m(x)e(k·X_0)(1+R_(m,N,k)(X)),
where
    ||R_(m,N,k)||_ρ≤C (|v|+N|v|²) exp[C(|v|+N|v|²)].
Uniformly for |k|≤N^α, any fixed α<1/2, this is at most C (|k|+|k|²)/N for all large N. k=0 has exact R=0. In particular no e^(const·m) or e^(τ N |v|) remains in this actual-coordinate small-mark comparison.

## 4. Whole signed root transfer and actual quantum trace
Apply TRACE1521 (6) at the trivial deck character to e(k·X_0)R. Its complete signed trace estimate gives
    |Z_m(k)−Σ_(Fix F^m) β_m(x)e(k·x)|
          ≤ C e^(ρ |k|_1)(|k|+|k|²),   |k|≤N^α.                   (1)
Constants may depend on fixed upper proportional clock B. Although TRACE1521 (6) is stated on cN≤m≤BN, its proof from (1) therein uses only m≤BN and exponentially small omitted vertical determinant O(e^−cm); hence the same estimate, with an additional harmless C||marker||_ρ e^−cm term absorbed, applies once m≥C_0 log N. This is also the range in which the quantum comparison below is uniform; no short-clock graph trace approximation is required.

TRACE1496's actual pure guiding mark comparison and the proof in native_planck_area_root_frame_independent_cycle_sewing give, for m≥C_0 logN and m≤BN,
    |Tr(W_k U^m)−Z_m(k)|≤C_B.
Indeed the inner-band trace is O(N 2^−(m−1)), outer marked-band compression error O(N^-1), and ||B_N^m−U^m||≤C m N^-2 exp(Cm/N²), costing O(1) after ordinary trace; the graph vertical determinant correction is exponentially small. These proofs apply for every fixed B by the same norm telescope (the original displayed band used B=2); if only the original corridor is wanted, take B≤2. Combining with (1),
    |Tr(W_k U^m)−Σ β_m(x)e(k·x)|
         ≤ C_B [1+e^(ρ|k|_1)(|k|+|k|²)].                      (2)
This is a signed whole-root comparison. It is not a term-by-term unsigned approximation of the quantum trace.

## 5. Smooth physical positive aperture and normalized field transfer
Let f_N be a real centered periodic Gaussian of width δ_N=(log log N)^−1 (any inverse iterated log admitting the following bound is allowed), with amplitude chosen so that Σ|hat f_N(k)|≤1/2, uniformly in its prescribed center. This is possible because its translated Fourier coefficients have nonnegative absolute Gaussian magnitudes and its unshifted peak is uniformly bounded. Put g_N=f_N² and C_N=Op_N(f_N)^*Op_N(f_N), using exact ordinary Weyls. Then 0≤C_N≤I/4 exactly by the unitary Fourier expansion, and a_N=Tr C_N/N∼δ_N². Exact Weyl multiplication gives
    ||C_N−Op_N(g_N)||≤C N^-1 (Σ |k||hat f_N(k)|)²=N^-1+o(1).
The normalized trace assertion follows from the same exact expansion and Gaussian alias tails (only frequencies multiples of N have nonzero trace), and g_N has area ≍δ_N². All fixed-strip weighted Fourier moments of f_N,g_N at ρ and 2ρ are N^o(1): complete the square in exp(ρ|k|−c δ_N²|k|²) and note δ_N^-2=(loglog N)²=o(logN). This smooth Gaussian aperture satisfies the same short-time relative QE estimate used for smooth C in the optical Ward (fixed derivative norms inverse iterated logs), independently of any hard-plateau FUP gap. It is a positive analytic physical localized operator, without claiming the deep heat-majority projector construction has this fixed-strip norm.

Multiply (2) by hat g_N(k) and sum. On |k|>N^α use the trivial quantum trace O(N), and TRACE1521 whole signed root bound CN exp(ρ|k|_1) for the corresponding real Fourier word. The Fourier norm at 2ρ makes both tails exponentially small in N^α, up to N^o. The C_N-versus-Op g_N operator error costs N^o in ordinary trace. Therefore uniformly for m in the above corridor,
    Tr(C_N U^m) = Σ_(Fix F^m) β_m(x) g_N(x)+O(N^o(1)).           (3)
This solves the small smooth terminal mark conversion at the required additive scale; no relative error involving |p_m| or unproved square-root trace bound.

For fixed B and any bounded clock weight supported in [C_0 logN,BN], divide each trace by a_N N and form its angular Fourier series. Parseval under the single common origin shows the error replacing the actual trace by the right side of (3) is O(N^-1+o(1)) in squared L² norm, uniformly over bounded weights. The same transfer holds simultaneously for finitely many fixed interior radial heights and derivatives therein after such a clock cutoff, and for real/conjugate Fourier parts.

For the COMPLETE actual positive weighted Poisson/Herglotz field, use a smooth cutoff χ(m/(BN)) equal to one for |m|≤BN/2 and zero for |m|≥BN, retaining 0≤m<C_0 logN as their exact quantum modes. Its omitted high tail has L¹ norm O_s(exp(−sB/4)) uniformly in N: the scalar Fourier multiplier φ(u)=(1−χ(u/B))exp(−s|u|) has ||φ||_1+||φ''||_1=O_s(exp(−sB/4)); Poisson summation on the circle yields a periodic kernel of L¹ norm ≤C||Fourier(φ)||_1, bounded by these two norms. The weighted spectral measure Tr(C_N E_U)/(a_NN) is positive of mass one, so convolution preserves that tail estimate. The sign(u) conjugate kernel is also smooth away from zero because of the cutoff; it has the same estimate. Height derivatives at any fixed positive s are treated with finite extra polynomial |u| factors. Thus in iterated limits N→∞ then B→∞ the complete field can be represented by this signed marked root series plus the explicitly retained very short exact modes. For the difference fields R_b−R_c the retained m<C_0 logN contribution is automatically negligible, even uniformly in angle: |Tr(C_N U^m)|/(a_NN)≤1 and |e^−bm/N−e^−cm/N|≤C m/N, sum O(log² N/N).

Any bounded continuous functional of finitely many such screened fields transfers by convergence in probability (with compact cutoffs/exponential suppression as in f62ac0f6 and 7ea21870). In particular this represents the scalar weighted real outer diagnostics in the complete bounded optical Ward at fixed heights. It does not give their signed value or control an unscreened Hilbert-tail product.

## 6. Scope
Equation (3) is a genuinely new small-Wiener transfer of the actual native signed terminal Weyl mark to an ordinary localized root mark, using actual physical phases, cyclic relative localization, and the complete marked trace theorem. It allows a fixed smooth Gaussian aperture and finite positive-width bounded field observables without an O(N) per-clock uncertainty. What remains is an actual signed estimate of the resulting marked periodic-root Fourier law at lengths m∼N. Neither the absolute half-density pressure nor relative QE, and neither the pure-guiding nor the localized transfer identity, evaluates its mixed covariance. No central Ward zero, positive upper pin, J₂ or Sine₂ is claimed.
