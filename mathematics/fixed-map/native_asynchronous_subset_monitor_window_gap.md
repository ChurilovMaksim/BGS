# Actual asynchronous subset-total window gap and sign-distinct fuzzy calendar deletion

**Registry:** BGS-TRACE-1965. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


This extends the simultaneous overlapping-subset theorem to staggered monitor schedules. Different subset equations need not be imposed at the same dates; gaps recur whenever each generating subset has an observed consecutive triple somewhere in a window. A direct soft-loss telescope avoids the extra squared-window penalty of treating a whole long window as a black-box hard product. It gives actual one-copy deterministic signed sector bounds at Heisenberg clocks, not cancellation of the unrestricted no-mark pin.

## 1. Schedule and uniform window theorem

Use the unchanged literal odd-dimensional native \(U_N\), \(\tau=10^{-80}\), physical traceless operator space \(\mathcal K\), \(D=N^2-1\), \(Q=\operatorname{Ad} U_N|_{\mathcal K}\), and r fixed tapes (r independent of N), V=Q^⊗r. Let \(\mathscr S\) be any family of distinct nonempty subsets covering [r], and \(\mathscr A\) its Boolean membership atoms. Use the actual dimension-free invariant projection angle (sixteenth overlapping subset theorem): if Π_S is the orthogonal projection onto the collective Ad U(N) invariant space on S with identity on its complements, and Π_A denotes the product over disjoint atoms, then
\[
 \|(I-\Pi_{\mathscr A})x\|\le C_r\max_{S\in\mathscr S}\|(I-\Pi_S)x\|,\qquad
 \operatorname{rank}\Pi_{\mathscr A}=\prod_{A\in\mathscr A}!|A|\le r!.       \tag{1}
\]
The proof of (1) is the exact bounded-word unitary commutator construction, valid uniformly in N; no new angle assumption is made. Each Π_S commutes with V: on S slots Q^⊗S is one collective adjoint, and outside S the action is unitary tensor spectators. \(\Pi_{\mathscr A}\) reduces every subset affine phase projection and V; on its range subset affine projectors are identity at zero residue and zero otherwise, V identity.

At each date t choose arbitrary deterministic subfamily \(\mathscr S_t\subseteq\mathscr S\), possibly empty, and a residue a_{S,t} for each active S. With the actual physical offset projections P_h put
\[
 R_{S,a}=\sum_{\sum_{i\in S}h_i=a\bmod N}\bigotimes_{i=1}^r P_{h_i},\qquad
 E_t=\prod_{S\in\mathscr S_t}R_{S,a_{S,t}}.                              \tag{2}
\]
Empty product is identity, and incompatible simultaneous equations give zero projection. Choose disjoint chronological windows \(I_\nu\) of lengths L_ν≥3 within a block of d columns. **Availability condition:** for every S∈\(\mathscr S\), every chosen window has some three consecutive dates belonging to that window at which S is active throughout. The triples for different S may share dates or be disjoint; no synchronization between subsets and no disjointness between their witness triples is required. All omitted dates, additional monitored dates, target residues, and gaps between windows are arbitrary. Define
\[
                  G_N=\sum_\nu\frac{1}{L_\nu+(\log N)^2}.                 \tag{3}
\]
There is a constant c_r>0 such that the pure hard transfer on K^⊗r over all d columns is
\[
 E_{d-1}V\cdots E_0V=\mathbf1_{a=0}\Pi_{\mathscr A}+O_{\rm op}(e^{-c_rG_N}),     \tag{4}
\]
where a=0 means every actual active target residue is zero, independent of unmonitored dates. Moreover with arbitrary further orthogonal coordinate filters refining E_t, the complete product has nuclear norm ≤rank \(\Pi_{\mathscr A}\) + D^r e^{-c_rG_N}. In particular a singleton atom yields full exp(-c_r G_N) control even for arbitrary additional fine coordinate refinements. If no windows are chosen the complementary norm statement is the trivial contraction bound and the nuclear estimate is understood similarly.

