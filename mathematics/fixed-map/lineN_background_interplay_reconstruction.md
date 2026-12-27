# TRACE340 independent reconstruction of BI.2–3 (conditional; H1 and M remain open)

Original P2 BACKGROUND_INTERPLAY.md still absent. I use the precise registered M and interval-anchor overlap convention described in the independent 4 Nov referee audit, the exact conditional BI.1 identity already independently verified in legacy batch19, and a standard hard-core absolute rooted cluster estimate. The following reconstructs the precise κ and KP constants **and** proves a simpler log bound without the decoration-tree step. No assumption about actual H1-shell or arithmetic carry-gas M is inferred. Do not promote the state from conditional to unconditional.

## 1. Conditional model assumptions and notation

Finite ring of p sites, polymer types with activities w complex, incompatibility by interval exclusion (or contained in that interval overlap), translation/anchor convention: each type has at most one translate at any site, and for intervals of lengths l,L the number of overlapping translates is at most l+L−1 (use l+L as a safe bound, on a ring as well). All polymers with a given anchor counted in the anchored sums, including every color/orientation/multiplicity in the actual gas. Wrap-around polymers excluded as in M (interval-overlap bound also covers actual cyclic intervals). Model polymers have exclusion lengths L≤7, absolute anchored sum A_M≤.00103 **assumed under the actual anchor convention**. Bad lengths ℓ≥5. Bad–model interactions are hard-core only or absorbed into the independently justified interaction correction δ before this theorem is invoked; this is precisely unproved M, not a consequence of registered δ_true. The activities u(γ) below are nonnegative upper bounds for absolute actual bad activities.

