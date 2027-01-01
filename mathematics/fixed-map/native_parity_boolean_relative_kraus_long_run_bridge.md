# Exact parity Boolean bridge: iid 2 cosh limit, actual long-run sector, and short Kraus obstacle

**Scope.** The iid parity second-moment theorem uses the actual one-kick Weyl coefficient law as a positive independent sampling law; it is NOT the actual coherent center Kraus path distribution. The same leading contribution for all LONG cyclic runs holds for the actual center Kraus weights using an already proved native relative-character quantum gap. Short-run clusters remain unproved; this is not W6 or J₂ closure.

## 1. Center-relative and exact twisted CP block

On odd N=41^n, pass to modular periodic Weyl basis, sign absorbed into literal kick coefficients κ. The exact coordinate permutation (j1,j2)↔((j1+j2)/2,(j1−j2)/2) takes W_v⊗W_w to W_c^(2)⊗W_d^(2), c=(v+w)/2,d=(v−w)/2, where the Weyl cocycle is doubled and W^(2)(u,l)=W(2u,l) up to the consistent coordinate convention. Exact modular metaplectic covariance yields M⊗M=M₂⊗M₂ in these coordinates up to scalar. Therefore

    Ũ=Σ_d R_d ⊗ W_d^(2) M₂,
    R_d=[Σ_c κ_{c+d} κ_{c−d} W_c^(2)] M₂,
    R_d=R_{−d}, ||R_d||²_{2,N}=ν(d),
    Σ_d R_d*R_d=Σ_d R_dR_d*=I.

Here μ(v)=|κ_v|², ν(d)=Σ_c μ(c+d) μ(c−d), a symmetric probability, sup ν≤γ=Σ μ². The prior actual one-kick caustic moment theorem gives γ=Θ_τ(N^-3/2), and the exact fixed-mark/deck envelope TRACE1079 plus non-atomic displacement law gives a uniform nonzero Fourier gap sup_{a≠0}|k_N(a)|≤q_τ<1 for k_N=μhat. Therefore νhat(a)=|k_N(a/2)|²≥0 (fixed symplectic Fourier convention), Σ_a νhat(a)=N²γ.

Define the twisted center CP superoperator (complex weights for a≠0)

    E_a(X)=Σ_d e_N(2σ(d,a)) R_d X R_d*.

This is exactly the relative-character block of Ad(Ũ), from X⊗W_{T^-1 a}^(2) to E_a(X)⊗W_a^(2), by normalized relative trace and Weyl orthogonality d=e. Anti-diagonal original translations give exactly these relative characters. PRIOR TRACE2052 (mixed-tape exact-character uniform quantum gap, independent seal) in the (same-sign) (1,1) case yields a fixed θ<1 with ||E_a||_{HS→HS}≤θ for a≠0, and E_0 is unital trace preserving with ||E_0|_{traceless}||≤θ. The existing theorem's Lie phase-mismatch proof is not re-claimed. This exact twisted center Kraus identification is a useful new interface. It does not imply independence of outcomes.

## 2. Parity trace orientation expansion

Swap is I_center⊗P_rel, P_rel parity j_r→−j_r, commuting M₂. For the relative path with fixed d_t and signs ε_t=±1, Tr(P_rel ∏ W_{ε_t d_t}^(2) M₂) has unit modulus for every sign path: −T^m has no nonzero fixed modular label on the 41 tower since T mod41 has odd order5; exact conjugation of the parity metaplectic trace makes its endpoint phase quadratic. Put S'=-T^m, C=(S'−I)^-1, D=2(I+C). Symplectic adjoint C†=−I−C gives D†=−2C, D+D†=2I, and D,D† invertible. The phase including the ordered Weyl area and endpoint quadratic has cross coefficient σ(D b_i,b_j) for i<j, with b_i=T^i d_i and overall symplectic sign fixed by periodic convention (reverse convention conjugates all phases, harmless in the real second moment). This follows by the exact conjugation formula for shifted parity metaplectic trace and polarizing its C quadratic form.

For d≠0 grouped relative factor C'_d=(W_d+W_-d)M₂/sqrt2; temporarily use the same formula also for d=0 giving sqrt2 M₂. The squared parity trace expands as 2^-m Σ_{ε,η} e_N(Q(εd)−Q(ηd)). For each flip subset I={ε_i≠η_i}, absorb reference ε into d since ν even; actual center path weight also invariant under each sign flip since R_d=R_-d. Thus the squared parity trace expectation is a sum over all binary masks I of the expectation of the bilinear phase between I and complement J.