The main proof also gives the stronger uniform complex soft window bound needed for the sign-distinct fuzzy result. For any orthogonal coordinate filter F_t commuting with E_t set B_t=F_t E_t and
\[
         T_t(z)=F_t(E_t+z(I-E_t))V=(B_t+z(F_t-B_t))V,\qquad |z|\le1.        \tag{5}
\]
On a window of length L satisfying the availability condition, for any unit x orthogonal to \(\Pi_{\mathscr A}\),
\[
     \|T_{L-1}(z)\cdots T_0(z)x\|\le1-\frac{c_r(1-|z|^2)}{L+(\log N)^2}.        \tag{6}
\]
Here indices are relabelled within the window. This is a norm bound on vectors in the specified complement, even if F_t does not preserve it; for the pure case F_t=I it is a bound on a reducing subspace. The same full-space norm bound holds if some witness triple of an active subset includes a nonzero target, or if a singleton atom exists. When |z|=1 the bound is only contraction, not full gap.

## 2. Direct complex soft-loss telescope, including arbitrary omitted dates

Fix a window L, take x_0 unit, x_{t+1}=T_t(z)x_t, and define \(l_t=\|(I-B_t)Vx_t\|\), \(\mathcal L=\sum_{t<L}l_t^2\). Orthogonal decomposition into ran B_t, ran(F_t−B_t), and ran(I−F_t) gives the following exact inequalities:
\[
 (1-|z|^2)\mathcal L\le1-\|x_L\|^2\le\mathcal L,
 \qquad \|x_{t+1}-Vx_t\|\le2l_t.                            \tag{7}
\]
Indeed the squared lost norm at each step is its (I−F_t) component squared plus (1−|z|²) times the (F_t−B_t) component squared, and the deviation from Vx_t multiplies these two components by −1 and z−1 respectively. This is valid for complex z, including arbitrary phase. Hence at every intermediate t,
\[
   \|x_t-V^t x_0\|\le2\sum_{j<t}l_j\le2\sqrt{L\mathcal L},\qquad
   \|x_t\|^2\ge1-\mathcal L.                               \tag{8}
\]
There is no norm-reset assumption at a witness triple, and no loss term is charged to an omitted date beyond its actual filter (if E_t=F_t=I then l_t=0).

Fix S and one of its witness triples t,t+1,t+2. Write R_j=R_{S,a_{S,j}} for j in that triple. Since B_j≤R_j, the starting hard comparison vector y_0=R_t x_{t+1} differs from x_{t+1} by at most l_t: the B_t component is within R_t, and the only remaining soft output component has norm ≤|z|l_t. Also \(\|y_0\|^2≥\|x_{t+1}\|^2-l_t^2≥1-2\mathcal L\). Let y_1=R_{t+1}V y_0. Its deviation from x_{t+2} is bounded by l_t+2l_{t+1}, since R_{t+1}Vx_{t+1} and the soft output have difference of norm≤2l_{t+1} (use R_{t+1}−B_{t+1} and F_{t+1}−B_{t+1}, both within I−B_{t+1}). Thus the successive hard discarded norms satisfy
\[
 \|(I-R_{t+1})V y_0\|\le l_t+l_{t+1},\qquad
 \|(I-R_{t+2})V y_1\|\le l_t+2l_{t+1}+l_{t+2}.             \tag{9}
\]
They bound the base hard two-step squared loss from y_0 by \(8(l_t^2+l_{t+1}^2+l_{t+2}^2)\) via Cauchy (2 and 6 for the two sums). This comparison applies directly to the soft path and has **no L-dependent loss constant**. Replacing it by a generic L-step soft-vs-hard estimate would unnecessarily lose a factor L².