For positive a,c',κ define the bad anchored sums
\[
 S^*=\sum_{\gamma:\mathrm{anchor}=0}u(\gamma)e^{a\ell(\gamma)+\kappa(\ell(\gamma)+7)},
 \quad S_1^*=\sum_{\gamma:\mathrm{anchor}=0}\ell(\gamma)u(\gamma)e^{a\ell(\gamma)+\kappa(\ell(\gamma)+7)}.
\]
Use a common translation-invariant type-by-type activity envelope (uniform over anchors for each type separately) if not exactly homogeneous; S* and S1* are computed from that envelope. Uniform aggregate per-anchor sums alone are insufficient for the overlap estimate with arbitrary anchor-dependent length distributions. Let
\[
 b_M=7c'+7(a+S^*)+S_1^*,\quad
 c'\ge\tfrac{12}{5}A_Me^{b_M},\quad
 \kappa\ge e^{7c'} A_Me^{b_M},\quad
 S^*+(S_1^*+12\kappa)/5\le a.
\]
These are exactly the old numerical BI fixed-point inequalities, allowing inequalities instead of equality (certifiable strict boxes). No claim the numerical equalities from mpmath alone constitute interval certification.

## 2. Rooted absolute cluster estimate used

For a hard-core gas with countable species and weights v, suppose Σ_{Y incompatible X}|v(Y)|e^{c(Y)}≤c(X). Then log Z has absolute Mayer expansion grouped by multiset cluster type C; write Ψ(C) for its weight including the multiset factorial. For a given label X,
\[
 \sum_{C\ni X}|\Psi(C)|\le |v(X)|e^{c(X)}.
\]
This anchored form also gives external test ∑_{C hitting Y}|Ψ(C)|≤∑_{X incompatible Y}|v(X)|e^{c(X)}. These follow from the rooted version of the standard hard-core tree graph bound: the sum with a distinguished first particle X has normalization 1/(n−1)!, dominates the cluster sum with X counted once even when X repeats, and its non-X tree-weight sum is at most e^{c(X)}. To see the latter, rooted labeled tree enumeration with nonnegative activities is majorized by the recursion D(X)=exp(Σ_{Y incompatible X}|v(Y)|D(Y)), starting from D₀=1 (finite depth), by exponential enumeration of unordered children with factorial denominators. e^{c(X)} supersolves, so all depth sums bounded. The hard-core connected graph coefficient tree inequality is the standard Penrose/Ueltschi hard-core case; it is also the anchored corollary cited in the v3–v5 source drafts (Ueltschi 2004, Thm 1 + anchored formula (5)). It guarantees Z≠0 and equality with the exponential cluster sum. Repetitions of a particle label in the rooted series are allowed; overcounting a cluster's multiple hits only increases the absolute bound.

The exact same estimate with v(X)=w(X)e^{d(X)}, d≥0 additive, yields tilted cluster estimates |Ψ(C)|exp(Σ_{X∈C}d(X)) in terms of the original w. This is the version required below; it is not an unjustified assumption of independent cluster labels. Summability follows from the finite ring anchored sum and the bounds, with countable species by monotone majorants and absolute convergence.

## 3. BI.1 exact conditional factorization

Under M, for each compatible set B of bad polymers, the allowed model gas has all model polymers incompatible with any member of B removed. Model-only cluster expansion therefore gives
\[
 Z_M(B)/Z_M=\exp(-\sum_{C\text{ hits }B}\Psi(C))=\prod_{C\text{ hits }B}(1+f_C),
 \qquad f_C=e^{-\Psi(C)}-1,
\]
with each cluster type C counted once even if it hits several bad members. Expand over a selected set F of cluster labels. Form the bipartite graph B∪F, joining C to each incompatible bad member it hits. Its connected components Γ have distinct bad vertices and distinct cluster labels; every cluster label has at least one bad neighbor. Each component activity is product of bad activities and f_C. Two components incompatible if their bad vertices intersect/overlap, if they share a cluster label, or if a cluster label in one hits a bad vertex of the other. Model cluster–cluster physical overlap by itself is **not** incompatibility. Compatible sets of decorated components reconstruct B,F uniquely. Thus Z=Z_M Ztilde exactly, assuming the absolute sums established below. This is the previous independent BI.1 proof and matches the referee.

## 4. Reconstruct the precise κ tree majorant

To avoid relying on an unrecorded lower bound for model exclusion length, set its *effective* length L_X=max(5, actual interval length), still ≤7. This only increases overlap/charge estimates; actual interval anchor counts remain valid. For a model cluster C set L_C=Σ_{X∈C}L_X, with constituent multiplicities, hence L_C≥5. Define model tilt
\[
 d_X=L_X(a+S^*)+S_1^*,\qquad c(X)=7c' .
\]
Every weighted model incompatible-neighbor sum is ≤14 A_M e^{b_M}≤7c', by the original c' inequality (7*12/5=16.8>14). Thus the model-only tilted cluster expansion is valid even if some actual model intervals have length below 5. For any interval polymer Y of effective length l_Y, the anchored cluster estimate yields
\[
 \sum_{C\text{ hits }Y}|\Psi(C)| e^{\sum d_X}
  \le (l_Y+7) A_M e^{b_M}.
\]
Also each |Ψ(C)|≤7c': choose a constituent X and apply the external-anchor KP estimate ∑_{C' hitting X}|Ψ(C')|e^{Σd}≤c(X), or the anchored vertex estimate above plus the model self-incompatibility bound (X incompatible with itself). Thus |f_C|≤e^{7c'}|Ψ(C)|, and
\[
 \sum_{C\text{ hits }Y}|f_C|e^{\sum d_X}\le\kappa(l_Y+7). \tag{1}
\]
This is exactly the old κ constant, not an estimate with hidden cluster-size factor. Model gap interactions are still the unproved M assumption.

