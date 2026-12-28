# Actual arbitrary weighted and fine-mask fuzzy marker deletion by a near-unit-circle nuclear budget

**Registry:** BGS-TRACE-1971. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Deterministic improvement beyond invariant-preserving markers.** The previous affine/soft atom theorems evaluated protected coefficients when exact coordinate filters reduce the common atom invariant space, and did not claim exponential decay for arbitrary finer masks that mix it. We now show that a **uniform nuclear norm budget all the way to a suitable near-unit circle** is enough to delete whole low-defect layers at vanishing canonical cost even for arbitrary such filters. This keeps a radius of order the full window loss budget (not divided by an extra log), though the raw subtotal need not be O(1). It also covers arbitrary modular weighted linear systems when their row spans supply the signed witness triples; original weight rows and coefficients need not be 0,±1 or preserve atom invariants. No use of randomized time twists or phase ensembles substitutes for the actual unmarked score.

## 1. General local success filters and containment witnesses

Use the unchanged literal odd-dimensional native U_N, τ=10^-80, traceless operator space K, D=N²−1, Q=Ad U_N|_K, fixed r tapes and V=Q^⊗r. On K^⊗r, let E_t be **any** orthogonal offset-coordinate success projection at each aligned date t, 0≤t<d (allow E_t=I or zero and arbitrary changing allowed offset subsets). Let F_t be any additional orthogonal projection made from the same commuting offset-coordinate projections, so F_t commutes with E_t. These filters preserve the traceless/scalar decomposition of each physical tape, as the usual offset projections do. They need **not** preserve any permutation invariant span. Let
\[
        B_t=F_tE_t,\quad T_t(z)=F_t(E_t+z(I-E_t))V=(B_t+z(F_t-B_t))V.       \tag{1}
\]
This is the actual local soft multiplier, 1 for successful selected labels, z for failed selected labels, zero for rejected F_t labels. For |z|≤1 it is a contraction. We impose the following sufficient witness condition, not a row representation assumption on E_t:

Choose a finite family \(\mathscr R\subset\{-1,0,1\}^r\setminus\{0\}\) of signed rows whose supports cover every marked tape. Its signed incidence atoms \(\mathscr A\) have exact common invariant projector \(\Pi_{\mathscr A}\), rank \(R=\prod_{A\in\mathscr A}!|A|\), and uniform angle in terms of individual signed-row invariant projections, by the preceding signed-incidence theorem. Choose disjoint chronological windows I_ν of lengths L_ν≥3 inside the d-block. For each window and every row ε∈\(\mathscr R\), there must exist a witness triple of consecutive dates t,t+1,t+2 in that window and residues a_j such that
\[
                   E_j\le R_{\varepsilon,a_j}\qquad(j=t,t+1,t+2),           \tag{2}
\]
where R_ε,a is the literal affine signed-total offset projection of that row. Different witness triples may occur at unrelated dates, overlap or not, and their target residues may be completely arbitrary. The actual success projection need not equal or be expressible as a product of the witness projections. If E_j=0 containment is automatic, and global row reversal with adjusted residue is equivalent. No conditions are placed on omitted dates or further F_t. Put
\[
                    G_N=\sum_\nu\frac{1}{L_\nu+(\log N)^2}.                 \tag{3}
\]
We first establish the **full nuclear bound**, valid even when \(\Pi_{\mathscr A}\) is not reducing:
\[
 \boxed{\left\| T_{d-1}(z)\cdots T_0(z)\right\|_1
          \le R+D^r\exp[-c_r(1-|z|^2)G_N],\quad |z|\le1.}                \tag{4}
\]
If no windows are chosen only the trivial bound is needed; take G_N=0. If R=0 this is full exponential trace-norm control; if R>0 it does not assert that a particular nonzero affine target kills invariant directions under arbitrary extra masks. These distinctions are essential.

### Proof of (4): complementary-vector soft loss and Schatten min-max