Ignore all-empty/all-full (each contributes1). With r cyclic runs in I and r alternating in J, reroot to start at an I run: exact trace identity Tr(P A₀…)=Tr(P …(P A₀ P)) flips the moved d sign, preserving the expectation under symmetric laws. Let B_j be routed sum of pulses in J run j. Conditional on the J pulses, I run i has linear coefficient

    A_i=Σ_{j≥i}2D† B_j−Σ_{j<i}2D B_j.

Overall sign may flip with phase convention and has no effect on symmetric Fourier. Consecutive row difference is 4B_i, final pivot 2D† invertible; hence B↦A is a bijection on G^r, including composite 41 powers. This structural invertibility is critical to the run sum.

## 3. IID positive reference law: exact asymptotic 2 cosh t

Assume now d_t independent with law ν (the actual marginal, NOT the actual Kraus word measure). Given J run sums, the expectation over an I run is

    F_i(A)=∏_{h in I_i} νhat(T^{-h} A)

with invertible fixed factors in the Fourier argument harmless. Every factor is nonnegative, equals1 at zero. Choose L=C log N large so N² q_τ^{2L}≤N^-D for fixed large D. A J run with length≥L has law (1+O(N^-D))/N² uniformly by Fourier inversion. A short J run has sup law≤γ by convolution. For a long I run Σ_A F_i(A)=1+O(N^-D); for a short run ≤Σ νhat=N²γ=O(N^1/2), since all factors ≤1. Using invertible row transform, for s short among the 2r runs the nonnegative contribution is bounded by

    C^r N^{-2r+s/2}.

When all runs long, it is (1+o1) N^-2r uniformly.

Count patterns with s<2r by cyclic start m, choose s short positions, at most L^s choices of their lengths, remaining 2r−s positive composition at most m^{2r−s−1}/(2r−s−1)! (floor effects harmless). Thus upper count m binom(2r,s)L^s m^{2r−s−1}/(2r−s−1)!. For m≤C N, combine weights and put k=2r−s−1; binomial bound ≤2^{k+s+1}, summation over k factorial and s≥1 geometric (C L/√N)^s yields o(1). If all runs short, r≥m/(2L), number ≤mL^{2r}, total bounded by sum m (C L²/N)^r, negligible for m∼N, and uniformly O(1) even for smaller m (m≤4L trivial small r estimate, else r≥2). Exact number of masks with r≥1 cyclic runs is 2 binom(m,2r). For m/N→t>0, fixed r short patterns proportion O_r(L/m), all-long terms tend 2 t^{2r}/(2r)!; dominated series via earlier count, empty/all each1. The iid squared parity trace therefore tends

    2 cosh(t).

This beats the raw 2^m orientation count at square-root normalization. Singleton d=0 correction is harmless but must be justified: full C'_0 introduces factor √2, so full squared trace dominates actual normalization and differs only on {at least one zero}. Condition any specified d_t=0, delete that orientation (factor 2) and retain same parity-metaplectic endpoint and remaining invertible T dates. The exact same run argument with skipped dates and uniform O(1) bound holds, so E[full F 1_{any zero}]≤C m γ=o(1). Thus true singleton normalization has the same limit. This entire theorem and counting audited independently, with actual prior γ and Fourier gap inputs but iid sampling.

## 4. Actual coherent center Kraus law: exact all-long sector

For actual ungrouped d, stationary positive center path law from maximally mixed is tr_N(R_path R_path*) (appropriately ordered), not a product. For a run J with routed sum B, define positive instrument

    F_J(B)=Σ_{Σ_{h∈J}T^h d_h=B} Ad_{R_path},

where Ad_R(X)=R X R*. Fourier inversion expresses F_J(B) as the N^-2 average over a of phased products of E_{T^{-h}a/2}, placement signs harmless and invertible. By the actual uniform relative-character gap from §1, if |J|≥L then

    F_J(B)=N^-2 Π+Oop,HS(N^-2 ε),  Π(X)=tr_N(X) I, ε≤N^-D,

uniformly B, choosing L large (nonzero a products cost θ^L and E0^L−Π similarly). Each long I twist run has norm≤1 for A=0 (E0 unital TP) or ≤θ^L for A≠0. The exact mask expansion on actual center law alternates these J instruments and I twist products. For an ALL-LONG mask, use bijection B↦A and product norm bounds:

    Σ_{B≠0} contribution ≤ N^-2r(1+ε)^r [(1+(N²−1)θ^L)^r−1]=o(N^-2r),

uniform even r=O(N/logN), with sufficiently large fixed L constant. B=0 contribution is N^-2r(1+O(rε)) by tracial Π and unital E0, via relative-norm telescoping. Thus actual signed all-long mask expectation positive asymptotic N^-2r. The summed actual ALL-LONG Boolean sector (plus empty/full) tends 2 cosh t, identically the iid leading sector.

