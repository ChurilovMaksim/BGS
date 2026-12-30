# Any non-Gaussian physical Heisenberg pulse forces an explicit super-ramp band away from the zero clock

Companion to the punctured-ramp theorem (source ccb985e94f2fa19ffd49359421c81d12cbe946587a8915a1b18ba87e12b0dae7). This is an **unconditional finite deterministic inequality for the original traces**, and a consequence about the same single short balanced pulse on the tower. It neither assumes nor proves that the pulse is non-Gaussian on the original map.

Use g_j=N^{-1}Tr U^j, b=N^{-1}#{(a,b'): ||θ_a−θ_b'||≤1/N}, M the maximum population of an arc of length 1/N, u=M/√(Nb)≤1. For all integers 1≤J<K≤N, N≥3,
$$
 \boxed{\ 
 \frac1b\sum_{J\le |j|<K}|g_j|^2
 \;\ge\;\frac{N}{2K}\left[\frac4{\pi^2}\frac KN u
                    -\frac1{\sqrt{Nb}}-\sqrt{20J/N}\right]_+^2 .
 \ }                                                            \tag{1}
$$
There is no unknown diagonal subtraction: the origin contribution is explicitly isolated. This formula applies to every actual odd N, every spectrum and every such annulus, including the native pin. The right side in (1) can be numerically vacuous at very small N or on low-occupancy configurations.

To check constants let F_K(s)=K^{-1}|Σ_{h=0}^{K−1}exp(2πihs)|². On ±1/(2N) it is at least 4K/π² by sin(πt)≥2t on [0,1/2], since K≤N. At the center y of a densest arc,
$$
 \tfrac4{\pi^2}(K/N)M\le N^{-1}\sum_a F_K(\theta_a-y)
     =\sum_{|j|<K}(1-|j|/K)g_j e^{-2\pi i j y}.
$$
The zero frequency is one. On |j|≤N, the total energy satisfies Σ|g_j|²≤10b: it is bounded by twice the 2N-Fejér average, equal to (2/N²)Σ_{a,b'}F_{2N}(θ_a−θ_{b'}). On the central distance ≤1/N this is ≤4b. Each signed unit shell k≤N||θ_a−θ_b'||<k+1, k≥1, contains at most 3N b ordered pairs: split into unit unfolded bins and use shift Cauchy, with at most three shifts for each sign. On that shell F_{2N}≤N/(8k²) by sin(πs)≥2s on [0,1/2]. The total off-center contribution is at most (3b/2)Σ k^{-2}≤3b. Using 10b allows endpoint slack. Taking absolute values in the polynomial, and applying Cauchy to respectively 0<|j|<J and J≤|j|<K, gives an upper bound 1+√(20Jb)+√(2KΣ_{J≤|j|<K}|g_j|²). Division and positive part yield (1).

In particular, on any subsequence with u≥ρ>0, fix
$$
 \epsilon=\rho^2/128,\qquad \eta=10^{-4}\epsilon^2\rho^2.
$$
Use K=⌊εN⌋, J=⌈ηN⌉, for all sufficiently large N. Equation (1) gives
$$
 \liminf\frac1b\sum_{\lceil\eta N\rceil\le |j|<\lfloor\epsilon N\rfloor}
               |g_j|^2\ \ge\ \epsilon\rho^2/32=4\epsilon^2.            \tag{2}
$$
Indeed 4/π²>1/3 and √(20⋅10^{-4})<1/20, leaving at least ερ/4 in the limiting bracket. By b≥1 the same lower bound holds for the unnormalized sum. The two-sided resolved CUE reference is ε²−η², strictly below ε²; the band is *bounded away from zero*, not a vanishing-frequency family whose energy could all hide at the origin. No weak spectral convergence is needed.

At any fixed t>0 the fourth cumulant of the actual normalized pulse Z_N(t)/√b has absolute value ≤C_t u²+O_t(N^{-1/4}). The Gaussian comparator has fourth cumulant 6Tr(A⁴)≤6||A||op²||A||_F²≤C_t u² for the normalized calendar matrix, and TRACE-2241's whole-diagonal comparison transfers all its fixed moments. For an arbitrary real combination of finitely many fixed times the same estimate, with constants depending on that combination, follows by the triangle inequality for the two norms. More generally u→0 makes every subsequential limit of the full normalized pulse path Gaussian by the joint cumulant and tightness argument of TRACE-2241. Consequently a **non-Gaussian** path limit on the literal tower implies an infinite subsequence and a *single explicit resolved deterministic super-ramp band* as in (2). This necessary violation is insensitive to an arbitrarily large escaping sub-Heisenberg mass, unlike a lower bound that includes j=0. It is not a converse: excess pair energy may belong entirely to a Gaussian pulse.