The direct soft witness proof of the seventeenth and signed-incidence eighteenth theorems uses **only** the inclusions B_j≤R_ε,a at a witness triple, not the equality of B_j or E_j with any particular signed-row success monitor. For completeness fix an L-window and unit initial x_0, write x_{j+1}=T_j(z)x_j, l_j=||(I−B_j)Vx_j||, and \(\mathcal L=\sum l_j^2\) in that window. Orthogonal decomposition into B_j,F_j−B_j,I−F_j gives exactly
\[
 (1-|z|^2)\mathcal L\le1-\|x_L\|^2\le\mathcal L,\qquad
 \|x_j-V^j x_0\|\le2\sqrt{L\mathcal L}.                                  \tag{5}
\]
For any witness triple of row ε, compare the state after the first soft step with its projection y_0 onto R_ε,a_t (deviation ≤l_t); two successive hard base discarded norms are bounded by l_t+l_{t+1} and l_t+2l_{t+1}+l_{t+2}, since B_j≤R_ε,a_j. Thus base two-step squared loss from y_0 ≤8\(\mathcal L\), while ||y_0||²≥1−2\(\mathcal L\). The maintained actual mixed-sign affine row gap gives base loss at least δ_r||(I−Π_ε)y_0||² for a triple of zero targets, or δ_r||y_0||² for any nonzero witness, δ_r=c'_r/(log N)^2. In the latter case \(\mathcal L≥δ_r/(8+2δ_r)\) even if witness starts after earlier losses. If all chosen witnesses have zero targets, Π_ε commutes with V, and (5) plus the projected-vector comparison gives
\[
       \|(I-\Pi_\varepsilon)x_0\|
          \le 2\sqrt{L\mathcal L}+\sqrt{\mathcal L}+\sqrt{8\mathcal L/\delta_r}.
\]
Taking maximum over witnesses and applying the uniform signed atom angle yields \(\|(I-\Pi_{\mathscr A})x_0\|^2\le C_r(L+(\log N)^2)\mathcal L\). In particular when x_0 is in the **initial complement** of \(\Pi_{\mathscr A}\), \(\mathcal L≥c_r/(L+(log N)^2)\). This remains true in the nonzero-witness case, and the latter is true on all vectors. From (5) the actual soft window norm on initial complementary vectors is therefore at most
\[
                 1-c_r(1-|z|^2)/(L+(\log N)^2).                            \tag{6}
\]
The proof is valid at arbitrary complex |z|≤1, including ρ_N→1; its only deterioration is the explicit (1−|z|²). No assumption is made that x_j stay in the complement. This is precisely why min-max rather than invariant reduction is necessary for arbitrary F_j,E_j. The constituent comparison and uniform angle require no analytic coefficient dependence of E_j other than exact containment (2).

Since the initial complement has codimension R, singular-value min-max gives at most R uncontrolled singular values for each entire window (all ≤1), and all others bounded by (6). Outside windows all factors are contractions. For G_N>0 take the variable Schatten exponent p_ν=G_N(L_ν+(log N)^2)≥1; sum reciprocals is one. The p_ν-power of each window's Schatten norm is bounded by R+D^r exp[−c_r(1−|z|²)G_N]. Schatten Hölder across disjoint windows and operator norm outside gives (4) exactly, with no factor of ambient dimension multiplying R and no common singular directions presumed. Shared witness triples within a window cause no loss-count issue, since each comparison used the same total window loss. If every window has some nonzero witness triple, the full rank-zero version of (6) holds even if R>0, giving the same estimate with R replaced by zero. More generally one may use the sum of rates of the nonzero-witness windows for a full norm exponential, since other factors are contractions. A singleton incidence atom always gives R=0. No invariant reduction is used in this argument.

## 2. Arbitrary weighted success systems supplying signed witnesses

A particularly broad class covered by (2) is the original local success filter for a system of arbitrary modular weighted rows
\[
             A_t h=b_t\pmod N,\quad A_t\in(\mathbb Z/N)^{q_t\times r},\quad
             h=(h_1,\ldots,h_r).                                       \tag{7}
\]
Entries, q_t, targets and systems may depend arbitrarily on N,t; no rank independence or integer coefficient bound is needed. It may also be refined by any further coordinate restrictions. If for a designated signed row ε and a witness date j there is \(\lambda_j\in(\mathbb Z/N)^{q_j}\) satisfying
\[
                \lambda_j^{\mathsf T}A_j=\varepsilon\pmod N,              \tag{8}
\]
then every accepted h obeys ε·h=λ_j^T b_j mod N. Thus (2) holds with this residue. This elementary implication remains exact over composite odd N and for arbitrarily singular matrices; no division by a nonunit is used. It is not necessary to choose the same λ at different dates. A signed row family having positive coverage can be supplied in this fashion by different weighted systems in different witness triples. For example invertible full-coordinate systems contain every standard row and give singleton atoms, full gap; more generally any systems supplying enough signed rows to separate a singleton atom give full gap even with otherwise arbitrary coefficients. This is a containment theorem, not an assertion that arbitrary weighted rows enjoy their own mixed-sign log gap. If no signed witness family is available the theorem does not apply. Likewise a mask can be any nonlinear local offset set satisfying these containments, no linear equations required at all.

## 3. Near-unit-circle coefficient budget for the actual one-copy trace

