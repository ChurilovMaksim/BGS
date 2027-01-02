# Actual primitive half-clock: finite inverse-line Taylor marks and enlarged asymmetric exponent chambers

**Native candidate, independent review required.** Retain the exact 4d36/806af14a nonlinear primitive P_t and original j=0,1. The support-weighted area transfer e3c56348, independently audited, gives for d≤100L:

    N^-1 Σ_d |C_{d,N}(j) − Σ_(r,s≥1,r+s=d+j)P_r conjugate(P_s)| = O(N^-.97).

We establish a stronger direct estimate of the actual antidiagonal summands. Let x=t/L, D=d/L, H=log λ>1.76. Define conservative exponents (clipped at zero)

    B_early(x) = 1.98 max(0,1-x),
    B_mark(D) = max(0,min(.594,.494 D−1.012)),
    B(D,x) = max(B_early(x), 1_(x≥1.001) B_mark(D)).                      (1)

For both dates r,s≥1 with r+s=d+j, any subset of these exact genuine primitive antidiagonal terms within d≤100L satisfying

    B(D,r/L)+B(D,s/L) ≥ 1.015                                           (2)

has total N^-1 sum of absolute values O(N^-.005), with all parity and physical clocks retained. This is a result on the true antidiagonal after support transfer, not a deletion of an arbitrary marked subset of the original calendar field. In particular for every d≥3.08L through d≤100L, **all anti-diagonal terms with both r,s≥1.001L** are negligible (at D=3.08, twice the marked saving is 1.01904). Thus previously required both calendars ≥1.55L are lowered almost to the physical Lyapunov date. The mixed asymmetric chamber includes e.g. d≥2.5L and one date ≤.59L with the other ≥1.001L; for d≥3L one date ≤.72L suffices. The intrinsic critical zone r,s≈L, d≈2L remains open. The separately proved full upper slip sector d≥4.2L and all negative calendars may be combined with this result, as may the low signed prefix, but not a claim of full half or J₂.

## 1. Use the actual filled nonlinear primitive, not the annular field

At each true d-periodic anchor X, Y=F^tX, set l=R_t(X)^-1 and v=Nl. Formula (2) of 4d36 gives the primitive as v times an integral over the full fixed-scale unstable interval U(Y)=[−a_-(Y),a_+(Y)] and actual signed stable intervals V(X), using physical product density a_X. The two exact switch points and ribbon are those of 806af14a §2. By true axis normalization and area invariance (11f97d1f (1)–(3)), a_X(lu,b)=1+O(l^.99), uniformly on the filled unstable interval (including zero). True ribbon phase after dividing by v is (1−R_d^-1)u b+O(l^.99); actual half density differs from one by O(l^.99), uniformly. These identities follow before the fill from actual product charts, and extend to the fill by integrating from a=0, not by inserting unobservable new orbit segments. They are valid for every fixed log box d,t≤100L by the same bounded charts and uniform root estimates as 806af14a. The true two-sided defect D_d v_h must be retained. At the centred slide j0=floor(t/2), the input/output/crossing and d-long shadow comparison are within O(λ^(-β t/2)) of the short anchor orbit; stable and unstable defect tails contract. As in the preceding upper-tail source 63b954cc, ||v_h||_(C^.985)≤C/N implies

    D_d v_h(p) = −S_d v_h(X)+O((d+1)N^-1 λ^(-.48t)),                   (3)

uniformly on the entire filled rectangular primitive. Here the primitive phase A_X(N) is the same inverse action of 4d36, including its original deck signs. The signed loop word is unchanged by the slide and repeated geometric roots are retained.

## 2. Finite expansion of the genuine frequency, retaining endpoint moments

For t≥1.001L and all sufficiently large N, v≤N^(-.000994) by R_t≥e^{(H−10^-5)t} (H>1.76; the exact exponent at x=1.001 is −.00099431...). Replace the zero-order density by 1, the normalized phase by u b and retain the factor exp(−iS_d v_h) using (3). The relative error of this approximation against the positive primitive size v is

    O((1+v)l^.99 + v R_d^-1 + (d+1)N^-1 λ^(-.48t)).                   (4)

No approximate area of a whole period or free deck phase is used. On bounded U×V, Taylor-expand e(vub) through degree K=1200. Uniform remainder ≤C_K v^(K+1)≤C_K N^-1.19 (constant may depend on fixed K). Each term is an exact product of genuine one-end signed moments

    v (±2π i)^k v^k/k!  [∫_U u^k du] [∫_V b^k db],    0≤k≤K.            (5)

These moment functions (including U filled and V genuinely two-signed) in the corresponding normalized coordinates of X and Y have uniform C^.99 norms after bare pullback, with constants dependent on k only: the true fixed-aperture endpoint functions have those norms by bb7a §1; taking the polynomial primitive at each endpoint preserves Hölder on the compact range. The same holds for the bounded chart conversion κ ratios raised to k+1. No independence of endpoint labels is postulated.

