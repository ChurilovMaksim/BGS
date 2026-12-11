# The full fixed-map charge sector with no unit component cancels coherently

**BGS-TRACE-460 (scoped).**

Use the genuine odd-dimensional fixed-τ U=exp(iNτA_N)M_N, τ=10⁻⁸⁰, and [the even-charge and radial Hessian estimates](physical_native_radial_parity_hessian.md). For a rooted m-cycle x let A(x)=∏_j U_(x_(j+1),x_j) and n_z(x)=#{j:x_j=z}. Set T_n=Σ_(x:n(x)=n)A(x), F_m(e)=Σ_(n−n'=e)T_n conjugate(T_n'). Thus |Tr U^m|²=Σ_e F_m(e), without factorial representation weights.

Write q(e)=#{z:|e_z|=1}. For some fixed C, for m≥14 and sufficiently large odd N with (Cm)^15/N≤1/2,
~~~
 sup_(j mod N) |Σ_(e≠0,q(e)=0) exp(2πij Σ_z ze_z/N) F_m(e)|
      ≤ C (Cm)^16/N .                                                     (1)
~~~
In particular this entire unequal sector is o(1) **in unnormalized absolute units** when m=o(N^(1/16)), and o(m) when m=o(N^(1/15)). There is no bound on its transfer order ||e||₁/2 or on the number of differing sites. Unlike the even-charge theorem, this includes odd discrepancies of magnitudes 3, 5, etc. The sum in (1) is signed, not the sum of absolute coefficients. The complementary charges with unit components still include the maximally supported signed interference, and the full form factor is not determined.

## Exact signed selector

On circle phases ξ=e^(iθ) put μ=δ₀−2 cos θ dθ/(2π). This signed measure has total mass 1 and both first moments zero. Its k-th Fourier moment equals 1 for every integer k other than ±1. Consequently integrating |Tr[(D_ξ U)^m]|² against the finite product μ^⊗N selects exactly Σ_(q(e)=0)F_m(e). This is only an algebraic selector of an original physical subtotal. We never bound the integral through the variation of the whole N-fold product.

A specified block with p positive and q negative time slots has joint cumulant κ_(p,q): coefficient times p!q! in log∫exp(vξ+w conjugate(ξ))dμ. The logarithm is analytic with uniform bound in a fixed bidisk about zero (the integral is 1 there at the origin and μ has finite variation). Thus |κ_(p,q)|≤C^(p+q)(p+q)!. Both singleton cumulants vanish, and the mixed pair cumulant is 1. Expanding the product of the one-site moment generating functions gives the usual exact sum over time-slot partitions weighted by their cumulants, with indicators of equality within each block, and no restriction between different blocks. Odd blocks of size ≥3 have not been omitted.

## Paired refinements and the extra position in each odd block

For a block of 2v slots, refine into v pairs in all (2v−1)!! ways; for a block of 2v+1≥3, choose a distinguished singleton and pair the rest in all (2v+1)!! ways. In each case divide the block's cumulant by the indicated number of refinements. Such a singleton is *attached*, not free: its site is that of its own block. The number of odd blocks in 2m slots is even; call it 2s. Let h₊,h₋ be the numbers of same-sign pairs of each sign and let a=h₊+h₋. There are M mixed pairs. If s₊,s₋ are the numbers of attached singleton slots of each sign, then
~~~
 s₊+s₋=2s,    m=M+2h₊+s₊=M+2h₋+s₋,     m−M=a+s.                        (2)
~~~
First coarsen the m−s base-pair variables by a partition of rank t, then attach the 2s distinct marked singleton positions to different groups. This reconstructs the original cumulant partition together with its chosen refinement. For a merged group of v≥2 pairs the absolute distributed weight is ≤C^v(v−1)!, whether or not an odd singleton is attached: (2v)!/(2v−1)!!=(2v+1)!/(2v+1)!!=2^v v!. The v=1 group with an attachment costs just a fixed constant. An isolated mixed pair costs exactly 1 and an isolated same-sign pair costs at most C. Since at most 2t ordinary-pair variables belong to nontrivial coarsening groups, summing the weights at rank t costs
~~~
 C^(1+a+s) (Cm²)^t/t!.
~~~
Indeed the sum of ∏(v−1)! over pair partitions of rank t is the coefficient of x^t in ∏_(j=0)^(m−s−1)(1+jx), by counting permutations by cycles. That coefficient is ≤(m²/2)^t/t!. Choosing the 2s attached singleton time slots and the internal-pair time slots/pairings costs at most m^(2s+2a) (fix the sign split); subsequently attaching the 2s singletons to the paired groups costs ≤m^(2s). The number of possible sign splits is absorbed in C^(1+a+s).

Let W count the base-pair variables in nontrivial coarsenings or groups bearing attached singleton positions, including a one-pair group carrying one. Of them w_p are pure (same sign), w_m mixed. Then W=w_p+w_m≤2t+2s and w_p≤min(a,2t+2s). Fix all these W values, in ≤N^(W−t) ways: the attached original singleton positions require no additional choice. Each fixed mixed position will still yield a full inverse power from its common path or cycle.

## The physical oscillatory estimate