The actual maintained uniform affine subset-gap theorem, tensored with untouched spectator unitary factors, gives base squared loss≥δ_r||(I−Π_S)y_0||² if the three target residues on S are all zero, or ≥δ_r||y_0||² if any is nonzero, δ_r=c'_r/(log N)^2 (reduce fixed c'_r if needed). In the latter case (9) yields \(\delta_r(1-2\mathcal L)\le8\mathcal L\), so \(\mathcal L≥\delta_r/(8+2\delta_r)\) for arbitrary unit x_0. This handles nonzero target witness including loss of starting norm, even if the monitored triple begins late in the window. When all three targets on S are zero, (9) gives \(\|(I-\Pi_S)y_0\|^2\le8\mathcal L/\delta_r\). Using (8), the deviation of y_0 from x_{t+1}, and commutation of Π_S with V gives
\[
 \|(I-\Pi_S)x_0\|\le 2\sqrt{L\mathcal L}+\sqrt{\mathcal L}+\sqrt{8\mathcal L/\delta_r}.    \tag{10}
\]
If a witness triple with nonzero target exists for any S, we have already obtained the full lower bound on \(\mathcal L\). Otherwise choose one witness triple (then all three residues zero) for every S, and use (1) and (10):
\[
       \|(I-\Pi_{\mathscr A})x_0\|^2\le C_r(L+\delta_r^{-1})\mathcal L .    \tag{11}
\]
Each witness loss was bounded by the total \(\mathcal L\), so overlaps or arbitrary ordering of different S triples cause no double-counting issue. Equations (7),(11) prove (6) by taking square roots if x_0⊥\(\Pi_{\mathscr A}\). The nonzero witness bound is at least the same scale since \(\delta_r≥1/(L+\delta_r^{-1})\). This proves the claimed full-space variants. A nonzero target at an isolated monitored date outside all witness triples need not yield full direct soft gap (the exact soft invariant monomial can be z); for pure hard factors with F_t=I it still kills the common invariant span exactly at that date. This is the scope distinction needed for sparse affine events.

For pure hard factors z=0,F_t=I every date preserves \(\Pi_{\mathscr A}\) and acts identity or zero there as noted. On the reducing complement multiply (6) over the disjoint windows; all factors between windows are contractions. This gives (4), including the exact invariant term even when nonzero targets occur only outside witness triples. For general finer hard filters F_t, (6) still holds on initial complement of codimension rank \(\Pi_{\mathscr A}\), with no invariant-preserving assumption; thus each window has all but at most R=rank \(\Pi_{\mathscr A}\) singular values≤1−c_r/(L_ν+(log N)^2). For multiple windows use Schatten Hölder with exponents \(p_\nu=G_N(L_\nu+(\log N)^2)\ge1\), so \(\sum_\nu1/p_\nu=1\). Each window's p_ν Schatten power ≤R+D^r exp(−c_r G_N). Multiplying these norms with the intervening factors' operator norm≤1 yields the asserted full nuclear bound, with R not multiplied by an ambient dimension factor. This handles variable window lengths without taking the weakest window's bound across all windows. If R positive, arbitrary finer masks at isolated nonzero targets need not preserve invariant killing; only the nuclear bound is asserted in that case.

## 3. Exact whole-record sign-distinct restriction, asynchronous soft calendars

Choose r disjoint equal-length chronological blocks of d≥aN columns in a single original length-m≤bN trace with free seams b_i≥0, m=rd+sum b_i. The exact raw one-copy chronological path expansion (TRACE1911/1923) folds as the trace on K^⊗r of the d-column transfer with terminal B=\(\mathcal R_\sigma(\otimes_i Q^{b_i})\), where σ is the chronological r-cycle and ||B||=1. Let w_i be the full block offset records. Require all w_i nonzero and mutually inequivalent even under whole-record sign reversal (selection F). As before this excludes the actual full End scalar component. Define q(w,a) as the number of dates t with at least one active subset equation failing; define h(a) as the number of dates with at least one active target residue nonzero. Empty active family contributes zero to either count. The raw polynomial
\[
 H_a(z)=\sum_{\mathbf w\in F} z^{q(\mathbf w,a)}Z_{\rm raw}(\mathbf w)        \tag{12}
\]
uses the actual original signed score including coherently summed seam paths. Its unrefined local multiplier is precisely E_t+z(I−E_t). We prove
\[
 \sup_{|z|\le1/2}|H_a(z)-z^{h(a)}\Lambda_{\mathscr A,N,b}|
                  \le C_r D^r e^{-\gamma_r G_N}.                         \tag{13}
\]
The coefficient Λ is exactly the same atom-matching inclusion-exclusion invariant coefficient as in the simultaneous subset theorem, for this membership partition and terminal seam unitary. Its value does not depend on the staggered schedule nor target array.

Use the finite inclusion-exclusion over all zero-record events and sign equalities, so each fixed intersection imposes an identical per-column orthogonal coordinate filter F_0. Inconsistent sign cycles force zero since N is odd. If the intersection imposes a zero record, its filter requires a singleton zero subset projection at every date. Add this singleton subset to the family for purposes of (10)–(11) (its witness triple may be any three dates within each window, since B_t=F_0E_t is contained in the singleton zero projection even when no such equation was originally active). The refined atoms have a singleton, hence no collective invariant span. Even if this duplicates an original row with nonzero target, containment in its zero projection is still exact and one may use the zero triple for the new singleton in the comparison. The previous witness triples for all other subsets remain valid. Applying (6) for the augmented family gives full window gap.

