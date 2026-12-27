# Actual raw collective-total-zero chronological columns: finite-rank deletion with arbitrary local refinements

**Thirteenth-wave actual theorem.** The full fixed-order collective total-hop complementary logarithmic gap yields a deterministic signed-sector theorem for the SINGLE original physical coordinate-path trace of \(|\operatorname{Tr}U_N^m|^2\), not just balanced moments of a phase-twirled product. For any fixed number r of equal-length disjoint chronological blocks, the marker that their aligned offset labels sum to zero modulo N at **every column** has a uniformly bounded raw score. Moreover arbitrary deterministic column-varying coordinate subprojections refining that exact relation preserve the bound. The proof uses the exact traceless derangement invariant rank, a nested two-step loss comparison for varying projections, and a Schatten Hölder nuclear-norm budget, so there is no count of allowed histories, Bell calendars, or number of local refinements. For the unrefined marker the leading free-seam expression is a sum of actual normalized bare trace factors for the nonidentity cyclic rotations; with no seams it is exactly r−1+o(1). Combining this with the twelfth-wave raw sign-distinct relation reduction deletes these additional markers at canonical O(1/N) cost. The unmarked remaining sign-distinct, non-total-zero record interference is not evaluated.

## 1. Native setup and exact collective invariant rank on traceless tapes

Use the literal unchanged U_N, tau=10^-80, sufficiently large odd N (in particular the intended tower 41^n), full End with ordinary HS norm, Q=Ad U_N, normalized scalar u=I/sqrt N, K=u^perp, D=N²−1. Actual physical coordinate-offset projections P_c retain |j><j+c|, all reducing scalar/traceless as in TRACE483/1911 and the preceding twelfth-wave raw theorem. On full End^{⊗r} identified with operators on (C^N)^{⊗r}, V_r=Q^{⊗r} and the exact collective total-hop projector is
\[
 P_{r,N}=\sum_{c_1+\cdots+c_r=0\pmod N}
                       P_{c_1}\otimes\cdots\otimes P_{c_r}.      \tag{1}
\]
Every actual physical tensor-factor permutation operator R_π, π∈S_r, is invariant under collective conjugations; denote by \(\mathscr P\) their span. Its dimension is r! for N>=r, since applying any linear combination of these operators to a standard physical basis tensor of r distinct labels gives distinct basis tensors. Let Π denote its orthogonal projection. The all-fixed-order actual collective logarithmic gap theorem (Handoff `native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md`, independently reviewed companion) states for each fixed r>=1 that \(\|(P_{r,N} V_r P_{r,N})^2|_{\operatorname{ran}P_{r,N}\cap\mathscr P^\perp}\|\le 1-c_r/(\log N)^2\) eventually. The fixed span reduces the compression and V_r; this is the exact sum of offset labels mod N, not a broad aperture. We use only this proved spectral norm gap at the literal map, not any conclusion about phase-averaged products as a substitute for the pin.