For decorated components Γ define charge length
\[
 L(\Gamma)=\sum_{\gamma\in B_\Gamma}\ell(\gamma)+\sum_{C\in F_\Gamma}L_C .
\]
This is an additive charge, not geographic support length (supports may overlap). We prove that sums of absolute activities times e^{aL(Γ)}, rooted at a specific bad γ or cluster label C, satisfy respectively
\[
 T_B(\gamma)\le u(\gamma)e^{a\ell(\gamma)+\kappa(\ell(\gamma)+7)},\qquad
 T_C(C)\le |f_C| e^{\sum_{X\in C}d_X}.\tag{2}
\]
Choose a deterministic spanning tree of the component's connected bipartite graph rooted at the specified label. This map is injective on components because the tree retains **all** vertex labels, including which multiset cluster type is a vertex. Drop constraints of no repeated labels, other edges, and compatibility among the bad vertices, obtaining nonnegative labeled rooted tree sums. Distinct children can be counted in ordered lists divided by degree factorial (all orderings counted exactly), extend to arbitrary repetitions for an upper bound. Recursion is
\[
 T_B(\gamma)\le u(\gamma)e^{a\ell}\exp(\sum_{C\mathrm{hits}\gamma}T_C(C)),\quad
 T_C(C)\le |f_C|e^{aL_C}\exp(\sum_{\gamma\mathrm{hits} C}T_B(\gamma)).
\]
Interpret as finite-depth majorants, then monotone limit, so no circular use of infinite unknown sums. The candidates in (2) supersolve: first follows (1); second, a bad polymer hits C only if it intersects some constituent X, so weighted anchored bad sum over hits ≤Σ_{X∈C}(L_X S^*+S_1^*) by interval-overlap count. Multiplying e^{aL_C} gives exactly e^{Σd_X}. This reconstructs the old κ(l+7) decoration bound in the stronger meaningful form of a rooted aggregate sum (divide e^{aℓ} if quoting unweighted root activities). No claim that each component has only one bad vertex.

## 5. Reconstruct BI.3 decorated gas KP constant and log charge

For external decorated Γ, count incompatible Γ' with activities times e^{aL(Γ')}. For each bad vertex γ of Γ:
* Γ' containing a bad vertex incompatible with γ: ≤ℓ S^*+S_1^* from (2) and anchor count.
* Γ' containing a cluster hitting γ: ≤κ(ℓ+7) from (1),(2).

For each cluster C in Γ:
* Γ' containing a bad vertex hitting C: ≤Σ_{X∈C}(L_X S^*+S_1^*).
* Γ' containing the identical cluster label C: ≤T_C(C)≤κ(L_C+7). Indeed C hits any of its constituents X by self-incompatibility, and (1) bounds this one term by κ(L_X+7)≤κ(L_C+7).