If a nonzero sign class contains two positions with the same orientation (in particular every consistent class of size≥3), F_0 imposes equality of their offset labels at every date. The earlier exact physical derangement equality mass and Gram theorem gives \(\|F_0\Pi_{\mathscr A}\|^2\le C_r/N\), since the atom invariant space is contained in the full collective derangement invariant space. For any unit starting state in a window, the first soft output x_1 belongs to ran F_0 and has norm≤1. Therefore \(\|\Pi_{\mathscr A}x_0\|=\|\Pi_{\mathscr A}Vx_0\|\le\|\Pi_{\mathscr A}x_1\|+2l_0\le \sqrt{C_r/N}+2\sqrt{\mathcal L}\). If \(\mathcal L≥1/64\) full loss of at least a constant times 1−|z|² already follows. Otherwise for sufficiently large N the last projection norm ≤1/2, giving initial complement squared norm≥3/4. Equation (11) gives full lower bound \(\mathcal L≥c_r/(L+(log N)^2)\) whenever all witness triples are zero, while a nonzero witness already gives full bound. Thus (6) holds on full space for these bad equality filters, even though arbitrary equality refinements need not preserve the atom invariant subspace.

Every remaining good intersection consists of a disjoint matching M of opposite-sign record pairs, with IE sign (−1)^|M|. Each such pair adds a two-slot zero subset monitor active at every date; augment family as \(\mathscr S_M=\mathscr S\cup\{\{i,j\}:\{i,j\}\in M\}\), atoms \(\mathscr A_M\). For every window choose witness triples for original subsets as before and any three consecutive dates for new pair subsets (contained in the matching filter F_M). A duplicate pair row with conflicting desired nonzero original target simply gives B_t=F_M E_t=0 at that date; containment required for any chosen comparison row still holds. All soft factors genuinely reduce \(\Pi_{\mathscr A_M}\), because matching projections and original subset phase projections each act as identity or zero there. Matching filters and V act identity, while the original successful E_t gives identity iff every active target is zero. Thus their full invariant product is exactly \(z^{h(a)}\Pi_{\mathscr A_M}\), including empty active columns and redundant rows. On its reducing complement, multiply (6) on |z|≤1/2 over the disjoint windows for the augmented family; other factors are contractions. This gives exact operator main term plus error exp(−c_rG_N). For bad filters the corresponding full norm bound has no invariant term. Fixed finite IE and trace dimension D^r prove (13), with
\[
 \Lambda_{\mathscr A,N,b}=\sum_{M\ \mathrm{matching}}(-1)^{|M|}\operatorname{Tr}(B\Pi_{\mathscr A_M}).    \tag{14}
\]
No approximate distribution of record labels or independence of failures is used. It is the same exact finite coefficient as the preceding simultaneous theorem: the atom-refined projected derangement range consists of original atom-preserving derangements containing every isolated pair cycle in M (if M crosses atoms it forces singleton and zero range). Finite Gram nuclear approximation O_r(1/N) and matching IE remove every derangement with a two-cycle. The terminal cyclic trace on a normalized physical permutation vector vanishes at O(1/N) unless it commutes with σ. Thus the evaluated leading coefficient is
\[
 \boxed{\Lambda_{\mathscr A,N,b}=
   \sum_{\substack{1\le k<r,\ 2k\not\equiv0\ (\mathrm{mod}\ r)\\
                   \sigma^k(A)=A\ \forall A\in\mathscr A}}
         \prod_{i=1}^r\frac{\operatorname{Tr}U_N^{b_{\sigma^k(i)}-b_i}}{N}
              +O_r(N^{-1}).}                                             \tag{15}
\]
This is the previously independently reviewed explicit seam calculation for atom-preserving derangement rotations; the matching coefficient (14) is identical so no seam assumption is added. In particular |Λ|=O_r(1), exact Λ=0 if original membership partition has any singleton (all augmented partitions retain it), and if no eligible rotations exist the coefficient is O_r(1/N). No positivity of arbitrary free seams is needed.