Let E_K be the orthogonal projection onto K^{⊗r}, the product of traceless coordinate-factor projectors. All collective adjoints preserve scalar/traceless in each factor, and so do P_{r,N} and V_r. E_K also commutes with the Haar balanced projector Π (as in the all-r moment theorem); equivalently this commutation follows from preservation by the spectral projection onto all collective fixed vectors. We can check its rank and image directly. Use HS-normalized physical permutations \(e_\pi=N^{-r/2}R_\pi\); they have unit norm in ordinary HS on full End^{⊗r}. The scalar projection at factor a acts on a physical operator X by inserting I_a/N times its partial trace over a. If π fixes a, this projection fixes e_π (its local factor already I). If π does not fix a, contracting that physical tensor factor around the permutation's cycle removes a from the cycle and replaces it by a fixed point: the resulting vector is \(N^{-1}e_{\pi^{(a)}}\), where π^{(a)} fixes a and otherwise agrees with the cycle of π shortened by a. This follows directly by summing the row and column index of the permutation matrix in that tensor factor; the trace contributes N only for an already fixed position. Thus the product of complementary scalar projections kills every π having a fixed point. For a derangement π, its image v_π=E_K e_π satisfies
\[
             v_\pi=e_\pi+\sum_{\tau:\,\tau\text{ has a fixed point}}c_{\pi,\tau}e_\tau,
   \qquad \|v_\pi-e_\pi\|\le r/N.                             \tag{2}
\]
Indeed expand the product of the r projections I−P_scalar,a for the representation formula; every nonempty scalar term introduces at least one fixed point, and subsequent scalar operations preserve already fixed positions. The norm bound follows from telescoping commuting orthogonal projections starting at e_π: each original scalar projection of a derangement has norm 1/N, and other factors contract. By full permutation linear independence, the projected derangements are linearly independent (their derangement coefficients in the full basis are exactly those of the original derangements). Their span is the entire collective fixed space on K^{⊗r}. Thus, with Π_K its orthogonal projection and !r the fixed finite number of derangements,
\[
              \operatorname{rank}\Pi_K=!r.                    \tag{3}
\]
For r=1, !1=0 and the assertion has the obvious empty fixed space interpretation. Below r>=2 is fixed. The full gap restricts to K^{⊗r}, leaving precisely this fixed span. All scalar removals are actual Hilbert-space projections, not an informal subtraction of a guessed scalar rank.