Take r disjoint equal-length chronological blocks of d≥aN columns in the true original length m≤bN clock, m=rd+sum b_i, free seams b_i≥0, with actual chronological terminal unitary \(B=\mathcal R_\sigma(\otimes_i Q^{b_i})\). On the original offset-path expansion, let q(w) count dates at which the aligned coordinate tuple fails success filter E_t; the F_t selected labels are obligatory at every date. The exact raw polynomial
\[
                 H(z)=\operatorname{Tr}_{K^{\otimes r}}[B\,T_{d-1}(z)\cdots T_0(z)]
                         =\sum_{j=0}^d H_j z^j                          \tag{9}
\]
is the coherent one-copy selected score weighted only by the failure count. It follows directly from the exact folded chronological identity (TRACE1911/1923), including all free seam records coherently summed. Additional exact selection of all r full block records nonzero and mutually inequivalent up to whole-record sign reversal is allowed: expand its finite inclusion-exclusion over zero and signed equality events. Each fixed intersection inserts another per-date commuting offset-coordinate projection into F_t (not E_t). Bound (4) applies uniformly to every intersection, regardless of whether it preserves \(\Pi_{\mathscr A}\). Thus the trace polynomial for this fully sign-distinct selection also obeys
\[
           |H(z)|\le C_r\big[R+D^r e^{-c_r(1-|z|^2)G_N}\big],\qquad |z|\le1,     \tag{10}
\]
where C_r absorbs the fixed finite number of terms. This assertion about arbitrary finer masks deliberately does not identify any protected coefficient. The actual full End scalar term, if not already excluded by sign-distinctness, can be treated separately as 0 or a single monomial from the identically zero complete offset word, contributing at most 1 to the low-layer budget, since all our filters are built from the offset projections. No positivity of the raw scores or seam factors is assumed.

