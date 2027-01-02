# Exact mesoscopic Palm odd cotangential-force cancellation with only macro discrepancy

General auxiliary identity for the actual cubic history residual in d3c54f33, not a native spectral-statistic evaluation. Let angles θ_1,...,θ_N (multiplicities allowed) be arbitrary and ν_N their empirical probability on the circle. Let Δ_N be the uniform discrepancy of ν_N from normalized Lebesgue measure on circular intervals. For 0≤q<1 write the odd radial cot force
```
 h_q(t)= q sin t/(1−2q cos t+q²),    Y_i=N^-1Σ_l h_q(θ_l−θ_i).
```
For any fixed smooth compactly supported profile g on the real line, use its circular periodization g_{a,Θ}(θ)=Σ_b g((θ−Θ+2πb)/a), 0<a≤1. Then uniformly in Θ, N, arbitrary configurations and q arbitrarily close to one,
```
 |N^-1 Σ_i g_{a,Θ}(θ_i) Y_i| ≤ C_g Δ_N a^-2 .            (1)
```
More generally multiply h_q by any even real bounded-variation periodic gap weight w; the bound is multiplied by C(||w||∞+TV(w)). For the actual macro discrepancy Δ_N=O(1/log N) and inverse-iterated-log a used in the physical aperture, (1) is o(a^K) for every fixed K. Thus the **signed Palm odd field, mesoscopically averaged without an additional irregular eigenvector-dependent weight, vanishes at every required inverse iterlog rate**, even without microscopic count UI. It is not a bound for unweighted absolute Palm fields or a cancellation of the full cubic.

## Proof

Oddness of h_q gives the exact symmetrization
```
 N^-1 Σ_i g_a(θ_i)Y_i
   =(1/2)∫∫(g_a(x)−g_a(y)) h_q(y−x) dν_N(x)dν_N(y).
```
For principal difference t∈[−π,π], set g_a=g_{a,Θ}. The quotient
`(g_a(x)−g_a(x+t))/t=−∫_0^1 g_a'(x+u t)du` extends smoothly at zero, with amplitude O_g(a^-1) and t derivative O_g(a^-2); the periodic profile has these fixed derivative bounds uniformly Θ. Meanwhile
```
 t h_q(t) = [(t/2)cot(t/2)] · [2q(1−cos t)/( (1−q)²+2q(1−cos t) )].
```
The first factor has a smooth even extension at zero on the closed interval, bounded absolute value and total variation. The second lies in [0,1] and is monotone on [0,π], even, so its total variation is uniformly at most 2, including q=0. Thus t h_q(t) is uniformly bounded in BV. Multiplication by the difference quotient makes the symmetrized kernel have total variation O_g(a^-2) in t and amplitude O_g(a^-1). At the ±π seam its values agree (h_q(±π)=0), so this is also a circular BV bound. Symmetry of the full kernel in x,y gives the same variation bound in either angular variable. Multiplication by even w keeps symmetrization and multiplies the bounds by its BV envelope.

For a periodic BV function f, integration by parts against ν_N−uniform gives |∫ f(dν_N−dθ/(2π))|≤Δ_N TV(f): use any fixed origin to take the cumulative distribution difference, whose sup is at most Δ_N and whose net increment is zero. Replace the first and then second probability measure in the double integral using the uniform-in-other-variable BV bound. The error is at most C_g Δ_N a^-2. The double integral when both measures are uniform is exactly zero because h_q (or h_q w) is odd with uniform integral zero; integrate one variable in each of the two terms. This proves (1).

## Scope in the real aligned-entry cubic

For M_i=Σ_{m≥1} q^m p_m e^{-imθ_i}, Im(M_i/N) is exactly Y_i (up to the global cot sign convention). The remaining imaginary aligned cubic in d3c54f33 contains 2 Σ_j R_j Im(M_j/N), where R_j contains the actual squared off-diagonal commutator matrix weights contracted with Re(M_i/N) and normalized coefficients. A stationary smooth gap-weight replacement of these actual weights could use this lemma and the short-boundary identity studied by Wick, but (1) alone says nothing about an arbitrary Θ-dependent irregular R_j correlated with the local eigenphase field. In particular exact conditional flattening of smooth opposite-band compression cannot be silently applied to that irregular second microscopic field. No claim is made for native J₂, Sine₂, or the remaining full signed history defect.