Delete the a+s slots of each original time cycle not belonging to mixed pairs. Compare the resulting two circular orders on M labels, calling d the number of positive undirected edges absent in the negative order. For fixed deleted positions the number of rooted mixed bijections of given d is ≤Cm(Cm)^d, by the cut/arrange fragments argument in [the joint moment theorem](physical_native_balanced_trace_moments.md). Of the positive compressed edges at most a+s are virtual (they span a deleted slot). Discard these and the at most 2w_m≤4t+4s candidates touching a fixed mixed label. The 12-color conflict bound gives an induced matching of ordinary positive exclusive edges of size
~~~
        ν≥ceil((d−a−5s−4t)_+/12),                                       (3)
~~~
when M≥14. For M<14 use ≤13! bijections, ν=0, without (3).

Jointly integrate its 2ν mixed endpoints and the a−w_p free pure-pair variables. All attached singleton coordinates were already fixed. Every free pure variable has four same-sign incidences. Every selected mixed variable has two incidences of each sign, and one positive ordinary edge is already the selected edge. Hence the [coupled radial estimate](physical_native_radial_parity_hessian.md) applies to these n=a−w_p+2ν variables, with no smoothness hypothesis on a new weight: the input is a product of the genuine one-step image-summed kernels with some arguments fixed. In more detail the bare pure Dirichlet blocks have absolute matrices P=3I−A_pp/4, P⁻¹≥0 entrywise; the mixed-to-pure B=A_ps/4 satisfies P⁻¹ B1≤1/3 since each pure degree is four. The positive-semidefinite Schur corrections from the two signs consequently have bounds 1/12 and 1/6 and enter with opposite signs, while the selected swap blocks have singular values 1/4. The full Hessian and inverse thus have uniform Euclidean norm bounds; the genuine τ perturbation satisfies the same small strip-norm hypothesis by bounded incidence. The radial contour after Poisson summation gains N^(n/2) for the free grid variables, including the Poisson prefactors, not N^n. This holds when n≤N, automatic in the stated window. The affected original one-step factors are counted in their union, O(a+s+ν), including steps incident to fixed singleton arguments. Prefactors N^(-1/2) apply to all 2m steps.

The unaffected mixed graph consists of common ordinary corridors and O(d+a+s) single factors. The common absolute edge kernels |U_xy|² or |U_xy U_yx| (with either orientation) are doubly substochastic and have entries ≤C/N. A path component costs N; each fixed mixed position saves N⁻¹ via the positive-length bridge entry bound, even with repeated numerical values. A closed intact common cycle costs O(1), with the same per-pin saving. For the tiny M cases all extra single factors are bounded in number, and two mixed slots can have at most one ordinary edge in each cycle as soon as any slot was deleted. These are precisely the corridor bounds used in the radial theorem. Including the N^(W−t) choices and restoring the common-edge contractions, the net exponent is
~~~
 n/2−m + (M−2ν)−w_m+W−t
   =−a/2−s−t+w_p/2−ν ≤ −Q−ν,        Q=max(a/2,s+t).                    (4)
~~~
If the diagram is not the base a=s=t=0 then Q≥1: when s=t=0, (2) forces h₊=h₋ and a is even. Constants cost C^(1+a+s+t+d), not C^m, because unconstrained mixed pairs have unit cumulant and long common chains have uniform substochastic bounds.

Sum d using (3). The first group through a+5s+4t costs C(Cm)^(a+5s+4t); each further group of twelve costs a factor (Cm)^12/N. Without the single root factor m, all remaining clock powers are
~~~
 m^(2a+2s) m^(2s) m^(2t) m^(a+5s+4t) = m^(3a+9s+6t) ≤ m^(15Q).
~~~
At each integer or half-integer Q the number of triples and the exponential constants are at most C^(Q+1). Summing Q≥1 in half-integer steps bounds all nonbase diagrams absolutely by C m(Cm)^15/N when the constant in the stated smallness condition is enlarged. This triangle inequality concerns whole signed diagrams, never individual physical paths.

The base is *exactly* the oriented Wick sum G=Σ_n(∏n_z!)|T_n|², not the once-counted F_m(0). Their difference is ≤C(Cm)^7/N by [the pinned positive-repeat bound](physical_native_first_unequal_shell.md). This proves (1). Under a modular linear twist the phases cancel on every mixed pair, add only a linear modulation on the pure free coordinates, and have modulus one on fixed labels. The radial estimate permits arbitrary linear modulation. Thus (1) is uniform and also bounds in ℓ² all dipole-resolved coherent sums (by finite Fourier Parseval).

## Further scope

Any fixed finite symmetric forbidden set J of nonzero harmonics containing ±1 is equally possible: subtract from δ₀ the corresponding finite circle characters so that moments vanish on J and equal one otherwise. Constants may depend on J. This proves cancellation of the full selected *signed* sector, not of every subset of its elements. For a fixed centered probability law on unit-circle phases the same second-moment proof gives the unitary ramp for a static iid diagonal followed by U in the window m→∞, m=o(N^(1/15)), even if Eξ²≠0. Independent nonidentical laws are also allowed if their second moments are common across sites: every free pure-pair scalar is then constant, while higher cumulants occur only on fixed sites and are uniformly bounded. This last assertion is about the second moment, not a higher-order universality claim. It does not evaluate Tr U^m at the deterministic original phases.
