# A deterministic inverse-cost bound controls all microscopic occupancy moments; near-optimal cost forces the clock form factor

Companion to critical_clock_nonisolation_and_secular_energy.md. The statements here do **not** assume Sine₂ and do not import a Paley–Wiener theorem. They hold for each simple circular spectrum and every set of positive weights; use H=tr(T_p⁻¹)/N, normalized distances d_j and notation from its §2. Equally, take the best cost H_opt=(N⁻¹Σ_j d_j⁻¹)². Write E=√H−1≥0. Since average d_j⁻¹≤√H, every estimate below also holds with the generally smaller optimal cost. At zero excess E the square Fourier array is exactly tight only for a regular clock and uniform weights, by the diagonal and off-diagonal entries of its Gram matrix; for optimal cost this means the roots themselves are a regular clock.

**Factorial occupation budget.** Partition the unfolded circle of circumference N into N half-open unit intervals with any common origin; let n_b be their counts. Then at each dimension,

    (1/N) Σ_b n_b max{1, (n_b−1)! / π^(n_b−1)} ≤ √H,                     (1)

with empty-bin term zero. For any fixed bounded H this uniformly integrates every fixed power of the unit-bin count, independently of bin origin. It also integrates all local counting moments on bounded arcs by a finite covering and convexity. Consequently if a sequence with bounded H has a weak microscopic locally finite limit, all its factorial statistics against fixed continuous compactly supported tests (or bounded compactly supported tests with discontinuity set null for the limiting factorial moment measure) converge to those of that limit; there can be no hidden rare multiple-point defect at any fixed order. The main theorem already excludes weak Sine₂ for bounded H, so this is not a criterion claiming a non-vacuous bounded-H/Sine₂ regime.

Proof. Take one of n roots in an interval of angular length 2π/N. If n=1 use d_j≤1. For n≥2 interpolate at the other n−1 angular parameters the vector function h(t)=N⁻¹ᐟ²(exp(i(k−(N−1)/2)t))_(k=0,…,N−1) by its real-variable Lagrange polynomial of degree ≤n−2. Its value at the selected point is a linear combination of those other vectors. Column phases do not alter d_j. Write the exact interpolation error as the product of the n−1 angular differences times the order-(n−1) divided difference. The integral divided-difference formula on the real simplex (obtained by successive applications of the fundamental theorem of calculus) bounds the latter by sup ||h^(n−1)||₂/(n−1)!; it holds for a complex vector without an invalid real mean-value choice of a common intermediate point. Since each |k−(N−1)/2|≤(N−1)/2, the derivative bound is ((N−1)/2)^(n−1). Thus d_j≤min(1, π^(n−1)/(n−1)!). Apply (A) or Cauchy's inequality to get (1). The ratio of any fixed polynomial to its factorial weight tends to zero as n→∞, giving uniform integrability. This conclusion requires a mean inverse trace, not a worst-direction bound or a minimum gap.

**Near-optimal cost.** Let s_j=x_(j+1)−x_j be the cyclic unfolded gaps. The two-column Gram gives d_j≤(1−|k_N(s_j)|²)^(1/2), k_N(s)=N⁻¹ Σ_(t=0)^(N−1) exp(2πi t s/N). For 0<s≤1 its modulus is at least sin(πs)/(πs)≥2(1−s)/π (use sin(πs)≥2 min(s,1−s)). Hence

    (1/N)Σ(1−s_j)_+² ≤ π² E/2,       (1/N)Σ |s_j−1| ≤ √2 π √E.            (2)

Indeed d_j⁻¹−1≥|k_N|²/2 and Σs_j=N. Moreover 1−|k_N(s)|² = N⁻² Σ_(k,l)(1−cos(2π(k−l)s/N)) ≤ (π²/3)s² by 1−cos t≤t²/2 and summing squared differences. Thus for s≤1/4,

    d_j⁻¹−1 ≥ (√3/π−1/4)/s_j =: α/s_j,           α>0.

