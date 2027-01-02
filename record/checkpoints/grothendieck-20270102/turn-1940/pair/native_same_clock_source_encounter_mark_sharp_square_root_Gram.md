# Sharp square-root positive Gram for the actual same-clock oscillatory source encounter sum

This strengthens ba3bd71c's Nℓ bound by treating intermediate nearby clock pairs via a genuine stable-leaf contraction estimate. Keep exactly its literal inverse-join marks A_m, positive cyclic measure ν_M, full-history local approximation A(z,w), and all constants. For fixed proportional M and bounded complex clock weights,

    ∫ |Σ_m w_m A_m|² dν_M ≤ C N (G/r²)² = N (logN)^{o(1)}.  (1)

No signed rank-one projection or unmarked pair value follows.

Only the pairs |m−m'|<C_0ℓ need improvement over ba3bd71c. Write m'=m+d with d>0 (the reverse is conjugate). Choose a sufficiently large fixed integer d_0 independent of N, explained below. For d<d_0, retain the simple Cauchy bound O((G/r²)²); there are only O(N) such ordered pairs. For d≥C_0ℓ retain ba3bd71c's far estimate O(N^-1 (G/r²)²). It remains to estimate d_0≤d<C_0ℓ.

By ba3bd71c (3) the positive L² approximation of each literal A_m by its local inverse-bracket mark costs O(N^-1 G/r²), so the cross scalar error is O(N^-1 (G/r²)²). For the two local marks with m'=m+d, put w=F^m Z, w'=F^d w. Their joint mark in the variables (z,w) is A(z,w)overline{A(z,F^d w)}. This has polynomial sup and full Hölder norm exp(O(ℓ+d+logN))=exp(O(ℓ)), because derivatives of F^d grow at most exp(Cd) and all marks including the full history have the bound of ba3bd71c. The actual positive two-date periodic mixing at the proportional gap m,n therefore replaces its ν_M integral by the independent area² integral in (z,w), with arbitrary inverse-power error: in the finite-memory proof choose radius and memory C(ℓ+logN)=o(N) and use the proportional gap, as in ba3bd71c. Literal squared weights differ relatively by O(N^-1), costing O(N^-1 (G/r²)²) by the same Cauchy bound on absolute cross tests.

We now estimate this area² integral uniformly in d_0≤d<C_0ℓ. Both w and w' must lie in the same buffered seam chart patch (else one of the true cutoffs vanishes). Fix w,w' and set s_w,s_{w'} their stable coordinates (u parametrizes an unstable leaf with s fixed). The actual phase difference of the two inverse join marks is, up to global orientation, j(z,w)−j(z,w'). Thus its derivative with respect to the unstable coordinate u_z is

    ±∫_{s_w}^{s_{w'}} ρ(u_z,s)ds,

independent of s_z in the integration limits. Full densities, fixed amplitude ratios and the four truncated-or-full history factors have a directional C^α norm polylogarithmic in N, with α=.99<.995: varying u_z changes only the unstable coordinate of each relevant inverse source bracket and the entire backward history contracts along it as in ba3bd71c §1. We do not differentiate F^d with respect to u_z. If Δ=s_{w'}−s_w≠0, divide the phase by Δ. The derivative of this rescaled phase is the average positive ρ on a stable interval, uniformly C^α and bounded above/below independently of Δ. The identical monotone change and Hölder Fourier translation argument of ba3bd71c (4), now also integrating s_z over a bounded interval, gives

    |∫ A(z,w)overline{A(z,w')}dμ(z)|
       ≤ C (logN)^C min(1,(N|Δ|)^−α).                       (2)

The crucial actual geometric bound is uniform distribution of this stable gap. In the fixed uniformly C^{1,.995} chart of bounded size containing the cutoff patch with a fixed margin, fix u_w and vary s_w on its local stable segment. The map F^d sends this segment to a stable curve of physical arclength ≤C λ_*^-d, by the true uniform stable contraction. If any point of that image lies in the cutoff patch, then for d≥d_0 fixed sufficiently large the whole image lies in a single enlarged chart containing the patch, since its total length is smaller than the fixed chart margin. Otherwise the integrand is zero for this slice. This remains true if the image crosses a fundamental torus boundary: use the one actual local enlarged chart around the patch; short arclength and margin give a single compatible chart lift. In the nonzero case the function s_w↦s(F^d w) is defined throughout the slice and has derivative bounded in modulus by C λ_*^-d≤1/2: compose the stable arclength contraction with the uniformly bounded chart derivative and inverse leaf parametrization. The function Δ(s_w)=s(F^d w)−s_w is therefore strictly decreasing with derivative at most −1/2. For every ε>0 its sublevel |Δ|≤ε occupies a stable-parameter interval of length ≤4ε. Integrating over the bounded u_w interval with the bounded chart density gives

    μ{w in patch, F^d w in patch, |Δ|≤ε} ≤ C ε             (3)

uniformly d≥d_0 and moving center. In fact one may directly change stable coordinate by Δ with bounded inverse derivative on each such slice. No long unstable derivative of F^d is used in this sublevel estimate.

Using (3) in (2) gives an integrated bound C (logN)^C N^-α, as α<1 (split at N^-1 and dyadic gap intervals or the stable-coordinate change). Consequently, for each intermediate pair,

    |⟨A_{m'},A_m⟩_{ν_M}|
       ≤ C N^-1 (G/r²)² + C N^-α (logN)^C.                (4)

There are O(Nℓ) intermediate pairs. Their second-term aggregate is N^{1−α+o(1)}=o(N), and their first-term aggregate is O(ℓ (G/r²)²)=o(N(G/r²)²). The O(N) genuinely close pairs d<d_0 contribute O(N(G/r²)²) by Cauchy; the O(N²) far pairs by (5) of ba3bd71c contribute the same order. Expanding the norm with bounded weights proves (1).

This is a full-history genuine positive phase Gram at the natural square-root source-mode scale, not a short-history model. In particular no positive history tail or exp(oN) derivative loss is charged to the one-leaf oscillatory direction. The remaining ℒ_M signed projection is still against the actual coherent root phase vector with exponentially large positive norm; a two-terminal operator/signed mark theorem controlling that projection is a different step. The native distinct M-orbit pair and J2/Sine₂ remain open.