## 4. Quantitative window schedule, collective Hamming balls and native consequence

For J=\(\lfloor\gamma_r G_N/(4\log2)\rfloor\), (13) and Cauchy's bound on the half disk give
\[
 \sum_{0\le j\le J}|[z^j]H_a(z)-\mathbf1_{j=h(a)}\Lambda_{\mathscr A,N,b}|
 \le 2 C_r D^r\exp[-3\gamma_rG_N/4],                          \tag{16}
\]
using the geometric sum ∑_{j≤J}2^j≤2·2^J. If G_N/log N→∞ this is O(exp(−γ'_rG_N)), uniformly along such schedules. For pure hard transfers (4),(8) the same criterion suffices to make the ambient polynomial error negligible. A useful concrete schedule samples every S with some witness triple in each of Θ(d/L) disjoint windows of length at most L: then G_N≥c d/[L(L+(log N)^2)]. This includes all bounded-L asynchronous schedules at the original log-scale exponent d/(log N)^2, and also growing L with d/[L(L+(log N)^2)log N]→∞ (e.g. L any fixed power of log N at d∼N, or L≤N^{1/2−ε} for fixed ε>0). No effective bound on native gap constants as r grows is claimed. Different windows may choose unrelated subsets, witnesses and targets subject to availability. No assumptions on periods of the schedule are required.

The simultaneous aggregate vector for one *active* date t is the image of the finite map \(h\mapsto(\sum_{i\in S}h_i)_{S\in\mathscr S_t}\). Its cardinality is between N and \(N^{|\mathscr S|}\), since some nonempty row is individually onto. Unmonitored dates have only the empty vector label. Let a be an attainable center (every date in the appropriate finite image); then the set of whole aggregate calendars within J failed dates has at least (N−1)^J choices as soon as J does not exceed the number of active dates, and at most (J+1)d^J \(N^{|\mathscr S|J}\). Every chosen window has at least three active dates, hence active dates≥3(number of windows), while J=O(G_N)≤C(number of windows)/(log N)^2 eventually. Under G_N/log N→∞ this gives aggregate Hamming-ball log cardinality Θ_r(J log N)=Θ_r(G_N log N) on a bounded Heisenberg band, even though the hard monitors for different subsets can have no shared dates. The signed aggregate ball score on the actual sign-distinct nonzero family is nonetheless \(\mathbf1_{h(a)\le J}\Lambda_{\mathscr A,N,b}+O_r(e^{-\gamma'_rG_N})\) by (16); arbitrary bounded weights depending only on the indicated defect count also apply. Incompatible target centers still obey (16), without a claim about their ball cardinality. A singleton atom, or any center whose distance from zero exceeds J, eliminates the entire protected coefficient and gives exponential smallness of this whole ball. A disjoint library of exp(c G_N) such balls avoiding zero remains negligible by triangle over the aggregate ball scores for c sufficiently small. Growing overlapping libraries are not asserted.

For every original compact-band clock m with chosen deterministic covered block layout and schedules with G_N/log N→∞ uniformly, after the prior zero/sign-repeat deletion the extra ball (or a controlled disjoint library) can be removed from the original canonical signed clock sum at cost O_r(1/N) using N^-2 normalization over O(N) clocks. If no rotations survive (15), the coefficient contributes O_r(1/N²), plus the negligible error whose actual stated scale is N^-1 exp(−γ'_rG_N). This is an unmarked native raw marker deletion, not a phase-averaged law substituted for the pin. The availability hypothesis is essential to this proof: arbitrary isolated occurrences of subset monitors without three-date witness triples, no adequate windows, signed general coefficient rows, growing r, unrestricted density of failed dates, and the full dense unmarked canonical/BGS/Sine₂ residual remain open or not covered.

Dependencies: actual TRACE483, exact chronological TRACE1911/1923, maintained uniform affine all-fixed-order logarithmic gap, preceding raw collective/sign-distinct/fuzzy calendar theorems, and sixteenth membership atom gap and exact rotation coefficient (SHA74dc55131fb78f261eac1bc0e82f10d94054a1b74c13669b9f8e27eceab436c8). New direct soft-loss telescope and asynchronous window decomposition are given in full. Finite and Lean checks concern only the constituent elementary inequalities and calendar/atom algebra, not the native semiclassical gap or unrestricted BGS.
