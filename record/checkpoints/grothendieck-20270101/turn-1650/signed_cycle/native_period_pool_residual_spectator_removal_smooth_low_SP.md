# Pressure-free removal of residual occupied matched period factors on smooth early-clock tests

**Actual scoped companion** to 166abc26 and exact weighted 5b4880f8. On the literal unprojected SP radial microscopic marker, one can also remove the residual universal matched factors in EVERY occupied long period simultaneously, with error O_a(η²) on smooth clock tests at p≤ηN (η fixed, then ↓0). This uses a relative complete-period product bound, not a global absolute contaminated-core norm. For normalized unprojected mixed marker derivatives the same O(η²) holds using a much smaller complex marker circle. The bare signed excess target remains open; this is not arbitrary sharp clock coefficient norm, nor a finite triangular canonical projection estimate.

Use Q=2N and actual exact singleton A_s=L_s mod I_Q by 5b4880f8 §3, with L=√Nlog^B N as there (or use approximate physical166abc26, exp-small additional error). Let C_s=F_s−A_s actual weighted contamination; through Q, F_s=L_s+C_s=L_s(1+R_s U_s) where U_s=C_s/(R_s L_s) formal. To leave only the bare contaminated factor, define analytic low-period replacement

    F_s^ren = L_s +(F_s−L_s)/R_s,

for L≤s≤P=floor(ηN), leave all other actual periods unchanged. Its germ through I_Q is L_s(1+U_s), preserving actual unbalanced clocks; outside this finite coefficient range no profile equality asserted. Full product via continuation is F_ren=F·∏_(L≤s≤P) (F_s^ren/F_s) (all finite ratios analytic in stated disks).

Fix a>0, |z|,|w|≤r=e^(−a/N), T=S=e^(a/N). Exact complete-period trace log of 166abc26: signed first lap |S_(s,1)|≤CN/s, but here |1−T^s|≤C_a s/N for s≤P≤N. Therefore **uniform** |log F_s|≤C_a (higher laps absolutely geometric, actual ||Tγ||≤.415^s), so both |F_s|,|F_s^-1|≤C_a. True light L_s bounded. Since R_s=exp[Y_s/s], Y_s=(zw)^s(1−T^s)(1−S^s), we have |R_s−1|+|R_s^-1−1|≤C_a s/N², uniformly. Then exact relative comparison

    F_s^ren/F_s = R_s^-1 +(1−R_s^-1)L_s/F_s

differs from1 by ≤C_a s/N². Summing s≤P yields total O_a(η²). FULL actual F=D_U(zT)/D_U(z) · D_{U*}(wS)/D_{U*}(w) bounded by e^a, so

    sup_(|z|,|w|≤r) |F_ren−F| ≤ C_a η².              (1)

If using approximate166abc26, F'_s=F_s−ε_s gives same uniform block inverse, and product difference exp-small as there; (1) unchanged. No general absolute contaminated profile norm.

Define diagonal neutral generating function for |u|≤1 by exact common-origin integration

    G_F(u) = ∫_0^(2π) F(r e^{iθ}u,r e^(−iθ)) dθ/(2π)
           = Σ_(p≥0) r^(2p) Z_p u^p.

Thus sup_|u|≤1 |G_ren−G_F|≤C_aη². For any fixed f smooth compact support on R, taking values on nonnegative clocks (negative coefficients absent), the Fourier kernel K_P(φ)=Σ_(p∈Z) f(p/P)e^(−ipφ) has uniformly bounded L1 dφ/(2π): directly |K_P|≤C_f P and |1−e^(−iφ)|² |K_P|≤Σ|Δ² f(p/P)|≤C_f/P, so integral of min(P,1/(Pφ²)) bounded. Hence

    |Σ_(p≥0) f(p/P) e^(−a) r^(2p) (Z_p^ren−Z_p)| ≤ C_(a,f)η².

This controls every fixed smooth early test supported p≤P (or smooth extension negative p irrelevant); evaluating G at u=e^(−b/P) also controls corresponding full Laplace test by (1). A sharp indicator or arbitrary bounded clock sequence is NOT covered by this argument: the necessary kernel L1 may grow, and direct coefficientwise error Oη² alone cannot be summed P times.

For actual unprojected pair clock mixed derivative at T=S=1, use complex polydisk |T−1|,|S−1|≤c/N² (small fixed c) with same r. Exact physical scalar determinant factor ratio differs from1 per eigenvalue by ≤C N|T−1|=O(1/N), so full ratio sup bounded uniformly; |zT|,|wS|≤1 for all large N. Period log bound improves |1−T^s|≤Cs/N², |log F_s| small, uniform inverse. Now |R_s−1|≤Cs/N⁴ and product sup error C P²/N⁴. Cauchy for ∂_T∂_S at1 costs O(N⁴), then conventional pair normalization N^-2 gives error C P²/N²=O(η²), uniform diagonal u. Smooth kernel test same. This is consistent with the known matched early ramp O(η²); it controls residual occupied long spectator influence without extra assumptions, not the remaining bare unmatched low-band slope o(η) needed in the Kac-density criterion. The physical true phase projection for canonical high band uses full marker phases and does not have the full F uniform bound assumed here, so no J2 estimate follows.
