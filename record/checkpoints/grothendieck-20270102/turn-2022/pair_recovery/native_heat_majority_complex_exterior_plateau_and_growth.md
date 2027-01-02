# Actual heat-majority plateau: complex bounded-margin exterior and growth estimate

This verifies the complex guard antecedent used in 5c3032's Poisson contour proof. It is an elementary extension of the actual dcc7c4d0 §2 heat-majority construction (TRACE2133), with its admitted slowly shrinking observing radius r and fixed buffer multiples. No new signed FUP or scalar conclusion is claimed.

Let b be the real [0,1] smooth physical cutoff, exactly one on the buffered inner region and zero on the buffered exterior. Take t=δ_heat²=h(log N)^{2K}, h=(2πN)^−1, and p_N=e^{tΔ} b, the actual periodized Gaussian convolution. For a physical complex point z=u+iη on the lift, the absolute value of each complex periodized heat-kernel Gaussian term at a real integration point is its real Gaussian times exp(|η|²/(4t)). Thus

    |p_N(u+iη)|, |1−p_N(u+iη)| ≤ exp(C|η|²/t).

If u lies in a fixed buffered plateau/exterior of margin at least c r, the corresponding small factor is bounded by the real Gaussian tail across that margin times the same complex factor:

    min_plateau/exterior ≤ C exp[−c r²/t+C |η|²/t].           (1)

Here the notation means 1−p_N on the one plateau and p_N on the zero exterior, respectively. All estimates are uniform in moving center and in coherent torus lifts by periodization. Choose |η|≤c' r with fixed sufficiently small c'; (1) is then ≤Cexp(−c''r²/t).

Apply the exact odd-degree majority polynomial B_M(p_N). In the actual fixed-margin dcc7c4d0 construction M∼(logN)^{2K+2}; for the admitted slowly shrinking margin r enlarge this fixed polylog degree by the necessary factor r^-2 (or the equivalent larger polylog choice of the native moving construction), so M r²/t ≥ c N(logN)^2. This retains M polylog, and all the fixed-order tiny ε-strip derivative/Fourier arguments from dcc7c4d0 remain valid with the rescaled smooth cutoff derivatives r^-O(1). Since the sum of absolute binomial coefficients is 2^M, the general complex bound is

    |B_M(p_N(z))|, |1−B_M(p_N(z))|
      ≤ exp[C M + C M |η|²/t]
      ≤ exp[polylog(N)+ C N polylog(N) |η|²].                (2)

The complementary majority polynomial contains at least (M+1)/2 powers of the small factor on either respective plateau. Using (1) and the bounded counterpart (or 1 plus the small factor) gives

    |1−g_N(u+iη)| on inner plateau,
    |g_N(u+iη)| on exterior
                    ≤ C exp(−c N(log N)^2)                  (3)

for |η|≤c' r and points with the stated real buffer. This is a true deep complex plateau, not merely a real sup bound with a fixed-strip analytic growth allowance. If several still-buffered complex layers are used, choose c' smaller once so that a complex coordinate polydisk of radius c''r remains in the same buffered real/imaginary region. Fixed physical complex derivatives there obey the same deep estimate with only r^-D factors by Cauchy. Consequently composition with any uniformly analytic bounded-degree relative map whose complex displacement stays in that buffer gives genuine deep sup, and fixed label-parameter derivatives there cost at most fixed polynomial factors.

For the Poisson contour application, imaginary relative gap sizes O(ρ_N|δ|+ρ_N) are much smaller than the admitted r in the exterior-boundary terms; the true deep complex bound pays their unsigned half-density sum and polynomial alias derivative factors. On the local stationary complex contour with |δ|≤c₀r and c₀ sufficiently small, the relative gap stays in the buffered one-plateau even after rotation, so g_N−1 is equally deep there. On the remaining complex region (2) is the general growth allowance, dominated by polynomial-strength contact damping/alias exponent at the specified scale inequalities. Translating this complex sup to a relative Wiener norm, where needed on analytic root arrays, still uses the separate localized functional calculus with finite-core/Taylor tails, not merely a pointwise small value.
