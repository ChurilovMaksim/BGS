# Sparse-arrow fermionic exclusion: local nonrelative errors cost at most one noncommon duration pole per prescribed image

**Exact finite result; actual physical interface.** In the variable-label complete W6 determinant pairing of `general_variable_label_complete_paired_hook_kernel_and_fermionic_exclusion.md` (raw turn1400, exact conventional determinant signs), set τ=σπ. Fix an arbitrary relative permutation π, and prescribe e distinct images of σ, possibly by a mixture of upper and lower pins (a lower pin τ(i)=j is equivalently σ(π(i))=j). Let I be the pinned source set and J its e distinct pinned target labels; incompatible prescriptions yield an empty sum. The paired polynomial over this partial permutation coset is

     F_{π,I→J}(x,y)=Σ_{σ satisfying pins} det(I−D_x P_σ) det(I−D_y P_(σπ)).

No sum over π and no centrality assumption. For any selected coordinate subsets A,B⊂[k], the coefficient of `x_A y_B` vanishes unless

         |(A\B)\J|≤1 and |(B\A)\J|≤1.                                (1)

In particular |A△B|≤e+2, and the total of the two OFF-diagonal duration pole orders remaining AFTER exact matched factor R is at most e (instead of k−1 in a generic nonrelative counterexample). The same support persists if the summand weight depends arbitrarily on π, the prescribed images, and the marked duration or coordinate data unchanged by a simultaneous unpinned target swap. This is not a bound for unrestricted nonrelative W(σ,τ) or a globally adaptive choice of mark changed by the sign involution. It complements `sparse_local_defect_signed_cycle_network_bound.md` (separate conditional operator/local physical interface): genuine bounded support defects can cost finitely many arrow pins, preserving near-common fermionic occupation. No quantitative full signed pressure under arbitrary marks, or actual shorter-flight complement cancellation, is inferred here.

## 1. Exact sign-reversing involution with partial upper/lower arrow pins

For D_x=diag(x_i), each product expansion is

 det(I−D_x P_σ)=Σ_{A:σ(A)=A} (−1)^|A| sgn(σ|_A) ∏_{i∈A} x_i,

because the permutation submatrix on A has nonzero determinant exactly for invariant subsets, and then its sign equals that of the restricted permutation (transpose convention has same determinant sign). Similarly the second shore selected B requires τ(B)=B. Fix A,B,π and all pins. If two distinct labels a,b lie in (A\B)\J, let ω=(a b). Postcompose both target permutations, σ' = ω σ, τ' = ω τ: τ'=σ'π exact. Every pinned image lies in J and hence is pointwise fixed by ω, so all prescribed upper and lower arrows still hold; all pinned data, π and old independent duration/endpoint labels are unchanged. Because ω preserves A and fixes B pointwise, both invariance conditions persist. Its restriction to A is a transposition, so sgn(σ'|A)=−sgn(σ|A), while τ'|B=τ|B. Factors (−1)^|A|+|B| and x_A y_B unchanged. This is a fixed-point-free involution of complete remaining permutation terms: the two contributions cancel exactly. The same proof with labels in (B\A)\J flips only the lower sign. Thus (1). In particular if a=|A\B| and b=|B\A| then

 a≤1+|J∩(A\B)|,   b≤1+|J∩(B\A)|,   a+b≤e+2.                      (2)

If e=0 this is the prior strongest common-label exclusion. If a=0, b can exceed one by at most e; this endpoint case matters for the pole bound. Neither conjugation-invariance of an arbitrary W nor common relative no-fixed-point condition suffices without the sparse-image dependence (the prior nonrelative obstruction example applies with e=k). This explicit marking structure is additional to the geometric local-width support of a physical defect: it must also depend on at most e specified σ/τ arrow images, not arbitrary full permutations.

## 2. Free-duration rational consequences; precise boundary of duration dependence

Let each label have free integer duration d_i≥d. Use common formal x and independent T,T', putting x_i=T^{d_i}, y_i=(T')^{d_i}. For clarity use symbols A0,B0,C0,D0 for geometric free-duration sums (not selected subsets):

 A0=x^d/(1−x),  B0=(xTT')^d/(1−xTT'),
 C0=(xT)^d/(1−xT),  D0=(xT')^d/(1−xT').

Assume the fixed pinned permutation weight (or finite linear combination of such) is independent of the free duration variables. Then after summing all d_i independently, each surviving subset pair contributes its signed coefficient times

      A0^{k−a−b−c} B0^c C0^a D0^b,      c=|A∩B|.