Thus to estimate P_t, (5) requires the ordinary short anchor orbit phase times half-density R_d^-1/2, the inverse line R_t^{-(k+1)}, and two ordinary Hölder functions of the actual endpoint positions. The prefactor is N^(k+1). The antidiagonal constraint r,s≥1, r+s=d+j, j=0 or1 ensures t≤d, so the exact chronological line is allocated b=k+1 on the first t dates and b=0 on the remaining d−t; no wrap. For every fixed 0≤b≤1201 the scalar line is the same literal TRACE1540 generator with −2b g_d a_d. It changes no finite degree shift or underlying vertical dynamics. Its coefficient factor ≤2402 is below the available 10^24 polynomial/10^34 form/10^44 gap ceilings (base 10^18/10^28/10^38 in TRACE1540 §2). Normalize out λ^-b first; same kick-after-bare radius and trace norm bounds as in 63b954cc with the fixed enlarged coefficient. On the common adapted packet norm one gets ||E_(0,b)||_*≤λ^-b exp(.003), ||E_(0,b)||_1,*≤C λ^-b N. This is only this fixed finite set of twists, **not** b growing with N. The corresponding chronological trace for two fixed bare endpoint characters and the actual graph feedback exp(B_d/N) therefore costs C N λ^{-(k+1)t} exp(.01d), retaining the actual inverse orientation (conjugate graph if needed). The same actual comparison as bb7a §2 converts the geometric and vertical determinants to R_d^-1/2 with relative O(.2^d+5^-d), with true positive multiplier R_t and endpoint κ conversion. Since d≥t≥1.001L here, these determinant errors have exponents below -.9 (indeed 5^-d≤N^(-.91 d/L), .2^d identical). For each k the normalized geometric majorant contains factor (N e^{-(H−10^-5)t})^k=v_max^k≤1, so the finite K sum introduces no growing rate, only a fixed constant. Same for the corresponding trace factor (N λ^-t)^k≤1. This avoids an erroneous exp(K δt) loss counted twice.

## 3. Two Jackson marks and one first-order phase correction

Take endpoint Jackson degree M≈N^.6. d≥1.001L implies M may be slightly larger than λ^(d/2) for d<1.2L, but TRACE1483's exact digit identity has 2log_λ M+O(1)≤1.2L+O(1)=O(d) digits, so each cyclic residue receives at most a fixed number even there; this is the only use of its advertised λ^(d/2) cutoff, and its Green budget remains O(d). For each endpoint norm the sup error is O(M^-.99) and Wiener ≤C M^.01. The translated second string is modulo the genuine period. The bounded alphabet gives adapted norm 1+o(1) per step independently of N (finite K, common packet norm). Actual phase exp(−i S_d v_h) differs from graph scalar exp(B_d/N), but their ratio is a unit exponential exp(S_d w_N) with a genuine C^.7 bare scalar ||w_N||≤C/N, as in 63b954cc. Expand it to first order before taking absolute values. For each of its d extra terms, use degree N^.2 on N w_N, with coefficient Wiener O(N^.06), sup error O(N^-.14). This is only a third bounded-digit string throughout the same d dates, so the same exp(.01d) budget applies; constant factors absorb the finite harmonic count. The quadratic remainder costs C d²/N² relatively. No identification of the two feedback representatives is assumed, and the order-1/N ground contribution is not discarded unsigned.

Divide the resulting estimate of P_t by the common unsigned scale N λ^(d/2-t) exp(10^-5(d+t)); for t≥1.001L, d≤100L, it is at most

    C polylog(N) [ N^1.012 λ^(-d/2) exp(.01d) (1+(d/N)N^.06)
                  + N^-.594 + N^[−.99(1−10^-5/H)*1.001]
                  + N^-1.19 + .2^d + 5^-d + (d/N)N^-.14 + d²/N² ],     (6)

where the density term notation means power exponent −.99(1−10^-5/H)·1.001, not a numerical multiplier. The terms of (4) are bounded by these indicated terms (vR_d^-1 and the scalar comparison have stronger powers or the determinant term up to harmless constants). For clarity at d≥1.001L the determinant exponents exceed .9, hence are stronger than .594. The positive geometric bound can be used if the trace term in (6) grows. Because .5−.01/H >.494, this yields precisely B_mark of (1). For t<1.001L the bound of 806af14a gives a direct relative gain: |P_t|≤C polylog N e^{(H+η)d/2} min(v_max, v_min^(-.98)) where v_max=Ne^{-(H−η)t} and v_min=Ne^{-(H+η)t}. Equivalently against the same scale P_t has gain N^(-B_early(x)+1.98η/H) (only x<1 matters). This estimate actually holds at all t and may be combined by taking the larger exponent B of (1).

## 4. Canonical scaling and adverse boundary

The product of common scales for r+s=d+j is N² λ^-j exp[η(2d+r+s)] and canonical division is N^-1. With d,r,s≤100L+1, the geometric drift costs at most N^.00228 (H>1.76), and both early losses total <.00003. Thus (2) yields N^(-.01269) before polylogs. Summation over the exact finite antidiagonal and slips retains O(N^-.005). At both dates ≥1.001L and d≥3.08L the bound 2 min(.594,.494*3.08−1.012)=1.01904 gives the asserted full large-date sector. At D≥2.5 with x≤.59 the lower endpoint saving ≥.8118, the larger endpoint mark ≥.223 so total ≥1.0348. At D≥3 with x≤.72 the early saving ≥.5544 and mark ≥.47, total ≥1.0244. These examples reflect genuinely asymmetric physical dates. At x=y=1 and D=2, both exponent bounds are zero, so this method provably makes no saving even after optimizing the finite powers. Extending the same Taylor truncation to x<1 by assuming v small would be false: v grows as a positive power, and a fixed polynomial degree would not approximate the real oscillatory aperture. The remaining gap is a true finite-frequency signed trace problem, not an incomplete choice of Fourier cutoff in the late-time chambers.