Suppose \(G_N/\log N\to\infty\) along the Heisenberg schedule (uniformly in clocks for the canonical conclusion). Take a fixed large A_r with c_r A_r>2r+1 and let
\[
              \rho_N=1-A_r\log N/G_N.                                    \tag{11}
\]
For all sufficiently large N, 1/2≤ρ_N<1. Then 1−ρ_N²≥A_r log N/G_N and D^r≤N^{2r}, so (10) gives |H(z)|≤C'_r uniformly on **the near-unit circle** |z|=ρ_N. This is where the full nuclear bound, rather than a fixed-disk exponential norm on a nonreducing invariant complement, is needed. Exact one-variable Parseval for this finite analytic polynomial yields
\[
        \sum_{j=0}^d |H_j|^2\rho_N^{2j}
           ={1\over2\pi}\int_0^{2\pi}|H(\rho_N e^{i\theta})|^2d\theta\le (C'_r)^2.   \tag{12}
\]
Therefore by Cauchy **the entire low-defect aggregate absolute coefficient sum** obeys
\[
     \boxed{\sum_{j\le J}|H_j|\le C'_r\sqrt{J+1}\,\rho_N^{-J}.}             \tag{13}
\]
This is a bound on the signed coefficient aggregate at each failure count, not the sum of absolute individual microscopic path scores. It retains all possible labels and locations at failed dates. It also permits any bounded weights depending only on those low failure counts. Using a termwise Cauchy bound instead would lose a factor √(J+1).

Given any fixed α∈(0,1/2), put \(J=\lfloor\eta_r G_N\rfloor\), with η_r>0 sufficiently small fixed that 2A_r η_r≤α. Since −log ρ_N≤2A_r log N/G_N, (13) gives
\[
                 \sum_{j\le J}|H_j|\le C'_r N^\alpha\sqrt{J+1}.             \tag{14}
\]
Thus a **radius proportional to the full window budget G_N** is retained even with arbitrary local masks that mix atom invariants. Because the disjoint windows all have length≥3, their number ≤d/3, and G_N≤d/[3(log N)^2]≤C N/(log N)^2 on the Heisenberg band, the per-clock low-layer signed sum is O_{r,α}(N^{1/2+α}/log N). In the actual canonical clock sum N^-2∑_m w(m/N)|Tr U_N^m|² with bounded compact support w, there are O(N) clocks. Removing at each such m the designated selected low-defect sector from the original signed raw remainder therefore incurs
\[
           \boxed{\text{canonical error } O_{r,\alpha}(N^{-1/2+\alpha}/\log N)=o(1).}    \tag{15}
\]
Take α=1/4 for a concrete O(N^-1/4/log N) bound; α may be taken arbitrarily small fixed by reducing the defect-radius constant η_r accordingly. This allows exactly nonzero/sign-distinct selection and arbitrary additional coordinate masks, including weighted affine systems that mix invariants. Prior zero/sign-repeat deletion may be applied first at its separate O(1/N) cost if desired. The per-clock O(N^{1/2+α}/log N) is genuinely weaker than O(1), so (15) is a vanishing canonical error result only, not a uniform O(1) protected-score evaluation. In particular it avoids the false claim that a sparse nonzero target and arbitrary mask mixing imply exp-small physical score. No such claim is made.

If a smaller radius \(J=\lfloor G_N/\log N\rfloor\) suffices, then ρ_N^{-J}≤e^{2A_r} and the sharper budget is O_r(√(1+G_N/log N)) per clock, corresponding to O_r(N^-1/2/(log N)^{3/2}) at canonical scale. If R=0, use instead the fixed disk |z|≤1/2 in (10), which gives exp-small signed low-layer score of radius c G_N by ordinary Cauchy coefficient sum under G_N/log N→∞; similarly whenever every (or enough rate of) window has a nonzero witness for the full-gap case of §1. These refinements are exact consequences of the same nuclear/full-gap bounds.

For bounded-length staggered Heisenberg windows G_N≥c N/(log N)^2; growing windows up to L≤N^{1/2−ε} with Θ(d/L) adequate witnesses also satisfy G_N/logN→∞. Under any such schedule, (15) permits entire low-defect sets even with arbitrarily many weighted-system row labels and arbitrary columnwise filters. In a pure attained weighted-aggregate calendar with no extra masks, an individual failure count may contain an enormous number of distinct aggregate arrays. We make no uniform cardinality assertion when arbitrary masks are present; the coherent signed aggregate bound (13) does not depend on that cardinality. Arbitrarily overlapping growing libraries/other layouts or arbitrary high defect fractions are not asserted.

## 4. Optional invariant-compatible weighted systems recover the stronger exact coefficient

The general theorem requires **no** weighted invariant preservation. A simple additional sufficient condition recovers the sharper previous protected coefficient: for the original weighted equations (7), every row's entries modulo N are constant on each signed incidence atom A of the derived witness family. This includes any weighted row in the modular span of the witness family, but the stated condition is enough. On \(\Pi_{\mathscr A}\) the total offset sum on each atom is exactly zero mod N (joint collective-phase invariance on disjoint atoms). Hence every such weighted row applied to those offsets is zero; the weighted affine projection E_t acts identity iff all its desired row targets zero, otherwise annihilates this span. Orthogonality then gives reduction; no assertion for general weighted rows lacking this condition. In this branch suppose no arbitrary additional F_t masks that might mix this range are inserted. Exact nonzero/sign-distinct selection itself is still permitted by augmenting zero and signed-pair witness rows as in XVIII. Their new atom partition refines the old one, so all original constant-on-old-atom weight rows remain constant on refined atoms, and matching/zero filters act as identity on their own refined invariant spaces. New rows are witnessed all dates; original derived signed witnesses remain valid by containment (8), even if duplicated targets conflict. Thus each exact IE intersection has the invariant monomial determined by the number h(b) of dates with at least one nonzero original weighted target, and same off-complement soft error exp(−c G_N) on the half disk. The previous finite matching IE gives the identical exact coefficient Λ of atom-preserving no-2-cycle rotations (seams included); graph classes containing zero/same-sign/overlapping pair events force singleton refined atoms. In particular the score of J=cG_N low layers equals \(\mathbf1_{h(b)\le J}\Lambda\) plus exp-small error when G_N/log N→∞, with exact finite Λ and previous O(1/N) Gram correction to its seam formula. This optional branch delineates when the stronger invariant main term is justified; it is not used in (13)–(15).

**Scope.** The main robust theorem is an actual soft weighted/fine-mask selected-score nuclear estimate and low-defect vanishing canonical deletion, at the same proportional radius G_N as the prior invariant-compatible theorem. It does not evaluate arbitrary weighted rows without derived signed witnesses, any broad masks without witness containments, N-growing r, arbitrary unrestricted dense failures, or the full original pinned scalar/BGS/Sine₂ theorem. The new input is near-unit-circle radius selection and analytic Parseval for coherent raw coefficients, not a probabilistic replacement of the actual pin.

Dependencies: actual mixed-sign affine single-row gap (final source SHA81ec9328c25d1d5b4c10e190733b609a4aee9e9e7d6d8eeb2cdcaad1501b9b92), signed incidence atom overlap/asynchronous theorem SHA85c0fab59a0e7507726bde93e9f4ce9d8ee6be4e27ef8122ae5431a491a7c413, direct soft window telescope SHA28ff03d6650b7e1e68c916a0cdc067f5eb4afdbe7475842273f8f2eaa9b899de and exact chronological TRACE1911/1923. No new external dependence. Finite and Lean kernels verify constituent witness implication, coefficient and scaling identities, not the native semiclassical gap or unrestricted BGS.