This covers all incompatibility routes exactly as BI.1; some incompatible components charged more than once, harmless. All effective lengths ≥5, so l+7≤(12/5)l, and Σ constituent unit-count within C≤L_C/5. Therefore
\[
 \sum_{\Gamma'\not\sim\Gamma}|\tilde w(\Gamma')|e^{aL(\Gamma')}
 \le [S^*+(S_1^*+12\kappa)/5]L(\Gamma)\le aL(\Gamma).
\]
Decorated KP applies. Its total log absolute charge ≤Σ_Γ |tilde w(Γ)|e^{aL(Γ)}≤Σ_γ T_B(γ)≤pS^*, since each component has at least one bad vertex. Consequently |Z|≥|Z_M|exp(−pS^*). This proves the registered analytical BI factorization, tree constant, and log bound conditional on M and actual anchored sums, without the missing P2 text.

## 6. Simpler direct KP proof (even stronger conditional log bound)

Under the exact same scalar inequalities, the original full two-species gas also satisfies KP directly with charge aℓ on bad and the constant b_M on *each* model particle. For external bad Y:
\[
 \sum_{Y'\not\sim Y}|w(Y')|e^{c(Y')}
 \le \ell S^*+S_1^*+(\ell+7)A_M e^{b_M}
 \le a\ell .
\]
For external model Y:
\[
 \sum_{Y'\not\sim Y}|w(Y')|e^{c(Y')}
 \le7S^*+S_1^*+14A_M e^{b_M}\le b_M.
\]
Pure-model cluster terms of full log Z equal those of log Z_M exactly; all others contain a bad label, and their absolute sum charged once to a bad vertex is ≤Σ_bad |w(γ)|e^{aℓ}≤p S_bare(a)≤pS^*. Thus original log bound holds, and the smaller conditional charge p S_bare(a) is also valid under these same inequalities. This argument bypasses decorated tree counting entirely if only modulus is needed. No new physical threshold asserted without rigorous arithmetic and remaining inputs. In particular it does not rescue registered 3307 on its original bare assumptions.

## 7. Scope, unresolved M, and dependencies

The above resolves the detailed missing mathematical tree/KP proof conditional on the actual interval-anchor convention used by M and its numerical inequalities. It does not supply M itself: the coded hard-core model/background decomposition from orbit products, bad–model gap interactions being absent or already covered by δ_true, possible ring/wrap omissions, and the exact count of all model labels/colors/orientations per anchor remain independent requirements. Source N11 reports Σ_types|φ|≤1.03e-3 for a model bump gas, not proof that the later level-h_p mixed ε-carry gas obeys the same convention, and the old audit explicitly warns of factor-2 mismatch. If actual anchored A_M doubles one must recompute scalar bounds (old sensitivity rows already show this). H1-bad/TRACE336 remains open and still needed for tail; no proof of H1 or R′. TRACE332's H1→H3 conditional statements should not be described unconditional; this proof only removes the missing tree argument *given* M. TRACE341 is direct dependent, arithmetic-only rows remain conditional on original M, AM, H1-bad and idealized crossover omitted budgets. Its published mpmath numerical minima are not promoted to exact least-prime thresholds by this proof.

Recommendation: update the partial independent review of TRACE340's analytical BI.2–3 to verified **under explicit M and anchor normalizations**. Keep claim state CONDITIONAL and named blockers. The direct proof can be added as simpler alternative; decorated activity bound interpreted as rooted weighted sum (2), which is sufficient for KP and log bound. No repository writes.

## 8. Independent rational strict KP guards (conditional numerical inputs only)

guards.py reads the existing certified absolute-activity decimal ceilings as exact decimals (no binary float conversion), groups by actual span+g0, and uses rational positive exponential series with rigorous remainder, rational sqrt upper, and rational atanh-log brackets after power-of-two reduction. It certifies θ<.78644 and geometric q<.630057, then upper bounds finite and infinite-tail weighted S*,S1*. It independently checks strict supersolution inequalities for the following conservative rounded boxes, rather than trusting fixed point equality from mpmath. For C=.082,J0=12 choose a=.004410, κ=.001113, c'=.00263: S*≤.000351671942, S1*≤.006511739558, c' target≤.002620279478, κ target≤.001112069002, KP left≤.004325219853 <a. For C=.00088,J0=12 choose a=.002672, κ=.001089, c'=.00259: S*≤.000002488243050, S1*≤.000024574546322, c' target≤.002564859066, κ target≤.001088243355, KP left≤.002621003153 <a. The arithmetic inequalities use Fractions; displayed decimal ceilings are outward-rounded for readability. guards.txt records successful assertions; does not certify crossover least primes or original CA activity generation. Assumptions remain actual model anchor A_M=.00103, H1-bad shell/tail and M.

Normalization ambiguity is not superficial: N11 REPORT_N11 §0 gives X_gas=2[(1+Λ)^p−1], Λ=R+2 w*, and §3 defines A through Σ_types|φ| for the dilute model; THEOREM_DRAFT_v5 §2 calls the per-site ReΛ=2Σ_model Rew and later H3 bad sums already have factor2. One cannot transfer A_M=.00103 between these conventions without explicit identification of all line/background, signed/type and anchor indices in the actual M partition. Dense/surjectivity and interaction prefactors were expressly listed open in N11. Thus the reconstructed cluster theorem does not resolve the mapping from arithmetic gas to M and does not close H1/H3 unconditionally.