A unit bin containing n≥10 points has at least n−5 internal gaps of length ≤1/4, since the total internal length is ≤1. By Cauchy, the sum of their reciprocals is ≥(n−5)²≥n²/4. The internal gaps of different bins are disjoint, giving

    (1/N)Σ_(n_b≥10) n_b² ≤ 4E/α,        M₂ := (1/N)Σ_b n_b² ≤ 9+4E/α.    (3)

In particular E→0 forces the local clock process at a uniform root: for each fixed label distance the cumulative gap displacement tends to zero in mean by (2). For the uniform *spatial* origin this remains true: the root immediately preceding that origin is drawn with length-biased probabilities s_j/N, whose total variation distance from uniform labels tends to zero by (2); the relative position within the gap is uniform. Typical finite label windows exhaust any fixed physical viewing window with error tending to zero by (2).

**Quantitative canonical energy bound.** For the project's one-sided squared tent w(t)=16(1−4|t−3/2|)_+² supported away from all integers, denote

    V_N = N⁻² Σ_m w(m/N) |Σ_j exp(2πi m x_j/N)|².

For 0<E≤1 there exists an absolute constant C_w depending only on the fixed weight such that V_N≤C_w E^(1/6), uniformly in N. More generally the same estimate, as an absolute difference from the exact clock value Σ_(k∈Z)w(k), holds for a fixed compact continuous piecewise-smooth w with Fourier transform g satisfying |g(x)|≤C/(1+x²) and bounded first derivative, with the usual Poisson periodization valid. These are satisfied by the tent: its distributional second derivative is a finite measure. This quantitative clock alternative is distinct from a full upper bound on the actual native H and does not imply that actual V_N vanishes.

For details take g(x)=∫w(t)exp(2πitx)dt, an absolutely summable periodization with bounded derivative; its circular N-periodization has Fourier coefficients N⁻¹w(m/N), with a harmless sign convention in the symmetric pair sum. Extend positions periodically x_(j+N)=x_j+N. Then V_N=N⁻¹Σ_j Σ_(q∈Z) g(x_(j+q)−x_j); the clock expression is Σ_q g(q)=Σ_k w(k). Fix integer R≥2 and L=20(R+1). For |q|≤L, averaged gap displacement is ≤|q| N⁻¹ Σ |s_j−1|, even for q>N by periodicity. The absolute total error of these terms is O_w(L² √E). The clock tail |q|>L is O_w(1/L). For the arbitrary array, the contribution of term pairs of spatial distance >R is O_w(M₂/R): for two unwrapped unit bins separated by h, |g|≤C/(1+h²) after enlarging C; pairs at distance >R have |h|≥R−1. For each h the normalized count of all such bin pairs is ≤M₂ by Cauchy on the periodic bins, and the sum of h tails is O(1/R).

For q>L of spatial distance ≤R, let x_j be in bin a. The bins a through a+R (inclusive) contain S_a=Σ_(h=0)^R n_(a+h) ≥q+1>L. Since the contribution from low bins is ≤9(R+1), one has S_a≤2Σ_(h=0)^R n_high,(a+h), where n_high,b=n_b 1_(n_b≥10). Sum all such pairs instead with bound n_a S_a. Cauchy over a and each h shows their normalized number is O((R+1)√(M₂ E)), by (3). Negative q are symmetric. This argument also applies if the unwrapped interval crosses the seam or R>N, since counts and their sums are periodic with repetitions. Combining, |V_N−Σ_k w(k)|≤C_w(R²√E+1/R) for 0<E≤1. Choose R=max(2,ceil(E^(−1/6))) to conclude. This exponent is not claimed sharp. If E=0, use the exact clock identity directly.

No finite numerical check of (1)–(3) establishes a native H bound. Rare colliding pairs in otherwise clock arrays can make H arbitrarily large, so neither the all-order count bound nor the energy estimate is an equivalence outside the tight regime.