This is a genuine native result using actual TRACE2052 and exact Kraus structure. It is not the full actual second moment, because short run masks may contribute nonnegligible, nor the sharp monitored W6 trace. Coupling to the sharp aperture and full signed original endpoint selection remains separate.

## 5. Short-run obstacle and concrete purity target

Uniform CP Fourier gap plus one-date purity do not imply iid short sums. In general unital TP Kraus family, one only gets ||R_d||op²≤N ν(d)≤Nγ. Fix first or last d by the run sum and sum unconstrained other paths using unitality to get F_J(B)(I)≤Nγ I and F_J(B)* (I)≤Nγ I, hence HS op≤Nγ=O(N^-1/2). This loses one factor N compared to iid γ.

Concrete generic CP adverse family (not asserted to satisfy global center-relative unitary or literal BGS): pick 2N disjoint label groups of size 4s, s=floor(sqrt(N)/100), each union of {±x,±T^-1 x}. For nonzero x distinct because T±I invertible; random sequential choices avoiding used/preimages exclude O(N^-1/2) fraction at each draw. Bounded martingale Hoeffding yields a choice with each group's nonzero Fourier mean ≤.2 in modulus, simultaneously 2N·N² characters/groups (exp(−c sqrt N) beats polynomial). Assign N groups each to rank-one basis projections P_i and Q_i in two mutually unbiased bases; R_d=(8s)^-1/2 P_i or Q_i. Exact R_d=R_-d, unital TP, E0=(D_P+D_Q)/2 norm≤1/2 on traceless; all nonzero E_a norm≤.2 by group Fourier caps. ν=1/(8sN)=Θ(N^-3/2) on each group. Yet two successive same-group d0=±T^-1x,d1=∓x give π₂(0)≥1/(16s)=Θ(N^-1/2), by exact rank-one trace products. Therefore even actual-strength twisted gap + Kraus marginal purity and symmetry do not by themselves imply short-run atom γ.

A sufficient sharper actual native target is

    Γ_center=Σ_d tr_N[(R_d*R_d)^2]=Σ_d ||R_dR_d*||²_{2,N}=o(1/N).

Parseval for E_a(I), E_a*(I), and endpoint Cauchy with intermediate gap implies for scalar tracial aggregate run ℓ≥2

    Σ_{a≠0}|tr_N(E_{a_ℓ}⋯ E_{a_1}(I))| ≤N² θ^{ℓ−2} Γ_center,
    sup_B π_ℓ(B)≤N^-2+θ^{ℓ−2} Γ_center.

Here all nonzero a_h are invertible transformations of the same a. This equality controls isolated short-run returns at o(1/N), still not the full short-cluster cancellation. In original Weyl basis E_a(I) has center c coefficient Q^kick_{a+c,a} overline(Q^kick_{a−c,a}), bare relabel harmless, hence

    Γ_center≤N^-2 Σ_{a,v} |Q^kick_{v,a}|⁴.

A genuine GLOBAL adjoint Weyl column IPR sum o(N) would suffice. Exact Weyl echo shear expresses this as finite Fourier fourth moment of f_N(z+c)bar f_N(z), i.e. N² times a U³ functional of actual one-kick symbol. Existing individual kick IPR does not directly bound this. Actual short-action phase/averaged finite-type control is now a precise analytic target. Need also even short-cluster signed averages; no inferred closure.

All §§1–4 and iid singleton correction independently analytically audited. Prior TRACE2052 explicitly proved relative-character gap; no new credit for that theorem. The actual IID vs correlated Kraus distinction is essential and the generic counterexample is not native. Full Half, J₂ and Sine₂ OPEN.

## 6. Full actual cyclic trace-Kraus matched-unoriented parity sector: analytic PASS

Two new actual estimates from the companion averaged-adjoint-IPR and quantitative relative-block proofs supply Γ_center≤C N^{-1−d_*} and ||E_a||≤C(1+|center(2a)|)^−c for a≠0, in addition to prior fixed θ gap. These are native and independently audited. With them the short-run problem can be solved, but for the following precisely selected sector, NOT the full coherent trace.

Use the cyclic positive weight q(d_word)=|Tr R_word|², not the tracial path probability. Its sum is Tr_HS E_0^m=1+O(N² θ^m), cyclic and invariant under individual d→−d. In the exact expansion of Tr(S(U⊗U)^m)=Tr U^{2m}, group ±d on relative factor C'_d, B_d=√n_d R_d with n_d=2 for d≠0,1 for d=0. The positive diagonal of its squared trace over matched unoriented d_word is exactly Σ_oriented q(d_word)|Tr(P_rel ∏ C'_d)|² (orientation multiplicity matches B_d factor). Thus it is a genuine selected literal native sector. Cross-unoriented d≠e and sharp intermediate projectors are not included.

