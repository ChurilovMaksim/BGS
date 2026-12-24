# Signed cross-tower mixed primitive amplitude and covariance

**Stable claim:** BGS-TRACE-1229

Use the exact action-charge identity in native_cross_tower_action_charge_resonance_power_coupling.md, retaining physical monodromies and charge normalization.

## 6.  Actual signed same-primitive mixed amplitude at distinct tower dimensions

The phase law has a direct signed (unnormalized) counterpart. Take nonnegative integer multiplicities r_j,s_j, total M=sum(r_j+s_j)>=2, charge K=sum_j(r_j−s_j)41^j, and the actual root amplitude product
     B_mix(x)=prod_j b_(N_j,d)(x)^(r_j) conjugate(b_(N_j,d)(x))^(s_j).
(Common plane-to-actual/root scalar phases unit and can be restored; they do not affect the bound.) Put c0=(log lambda)/2−.001>0. For any bare Wiener mark J and K!=0, exact (1) gives
   B_mix=c lambda^(−Md/2)e(K N S_d) exp(sum_j[r_j B_(N_j,d)+ s_j conjugate(B_(N_j,d))]).
Compare to b_(|K|N,d) or its conjugate as appropriate, leaving lambda^(−(M−1)d/2). The zero-h reference in the remaining logarithm is exactly (M−1) S_d^sum a_0, norm <=.001(M−1)d (real). All other parts bounded by (2). Thus, with
   E_mult=C (d/N)[sum_j (r_j+s_j)41^(−j)+|K|^−1] + C(M+1).22^d,
we have actual signed cap
   |sum_(x in G_d) J(x) B_mix(x)|
       <= |K|N exp[−(M−1)c0 d+E_mult] ||J||_A.             (11)
Negative K is conjugate auxiliary sector cap, exactly as §2. This is a signed amplitude product estimate, not a weighted phase law converted by an uncontrolled mass factor.

Primitive restriction also satisfies (11) up to a common constant, uniformly with the same exponent: pointwise |B_mix|<=r_d(x)^M exp(E_mult) where r_d=lambda^(-d/2)exp(S_d^sum a_0). On roots of proper period e|d, e<=d/2, r_d=r_e^(d/e); full inverse-stability root sum Σ_(G_e) r_e²<=C and max r_e<=exp(−c0 e). Therefore the absolute subtotal of all imprimitive roots is bounded by
    C ||J||_infty exp(E_mult) Σ_(e<=d/2) exp[−c0(Md−2e)]
        <= C ||J||_A exp[−(M−1)c0 d+E_mult],
using geometric summation. This is absorbed in (11) since |K|N>=1. No root-count approximation with a weakened extra exponential loss.

When K=0, principal action cancels but absolute amplitude pressure suffices. Without |K|^−1 in E_mult, use E_0=C(d/N)sum(r_j+s_j)41^-j+C M .22^d. Since Σ_(G_d) r_d²<=C and max r_d<=exp(−c0 d), for any subset including all primitive roots,
    |sum J B_mix| <= C ||J||_infty exp[−(M−2)c0 d+E_0].      (12)
If each level individually balanced r_j=s_j and M=2, this is exactly the usual same-dimension diagonal pair order; if at least two levels individually balanced M>=4. For nontrivial interlevel carry (K=0 but some k_j=r_j−s_j nonzero), let j0 lowest nonzero charge. Dividing the integer relation by 41^j0 shows k_j0 is a nonzero multiple of 41, and at least one further charge is nonzero; hence M>=sum|k_j|>=42. Thus all such exact carry resonances have exponentially small same-primitive amplitude sum at macroscopic d for fixed multiplicity, despite the nontrivial SAME-ROOT phase coupling of §§2–4. No cross-level linear pair can be charge zero unless levels coincide.

In particular for any distinct fixed levels i≠j, the actual same-geometric-primitive signed covariance (including cyclic root multiplicities d²) of the two trace expansions over primitive period d is
    sum_(gamma:d) d² Tr T_(gamma,N_i) conjugate(Tr T_(gamma,N_j)).
Each orbit has exactly d rooted copies with the same scalar trace, so this equals d times the primitive-root sum in (11) with M=2, K=41^i−41^j, J=1 (up to the common actual-vs-plane scalar). Hence modulus <=C d |41^i−41^j| N exp(−c0 d+O(d/N)) and exponentially small uniformly d~N for fixed levels; even growing levels with log|41^i−41^j|< (c0−epsilon)d preserve exponential decay. More generally multiply a fixed M-copy same-primitive combinatorial root factor by at most d^(M−1), polynomial, preserving these conclusions at fixed M. This is a genuine native **signed cross-dimension same-primitive amplitude** estimate; distinct primitive terms in the product of the two full traces are not bounded here, so do NOT conclude full covariance, tower spectral independence or product BGS limits. This section exploits exact shared action phases, unlike merely knowing the matched amplitude weights.
