# Native triangular ratio: unrestricted triple-or-higher primitive imbalance deletion, with short single/double budget

**Stable claim:** BGS-TRACE-1214

**Independently audited scoped theorem.** Use exact actual W6 primitive Fredholm ratio and triangular source projection, per-clock response (D), and balanced difference decomposition with common heavy factor from independently audited native_triangular_short_total_primitive_imbalance_deletion.md. For each represented balanced difference vector δ=(k_γ−ell_γ), define its low-multiplicity imbalance length
        L_12(δ)=Σ_{γ: |δ_γ|=1 or 2} d_γ |δ_γ|.
Select every nonzero balanced vector with L_12(δ)≤L, allowing **arbitrary total length and count of other nonzero differences |δ_γ|≥3**, and unrestricted matched common multiplicities at all periods. Then the exact selected signed projected clock contribution obeys |K_{N,L}^{imb,12}(m)|≤C_B exp(CL) uniformly 1≤m≤BN. Thus any bounded fixed compact weight, normalized by N^-2, gives magnitude O(exp(CL)/N); at L=c log N with sufficiently small fixed c>0 this is o(1). In particular the entire pure triple-or-higher uneven-multiplicity sector (L_12=0) is deleted with O(1/N) weighted error, regardless of total imbalance length. Larger than prior bound on total imbalance time. No bound on complement with large single/double imbalance length; no full BGS claim. Main gain is extra hyperbolic amplitude summability of changed primitives at multiplicity≥3.

## 1. Revised uniform local marker bound for long primitives

Retain notation of short total imbalance theorem: d=period, positive polynomial coefficient P_{γ,k}(T^d) from exact local Fredholm ratio; J_{γ,δ}=Σ_(b>=0) x^(db)P_{γ,b+δ_+}(T^d) overline(P_{γ,b+δ_-})(T'^d). Exact balanced germ F_δ=x^M Π_{γ∈S} J_{γ,δ} Π_{γ∉S}G_γ, M=|δ|_d/2. Uniform W6 trace norm ||Tγ||_1≤Cρ_γ, ρ_γ=Λγ^-1/2 exp(Cd/N²), Λγ>=5^d. For |T|≤R_* close1, Cauchy radius |ξ|=c_*/(ρ_γ R_*^d) with fixed sufficiently small c_*>0 bounds both Fredholm logs uniformly as prior matched proof (|ξ| max(1,|T|^d)||Tγ||≤1/2 using norm≤trace norm). Hence
     |P_{γ,k}(T^d)|≤C (ρ_γ R_*^d/c_*)^k.
Choose fixed number q strictly between 1/√5 and λ^-1/3; possible since λ=3+√8<5^(3/2). Shrink R_*>1 so λ (q sqrt(R_*))³<1, then shrink further and increase d_0, require N large, to ensure for all d≥d_0
       ρ_γ R_*^d/c_* ≤ q^d.
Indeed exponential decay from Λγ≥5^d beats fixed c_*^-1 and exp(Cd/N²). Also R_* q²<1. Then J series on |x|,|T|,|T'|≤R_* gives
       sup |J_{γ,δ}| ≤ C' q^{d|δ|}
since sum over b costs Σ_b (R_* q²)^(db), uniformly bounded; k=0 factor uniform. Include per-primitive share R_*^(d|δ|/2) of |x^M|, obtaining decay a^{d|δ|}, a=q sqrt(R_*), λ a³<1. For fixed finitely many periods d<d_0, prior marker radius (.7R_*)^-d yields local bound C(.7R_*)^{d|δ|} and same share => a_small=.7 R_*^(3/2)<1. These finite primitives permit arbitrary integer δ with uniform summability over |δ|, no high multiplicity cutoff needed.

## 2. Sum light factors over unrestricted triple imbalances

As prior theorem, Π_{γ∉S}G_γ=R L_N^{(S)} exp E_N^heavy with L_N^{(S)} analytic fixed tridisk uniformly bounded by C exp(C|S|). For large d remove logs by exp(-log Gγ), individual uniform constant; finite small-period removals omit factors, no division. Hence for every finite-support balanced nonzero δ its renormalized light B_δ=x^M L_N^{(S)} Π J has pointwise tridisk bound
     C Π_{γ∈S} C_0 a_γ^(d|δ|),
where a_γ=a for d≥d_0, a_γ=a_small for d<d_0. The exp(C|S|) is absorbed per changed primitive; includes all possible signs and powers. This is stronger than merely exp(C total imbalance length), since high powers retain geometric decay. Support p>=max(r,s) from balance as before; both margins vanish for each nonzero balanced δ.

Unrestricted large-period |δ|≥3 changes have absolutely summable product norm:
  Π_{γ:d>=d_0} (1+2 C_0 Σ_{k>=3} a^(d k)) <∞,
uniform N, since #γ period d=O(λ^d/d) and λ a³<1. Finite small-period factors sum over all |δ|>=1 by a_small<1, uniform constant. For remaining changes |δ|=1,2 on large periods, impose length budget ≤L and bound their weighted product sum by exp(CL) using exactly the prior generating count ∏(1+2Σ h^(d j)) with h<λ^-1 (constants per changed γ absorbed since number≤L; decays ≤1 can be discarded). Combining these independent positive majorants (allowing inconsistent overlaps only increases bound), the sum over all finite support possibilities, ignoring balance, of sup light contributions is ≤C exp(CL). The actual selected balanced nonzero sum B_{L,N} hence converges absolutely and uniformly on fixed tridisk (Weierstrass M-test); holomorphic interior and coefficientwise exact. At each finite x-degree only finitely many δ anyway due p≥M, so no physical-radius interchange assumption. Shrink to smaller fixed radius for Cauchy absolute weighted coefficient norms and obtain exactly (3) of prior theorem with exp(CL). Both margin zero identities and support survive uniform sum (also coefficientwise). No restriction on common repetitions, and no restriction on total length of changed triples.

## 3. Exact clock estimate and scope

Selected unequal ratio germ = R B_{L,N} exp E_N^heavy exactly with same common heavy factor. Prior per-clock triangular shift identity (D) and argument §4 apply verbatim: light coefficients annihilate reference min(m,N) by each shell total sum zero, exponential coefficient moments cost O(exp(CL)); heavy exp−1 total ℓ1 O_B(1/N), positive numerator shell and positive x-degree shell O_B(1/N²) multiply light total exp(CL), exceptional shell N and isolated p=m multipliers O(N²). Hence uniform selected per-clock K=O_B(exp(CL)), and high-band light exponentially small. Summing clocks yields O(exp(CL)/N), choose c<1/C. This is signed complete selection, not a restriction of earlier small imbalance sum. All many-high-power imbalances have been summed from their own absolute local bounds and common factor. The remaining difficult unmatched vectors necessarily carry >c log N total length among |δγ|=1 or2; no assertion on that mass's sign or magnitude. Prior short-total deletion subsumed as special case.