For true singleton attenuation t0=1/2, replace R_0 CP map by t0 times itself in q (full duplicate orientation C'_0=sqrt2 M₂). Let E_{a,t}=E_a−(1−t)Ad R_0 for 1/2≤t≤1. Uniform ||Ad R0||≤Nγ, scalar endpoint HS norms ≤sqrt(N)γ=O(N^-1). Block perturbation of E_0=Π+T, ||T||≤θ, gives λ_t=1−(1−t)γ+O(N^-2), 0<λ_t≤1, projection Π_t=v τ(w*·) with τ=tr_N, v,w=I+O_{2,N}(N^-1), τ(w*v)=1. The complement powers are bounded Cθ'^s by near-identity block similarity; CP subunital/subtrace preserves contraction. λ_t^m→1. For a≠0 fixed θ' and polynomial envelope persist (+O(N^-1/2)); endpoint purity persists by Fourier Parseval and Schatten4 Hölder with ||v||op,||w||op=1+o1. This handles d=0 without assuming rare-event UI.

Fourier invert each J-run sum using A=B linear bijection of §2; B_i=(A_i−A_{i+1})/4, last A_{r+1}=S'A_1. The full cyclic mask expectation is a trace over charge space ℓ²(G) tensor center HS of 2r alternating diagonal run maps H_j(a)=∏_h E_{T^-h a/2,t} and normalized symplectic Fourier matrices, entries modulus 1/N (including invertible last twist); overall normalization N^-2r in the raw sum. Signs can be reversed since E_-a=E_a. Expand long runs ≥L=C log N as δ_{a=0} λ_t^ell Π_t + error; short runs active, long errored runs active with weight w_j=sqrt(Cθ'^ell), normalized error map. Zero-frequency error kills v,w exactly. By min of exponential-in-ell and polynomial-in-character envelope, every normalized active multiplier bounded and outside low frequency set card O(N^{2ε}) has norm O(N^-κ). Two adjacent active multipliers across a normalized Fourier therefore have norm≤C(N^{2ε−1}+N^-κ)≤CN^-κ1, for small fixed ε; low-low uses Hilbert--Schmidt entry count, all others op. Endpoint purity Σ||H_j(a)v||² and left counterpart ≤C N^{1−d_*} (first/last step Cauchy, other steps contractions; normalized long error retains this by spectral decay).

A short singleton cluster scalar sum is N² tτ(w*R0 v R0*)=O(√N) for length1 (subtract scalar reset when applicable), and for length≥2 ≤C N^{1−d_*} by endpoint purity. For s≥2 consecutive active vertices bracketed by resets, open Fourier chain has N^{s−1} unnormalized edge conversion, endpoint ℓ² norm product ≤C N^{1−d_*}, interior disjoint adjacent pairs each N^-κ1. Thus absolute cluster value ≤C^s N^{s−d0−κ1 floor((s−2)/2)}, d0>0 including singleton. Each active run's length summation costs at most C L (short lengths ≤L, error long sums geometrically). Hence b_N=Σ_{s≥1}(CL)^s N^{-d0−κ1 floor((s−2)_+/2)}=o1. For terms with at least one reset, root at a reset and bound compositions of R reset lengths by m^{R−1}/(R−1)!, cyclic choice 2m. Normalization N^{-R} gives total with any active cluster bounded by Σ_R 2(m/N)^R [(1+b_N)^R−1]/(R−1)!=o1. No-reset terms: directly pair all k=2r adjacent active blocks across Fourier in the aux×HS trace; dimension N^4 gives bound N^4 C^k N^-κ1 k/2 times long-error weights. Sum k≥K fixed sufficiently large using 2m(CL)^k geometric; k<K requires one exponentially long error of length≥m/K≫L. Both o1. All-reset term λ_t^m N^-2r for all-long masks. With exact mask count and factorial domination, plus empty/full traces tending1, the selected actual cyclic trace-Kraus parity sector tends 2 cosh(m/N) for m/N→positive finite t_clock. This is the actual correlated (NOT independent) positive matched-unoriented sector.

Independent analytic audit PASS of power purity, polynomial relative-character envelope, cyclic Fourier normalization, singleton attenuation and reset spectral factors, endpoint purity, pair/cluster and no-reset trace estimates, and original selected-sector identification. No remaining analytic gap found at stated selected sector. It is O(1), so normalized canonical N^-2 sum over O(N) clocks contributes o(1). The coherent cross-unoriented d≠e and intermediate sharp P remain open; no inference to J₂=-4/3 or full BGS.