Also the Gram comparison is uniform for fixed r. For full normalized permutations \(\langle e_\pi,e_\sigma\rangle=N^{\#\operatorname{cycles}(\pi^{-1}\sigma)-r}\), as direct counting of the diagonal entries of a permutation matrix. Thus the Gram of the v_π for derangements is I+O_r(1/N) by (2). If W is the column map with columns v_π, then Π_K=W(W^*W)^−1 W^*, and the finite rank/norm estimate gives, embedding in full End^{⊗r},
\[
             \left\|\Pi_K-\sum_{\pi\text{ derangement}}
                    |e_\pi\rangle\langle e_\pi|\right\|_1
                                      =O_r(1/N).               \tag{4}
\]
Indeed first replace (W*W)^−1 by I with fixed rank error O_r(1/N), then replace each v_π by e_π, each rank-one difference nuclear norm O_r(1/N) by (2). This estimate will be used only for the explicit boundary leading scalar. No orthogonality of projected derangements at finite N is assumed.

## 2. Arbitrary varying additional local projections retain a finite nuclear budget

From now on all operators act on K^{⊗r} unless stated. Write R=P_{r,N}|_{K^{⊗r}}, V=Q^{⊗r}|_{K^{⊗r}}, A=RVR. Let \(\delta_N=c_r/(\log N)^2\) decrease c_r if needed. Since Π_K reduces A and A acts identically on it, for any unit x∈ran R with x⊥ran Π_K,
\[
                     1-\|A^2 x\|^2\ge\delta_N.               \tag{5}
\]
We will not require added column projectors to preserve Π_K. Let \(P_0,P_1,P_2\le R\) be any orthogonal subprojections (they may all differ), and B=P_2 V P_1 V P_0. For x∈ran P_0 unit let y=P_1 Vx, z=RVx. Define \(L_1=\|(I-P_1)Vx\|^2\), \(L_2=\|(I-P_2)Vy\|^2\). Then \(L_1+L_2=1-\|B x\|^2\), actual successive Pythagorean losses. The first R-loss ≤L_1 and ||z−y||²≤L_1. Also
\[
      \|(I-R)Vz\|^2\le2\|(I-R)Vy\|^2+2\|(I-R)V(z-y)\|^2
                         \le2L_2+2L_1.
\]
Consequently \(1-\|A^2x\|^2\le3(1-\|Bx\|^2)\), the variable-endpoint version of the nested projection loss comparison in the twelfth-wave proof. For x in ran P_0∩ran Π_K^perp combine with (5), obtaining \(\|Bx\|\le\sqrt{1-\delta_N/3}\le1-\delta_N/6\). The same holds for any unit vector in the subspace \((\operatorname{ran}P_0\cap\operatorname{ran}\Pi_K^\perp)\oplus(\operatorname{ran}P_0)^\perp\), by projecting to its first summand before B. This subspace has codimension at most !r. By the elementary singular-value min-max principle (or intersect any subspace of !r+1 right singular vectors with this codimension space),
\[
        \|B\|\le1,\qquad s_{!r+1}(B)\le1-\delta_N/6.       \tag{6}
\]
This is a finite **rank budget**, not a norm gap for arbitrary refined projections on their entire range. In fact Π_K need not be invariant under refinement, but at most !r uncontrolled singular directions per two-step factor suffice for the following result.

Choose any d-column sequence of deterministic orthogonal projections \(P_t\le R\), t=0,...,d−1. Actual marked transfer \(X=P_{d-1}V\cdots P_0 V\) has an initial V and d−1 internal transitions between the projected spaces. Group the internal transitions in n=\(\lfloor(d-1)/2\rfloor\) two-step factors of the form B above, sharing end/start projections (idempotence removes the duplicates); remaining one-step and endpoint factors are contractions. For n>=1 use the Schatten Hölder inequality on the n paired factors, with exponent n for each, and operator norm on remaining factors. By (6), each satisfies
\[
       \|B\|_n^n=\sum_j s_j(B)^n\le !r+D^r(1-\delta_N/6)^n .
\]
Consequently the complete nuclear norm satisfies
\[
 \boxed{\quad \|X\|_1\le !r+D^r e^{-c'_r\lfloor(d-1)/2\rfloor/(\log N)^2}.
                                                           \quad}            \tag{7}
\]
No dimension prefactor multiplying !r, and no counting of variable projection types. Projections may be chosen completely differently at every date; proof neither telescopes small deviations of P from R nor assumes shared singular directions. At d>=a_1 N, fixed a_1>0, error is o(1), indeed faster than every power. Arbitrary additional diagonal **orthogonal projections** supported within R are included. Arbitrary intervening unit phases or diagonal signed contractions at the projected dates are NOT covered by the nested loss argument (a phase could preserve norm and change the vector, defeating the first-step loss comparison). Nor is an arbitrary union of restrictions depending nonlocally on whole records implicitly a single such projection. This precise boundary is important.

## 3. Actual one-copy chronological total-zero marker and explicit leading boundary

Choose r fixed disjoint equal-length chronological blocks of d consecutive physical coordinate-offset labels in a single length-m original trace of Q on K. Let b_a>=0 free seam lengths immediately after block a, a=1,...,r, m=rd+sum b_a; d>=a_1N and m in a fixed positive macroscopic band. Impose at **each aligned column t** the modular equality that the sum of the r original offset labels c_{a,t} is zero. This is equivalent to \(w_1+\cdots+w_r=0\) componentwise mod N for their full original records w_a. Additional local selections at that column of any subset of the allowed r-tuples of offsets give an exact coordinate projector P_t<=R in the r-copy physical offset tensor. More generally one may impose finer local coordinate basis restrictions on that tensor provided the corresponding projectors reduce K^{⊗r} or are used intrinsically there; the offset-only constraints certainly do. To avoid any ambiguity about scalar/traceless coordinate projections we restrict canonical applications below to offset-tuple projections built from the given P_c, which do preserve every scalar/traceless pattern. No condition on actual seam offset records is imposed.

The exact chronological tensor trace identity (TRACE1911/1923) gives this original selected signed subtotal on K as
\[
             Z=\operatorname{Tr}_{K^{\otimes r}}
                [\mathcal R_\sigma(\bigotimes_a Q^{b_a})X],   \tag{8}
\]
where sigma is the chronological r-cycle orientation for which \(\operatorname{Tr}[\mathcal R_\sigma(B_r\otimes\cdots\otimes B_1)]=\operatorname{Tr}(B_r\cdots B_1)\). Here \(\mathcal R_\sigma\) rotates tensor factors of End, not generator endpoint labels, and seam factors occur in the corresponding block order. The formula is checked by expanding each aligned column and using the single closed chronological index cycle; free seams are summed coherently to actual Q powers (unitary). No positivity of original boundary factors assumed. Since terminal operator is unitary, (7) proves
\[
                         |Z|\le !r+o(1)                       \tag{9}
\]
for arbitrary varying refinements as above, uniform in all local masks and seam choices with the prescribed macroscopic marked length. The statement even allows arbitrary terminal contraction in place of rotation and free seam powers; (8) identifies precisely the actual original one-copy closure used here.

For the unrefined relation P_t=R at all columns, X=(RV)^d=A^{d-1}RV and A fixes Π_K; the actual norm gap yields
\(
 X=\Pi_K+O_{{\rm op}}(e^{-c_r d/(\log N)^2})
\)
with error times ambient fixed-r polynomial dimension still negligible in (8). This gives an explicit actual leading seam scalar. In ordinary full End^{⊗r}, \(\mathcal R_\sigma\) is the collective adjoint by the physical replica permutation R_σ: it maps X_1⊗...⊗X_r to the corresponding permutation of tensor factors. The extension of the seam tensor is Ad(W), W=⊗_a U^{b_a}. Let \(W'=R_\sigma W R_\sigma^*=\bigotimes_a U^{b_{\sigma^{-1}(a)}}\) in the convention that R_σ sends a factor at a to σ(a). Using (4) and the terminal contraction, the leading trace is the sum over derangements π of the overlaps
\[
 N^{-r}\operatorname{Tr}\big[R_\pi^* W'R_{\sigma\pi\sigma^{-1}}W'^*\big]
       =N^{-r}\operatorname{Tr}\big[(W'^*R_\pi^* W'R_\pi)R_{\tau}\big],
                   \qquad\tau=\pi^{-1}\sigma\pi\sigma^{-1}.    \tag{10}
\]
Both sides are exact ordinary physical trace identities for the actual U powers. The difference caused by (4) is O_r(1/N) since the terminal op norm is one. The operator in parentheses on the right is a tensor of one-body unitary powers \(U^{b_{\sigma^{-1}\pi(a)}-b_{\sigma^{-1}(a)}}\). Trace of a tensor product times R_τ factors into traces of the products of the factors along each cycle of τ, by repeated index identification. Hence if τ≠id its normalized absolute value is <=N^{#cycles(τ)−r}≤1/N. If τ=id, then π commutes with the chronological r-cycle σ; such π are its rotations, and among them the derangements are precisely the r−1 nonidentity rotations σ^j, 1≤j≤r−1. Relabeling a by σ^-1(a) gives the product of normalized one-body seam-difference traces. Thus for arbitrary deterministic free seam lengths (including macroscopic ones),
\[
 \boxed{\quad Z_{\rm coll,weak}
      =\sum_{j=1}^{r-1}\prod_{a=1}^r
             \frac{\operatorname{Tr} U_N^{b_{\sigma^j(a)}-b_a}}{N}
                     +O_r(N^{-1}+D^r e^{-c_r d/(\log N)^2}).\quad}       \tag{11}
\]
The orientation in (10) fixes the displayed sign; using the inverse chronological convention conjugates/reindexes the rotations and leaves the sum equivalent. Every negative power is the true unitary inverse. No assumption of equal or sublinear seam lengths was used, because the terminal factors are the actual one-body Ad U powers and fixed-rank Π_K approximation on normalized permutation vectors is O(1/N). This differs from a static exterior whose powers only have rank-based comparison to true Ad U for sublinear times. If there are no seams, or all seams equal, the leading sum is r−1. In fact for no seams the invariant trace is exactly r−1 even before Gram estimation: replica rotation conjugates each independent projected derangement by sigma, permuting that basis, so its trace on the invariant space equals the fixed-derangement count. For unequal seams (11) keeps their native factors; no positivity is inferred for arbitrary products. Bound (9) sufficient for deletion regardless.

## 4. Canonical reduction with scalar and exact sign-relations handled

The full End scalar component u contributes exactly one to the full identically zero offset word and nothing if any offset is nonzero. Any local tuple-of-offsets projector made from P_c preserves scalar/traceless; on the actual one-copy full trace its scalar contribution is either 0 or 1, determined by whether the all-zero original record satisfies the marker. In particular unrefined total-zero relation always accepts it; other local restrictions may exclude it. On K the preceding proof bounds its selected score by a fixed constant for d>=a_1N. Thus the actual full raw score for every prescribed local refinement of the full-r total-zero column marker is O_r(1) per clock; the scalar one is explicitly separate, not counted as a traceless derangement. A compact-band bounded-weight canonical sum with normalization N^-2 costs O_r(1/N) for any such one predetermined family per clock, even allowing an arbitrary (possibly huge) union of local offset-tuple possibilities at each individual column within the exact total-zero relation. Arbitrary unions coupling choices across dates are not automatically a local projector and are not claimed.

There is a useful exact combination with the twelfth-wave sign-distinct macroblock theorem. For the SAME r predetermined aligned macroscopic blocks at each clock, take the total-zero column sector and within it require that all r complete block records are nonzero and mutually inequivalent under whole-record sign reversal. This latter condition is the complement of the finite events that a block is identically zero or two full block records agree up to sign. Each SUCH event, even if imposed at multiple block positions, is a conjunction of per-column coordinate equalities in the offset labels: one record zero means c_{a,t}=0 for every t; sign equality means c_{a,t}=±c_{b,t} for all t. Any intersection of fixed events with total-zero is therefore a sequence of coordinate projectors P_t≤R, to which (7)–(9) apply. Exact finite inclusion-exclusion has at most 2^{r+2 binom(r,2)} terms at fixed r, independent of d,N; inconsistent constraints simply give empty sets or the true all-zero restrictions. Consequently the raw signed subtotal of the sign-distinct nonzero family INTERSECTED with the whole-record total-zero relation is still O_r(1) per clock. No counting sum over the label assignments or all microscopic calendars appears. In particular the existing sign-distinct canonical reduction can subtract this additional collective sector exactly.

The actual original canonical statistic therefore has the deterministic reduction
\[
 \boxed{\quad V_N=N^{-2}\sum_m w(m/N) Z_{\rm rem}(m)+O_r(N^{-1}),\quad}    \tag{12}
\]
where Z_rem(m) is the actual raw original physical coordinate-path subtotal for that predetermined collection of r equal macroscopic blocks with free seams, **each record nonzero, all records mutually distinct even modulo whole-record sign reversal, and their componentwise sum not the identically zero offset word**. Here w is the literal compact positive canonical clock weight (or any uniformly bounded fixed compact positive clock weight). First remove zero and repeated-up-to-sign patterns using the twelfth theorem, then the collective-zero intersection by the finite IE just proved. Scalar 1 incurs O(1/N) under canonical normalization. This is a true further unmarked canonical reduction: no average over block selections, phase twists, or auxiliary operators substituted for the physical trace. The retained remainder is NOT evaluated, and the set of discarded constraints is not asserted exhaustive. In particular (12) does not assert the same for arbitrary combinations of signed sums with mixed signs, simultaneous *overlapping subset* relations that do not imply the FULL collective total-zero relation, or unions over an increasing collection of different block placements. The proved all-r gap has r fixed independent of N, not a growing-order norm result. Full Sine₂ and the pinned canonical pair scalar remain open.

Dependencies: actual TRACE483, exact chronological TRACE1911, proved all-fixed-order collective total-hop logarithmic gap, and twelfth-wave native raw sign-distinct macroblock reduction. Elementary permutation partial-trace identity, variable nested loss and finite Schatten Hölder, plus actual chronological boundary algebra. Finite tests and Lean kernels below verify only constituent facts, not the native semiclassical gap or unrestricted BGS asymptotics.