In particular denominators off the common diagonal have orders a,b, satisfying (2). The exact universal matched factor of the known free-duration rectangle formula is

      R=A0 B0/(C0 D0)=(1−xT)(1−xT')/[(1−x)(1−xTT')].

Multiplication cancels exactly one pole in EACH mismatch direction if present, or adds a numerator zero if absent. For each surviving term, total off-diagonal possible pole order becomes

      max(a−1,0)+max(b−1,0) ≤ e,                             (3)

because when both positive sum=a+b−2≤e, when only one positive (2) bounds it by 1+the corresponding pinned-target count≤e+1; if neither present it's zero. This also handles relative arbitrary f by summing π and masks; no cancellation or pressure estimate of coefficients between the surviving terms claimed. A common total clock truncation at finite p can be implemented by taking initial coefficients of the complete formal series after the appropriate actual matching convention; one must not interpret a post-truncation polynomial as having or proving analytic poles. Finite shifts in a bounded number of free-duration labels can be incorporated by the corresponding extra rational factors if checked separately. For general duration-dependent physical defect weights the exact subset exclusion (1) still holds unchanged at every fixed duration list, but the geometric factorization and rational-pole inference (3) require independent free-duration law or an explicitly controlled separable decoration. This distinction prevents a false statement that arbitrary chronological error weights are handled by a formal rational denominator alone.

## 3. Exact restricted-hook selection rule for the same partial permutation sum

There is a complementary representation statement before any free-duration averaging. Assume k−e≥2 (else no useful sparse conclusion). Choose σ0 satisfying the pins. Every completion is σ=σ0 h with h∈S_{k−e} acting freely on the unpinned source complement. Using the established variable-label exterior-hook expansion, with V=R^k, H_k=1-perp, ρ_t=Λ^t H_k and the signed trace matrices M_t(x),

 D(x,σ)=Σ_t (−1)^t Tr(M_t(x) ρ_t(σ0)ρ_t(h)),
 D(y,σπ)=Σ_s (−1)^s Tr(M_s(y) ρ_s(σ0)ρ_s(h)ρ_s(π)).

Restrict H_k to the subgroup fixing e labels pointwise. It is the standard representation H_{k−e} plus an e-dimensional TRIVIAL space: on coordinates of unpinned labels decompose constant vector plus their sum-zero subspace; along pinned coordinates all vectors fixed, and the global sum-zero relation leaves e-dimensional invariant complement. Thus

 (Λ^t H_k)|_{S_{k−e}} = ⊕_{r:0≤r≤k−e−1, 0≤t−r≤e} Λ^r H_{k−e} ⊗ R^{binom(e,t−r)}.

All Λ^r H_{k−e} are mutually inequivalent real irreducible hooks. In the subgroup trace functions only block-diagonal summands in this decomposition contribute, with partial trace over each multiplicity space (any fixed normalizer/permutation factors adjacent to ρ(h) simply modify its coefficient matrices). Finite group matrix coefficient orthogonality for this exact uniform remaining subgroup pairs only equal r. Consequently the paired sum of each pair of original hook terms vanishes unless there is r in the intersection of `[t−e,t]` and `[s−e,s]`, in particular unless |t−s|≤e. This is an exact wider-band hook selection rule for sparse pinned arrows, independent of weights x,y and old π. For e=0 it recovers paired identical hooks. One may rewrite surviving blocks with explicit partial traces and irreducible dimension h_r=binom(k−e−1,r); however general π dependence remains in the coefficient matrices, so Frobenius scalar factorization or polynomial marked pressure does NOT follow from this restriction alone. It is a useful exact precursor to that stronger bound, not an all-error resummation theorem.

**Scientific frontier.** The new source-local physical diameter polymer candidate `native_smoothed_diameter_local_defects_polylog_fixed_radius.md` uses signed per-fixed-schedule envelopes strong enough to bypass the general marked hook pressure problem at small fixed η, conditional on its raw local transfer prerequisites. This sparse-arrow theorem is a complementary exact structural tool if one seeks wider η, preserves more exact free-duration compensation, or controls defects that break relative centrality by a bounded number of actual arrows. It does not identify generic nonshared physical excess trajectories, prove all defects sparse in that sense, evaluate the actual zero-pin form factor, or justify density/Sine for the literal U_N.
