# Actual signed-incidence atoms for overlapping and staggered mixed-sign native monitors

**Registry:** BGS-TRACE-1966. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Extension using the literal mixed-sign single-row logarithmic gap.** We combine that new input with the uniform-in-N exact subset group-word angle and direct asynchronous soft-window comparison. This yields an all-fixed-order deterministic theorem for arbitrary families of overlapping affine rows with coefficients 0, +1, −1, including sign changes across the observed schedule (each witness triple uses one fixed row up to global reversal). The invariant rank is the product of traceless derangement ranks over signed Boolean incidence atoms. Every zero/sign-equality event in the exact raw sign-distinct inclusion-exclusion becomes an additional zero signed row; therefore the full signed IE is now handled by the same general theorem, without a separate same-sign overlap estimate. All results below are exact consequences of the stated native single-row gap, not an independent proof of its semiclassical input or of the unrestricted no-mark pin.

## 1. Signed-row invariant intersection and dimension-free angle

Keep the literal odd-dimensional native \(U_N\), \(\tau=10^{-80}\), physical traceless operator Hilbert space \(\mathcal K\), \(D=N^2-1\), Q=Ad U_N|_K, fixed r tapes, V=Q^⊗r. For a nonzero signed row \(\varepsilon\in\{-1,0,1\}^r\), put \(S_{\varepsilon,+}=\{i:\varepsilon_i=1\}\) and \(S_{\varepsilon,-}=\{i:\varepsilon_i=-1\}\). Empty sign groups are omitted, with trivial identity projection. Let Π_S be collective Ad U(N) invariant projection on S factors and identity outside S, and define
\[
 \Pi_\varepsilon=\Pi_{S_{\varepsilon,+}}\Pi_{S_{\varepsilon,-}},\qquad
 R_{\varepsilon,a}=\sum_{\sum_i\varepsilon_i h_i=a\bmod N}\bigotimes_iP_{h_i}.       \tag{1}
\]
The two factor projections commute because their sign subsets are disjoint. R is the actual physical signed-hop affine coordinate projection, with zeros in row leaving spectators free. Replacing ε by −ε and a by −a preserves R exactly, and preserves Π_ε; we may canonically identify such global reversals and relabel targets accordingly. This does not treat arbitrary sign rearrangements within one witness triple as the same row.

The new actual **mixed-sign single-row** theorem gives for fixed row support, arbitrary three affine residues, uniform log norm gap for \(R_{\varepsilon,a_2} V R_{\varepsilon,a_1} V R_{\varepsilon,a_0}\) on the complement of Π_ε, and full norm gap if one target residue is nonzero. Its invariant product is fixed when all residues zero. On the full operator space these are the two sign-class collective permutation spans; restricting to K gives their projected derangement spans. Tensoring that theorem with untouched spectator unitary powers gives exactly the stated gap on K^⊗r, including arbitrary entangled vectors. In particular with constants uniform over finitely many signed rows at fixed r, if x∈ran R_{ε,a_0}, base two-step squared loss is at least
\[
 \begin{aligned}
 &\delta_r\|(I-\Pi_\varepsilon)x\|^2\quad\text{when all three targets zero},\\
 &\delta_r\|x\|^2\quad\text{when some nonzero},\quad \delta_r=c_r/(\log N)^2.
\end{aligned}
\tag{2}
\]
For zero targets use the reducing property of Π_ε and the unitary spectator action on its range. This theorem is the sole new analytic input beyond prior overlapping and asynchronous reductions.

Let \(\mathscr R\subset\{-1,0,1\}^r\setminus\{0\}\) be any fixed finite row family, whose supports cover all marked tapes. Let \(\mathscr S\) be the family of all nonempty positive and negative sign support subsets of these rows, duplicates removed. It covers [r]. Its Boolean membership atoms \(\mathscr A\) are exactly equivalence classes of tape i,j with \(\varepsilon_i=\varepsilon_j\) for every ε∈\(\mathscr R\). This equality is unchanged by choosing canonical global reversal of any row. Let \(\Pi_{\mathscr A}\) be the product of collective invariant projectors on disjoint atoms. Since ran Π_ε is contained in each of its nonempty sign-subset invariant spaces, for all x
\[
 \max_{S\in\mathscr S}\|(I-\Pi_S)x\|
       \le \max_{\varepsilon\in\mathscr R}\|(I-\Pi_\varepsilon)x\|.        \tag{3}
\]
The independently established uniform exact subset-angle theorem then gives
\[
 \boxed{\|(I-\Pi_{\mathscr A})x\|\le C_r\max_{\varepsilon\in\mathscr R}\|(I-\Pi_\varepsilon)x\|,\qquad
 \operatorname{rank}\Pi_{\mathscr A}=\prod_{A\in\mathscr A}!|A|.}          \tag{4}
\]
The constants are independent of N, row geometry and residues at fixed r. For clarity the earlier angle is dimension-free because the commutator of uniform Ad unitary actions on S,T is the same on S∩T only, every U(N) unitary modulo scalar phase is one commutator (diagonalize determinant-one and realize cyclic diagonal ratios), and set differences give bounded words. Recursion over the finitely many subsets generates each atom group with word length bounded independently of N; Haar averaging of the unitary movement bound yields the angle. No new signed classical Lie-group intersection or high-N angle assumption is needed here. Conversely \(\Pi_{\mathscr A}\) invariant vectors are invariant on every sign group (union of atoms); hence (4) identifies the exact common invariant space of all row projections Π_ε, not just an upper bound on rank. In particular a singleton atom gives zero invariant space, and one row with either nonempty sign class a singleton also forces that conclusion. Every R_{ε,a} and V reduces \(\Pi_{\mathscr A}\); on its range R acts identity iff a=0, otherwise kills, V acts identity. Its rank is zero if any atom singleton, and its range is exactly the projected full derangements whose cycles remain inside atoms.

## 2. Simultaneous rows and asynchronous window norm gap

At each date t let \(\mathscr R_t\subseteq\mathscr R\) be the active row family, possibly empty, and a_{ε,t} its arbitrary desired residues. The exact commuting success projection is
\[
 E_t=\prod_{\varepsilon\in\mathscr R_t}R_{\varepsilon,a_{\varepsilon,t}},      \tag{5}
\]
with empty product identity; inconsistent equations may make E_t zero. For simultaneous schedules with all rows active at three consecutive dates, the nested two-step loss proof gives a gap on \(\Pi_{\mathscr A}\) complement: for any x∈ran E_0, total squared loss L of E_2 V E_1 V E_0 dominates at least one third of each base row squared loss, by comparison to its three larger R projections. Thus if any target nonzero then L≥δ_r||x||²/3, and if all zero then by (2),(4), \(L\ge\delta_r\|(I-\Pi_{\mathscr A})x\|^2/(3C_r^2)\). Taking square roots gives uniform log norm gap off the atom invariant space, full for any nonzero target or singleton atom. Further orthogonal refinements of each E_t preserve this squared-loss comparison for their true starting vectors. This needs no independence, rank, or invertibility of the signed row congruences, even over composite N.

More generally choose any disjoint windows I_ν of lengths L_ν≥3 within a block d, such that in every window every row ε has at least one witness triple of consecutive dates at which that same row is active (after canonical global reversal). Different row triples may occur at unrelated dates, overlap or not. Outside these requirements arbitrary omitted dates, additional monitors, independent residue choices or time sign changes are allowed; different signed rows are distinct identities in the family. Put
\[
                 G_N=\sum_\nu\frac{1}{L_\nu+(\log N)^2}.                  \tag{6}
\]
We claim the full pure hard product equals
\[
 E_{d-1}V\cdots E_0V=\mathbf1_{a=0}\Pi_{\mathscr A}+O_{\rm op}(e^{-c_rG_N}),     \tag{7}
\]
where a=0 means every actual active target residue is zero. Arbitrary finer local orthogonal coordinate filters refining E_t, without invariance assumption, give complete nuclear norm ≤rank \(\Pi_{\mathscr A}\) + D^r e^{-c_rG_N}. In particular singleton atom full norm exp(−c_r G_N) extends to these finer filters. The simultaneous calendar theorem is the special case all rows monitored at all dates and disjoint windows of length three; a bounded staggered schedule has the same exp(−c d/log²N) scale when d~N.

Here are the precise hypotheses check for the direct complex soft-window comparison, so the extension does not inadvertently assume simultaneous rows. Let F_t be commuting orthogonal coordinate filters, B_t=F_t E_t, T_t(z)=(B_t+z(F_t−B_t))V with |z|≤1. For a unit start x write x_{j+1}=T_j x_j, \(l_j=\|(I-B_j)Vx_j\|\), \(\mathcal L=\sum l_j^2\) in one L-window. Orthogonal decomposition gives total actual squared loss between (1−|z|²)\(\mathcal L\) and \(\mathcal L\), and deviation from the unprojected path ≤2√(L\(\mathcal L\)). Fix one witness triple t,t+1,t+2 for ε. At those dates B_j≤R_{ε,a_{ε,j}}. Project y_0=R_{ε,a_{ε,t}}x_{t+1}, deviation ≤l_t, and form y_1=R_{ε,a_{ε,t+1}}V y_0. Exactly as in the direct asynchronous proof the next two base discarded norms are bounded by l_t+l_{t+1} and l_t+2l_{t+1}+l_{t+2}; their squared sum ≤8\(\mathcal L\). The starting y_0 has squared norm≥1−2\(\mathcal L\), so a nonzero witness target and (2) give \(\mathcal L≥\delta_r/(8+2\delta_r)\) even without a norm-reset assumption. Otherwise (2) bounds dist(y_0,Π_ε)≤√(8\(\mathcal L\)/δ_r), and Π_ε commutes with V (including all untouched spectra). Transferring via x_{t+1} back to initial x gives dist(x,Π_ε)≤2√(L\(\mathcal L\))+√\(\mathcal L\)+√(8\(\mathcal L\)/δ_r). Taking max over rows and applying (4) yields
\[
       \|(I-\Pi_{\mathscr A})x\|^2\le C_r(L+(\log N)^2)\mathcal L              \tag{8}
\]
when all chosen witnesses have zero targets. Every witness loss was bounded by the same total window loss; overlapping witness triples do not require disjointness. Thus the soft window norm on initial atom-complement vectors is ≤1−c_r(1−|z|²)/(L+(log N)^2), full if a nonzero witness or singleton atom occurs. This applies to arbitrary F_t commuting with E_t, even if they do not reduce \(\Pi_{\mathscr A}\); a pure isolated nonzero target kills the invariant only where it is reducing. For F_t=I and hard z=0 all factors reduce \(\Pi_{\mathscr A}\), with actual invariant product given in (7). Multiplying norms on the complement across disjoint windows, with all other dates contractions, proves (7). For arbitrary finer hard filters the same initial-codimension minmax and variable Schatten exponents p_ν=G_N(L_ν+(log N)^2) (sum reciprocals one) prove the asserted nuclear budget. If no windows are chosen only the trivial norm/nuclear bounds are claimed. These are precisely the prior asynchronous estimates, now with (2) and (4) in place of their unsigned counterparts, with full loss scale and unchanged no L² soft penalty.

## 3. Unified exact whole-record sign-distinct IE by augmented signed rows

Choose r disjoint equal-length chronological blocks of d≥aN columns in one original trace clock m=rd+sum b_i≤bN with deterministic free seams b_i≥0. Write full original offset records w_i. The chronological folding identity (TRACE1911/1923) is the exact one-copy marked trace on K^⊗r with terminal unitary B=\(\mathcal R_\sigma(\otimes_i Q^{b_i})\), σ its chronological r-cycle orientation. The literal full End scalar term is a separate 0 or1 contribution to pure hard totals; requiring all records nonzero excludes it, as below. Define q(w,a) as the number of dates with at least one active row failing (empty active family contributes zero), h(a) as the number of dates with at least one nonzero active target, and F the actual selection of all w_i nonzero and mutually inequivalent even modulo whole-record sign reversal. With all seam paths coherently free, the exact selected raw polynomial is
\[
         H_a(z)=\sum_{\mathbf w\in F}z^{q(\mathbf w,a)}Z_{\rm raw}(\mathbf w).      \tag{9}
\]
We prove, uniformly, for the same G_N,
\[
       \sup_{|z|\le1/2}|H_a(z)-z^{h(a)}\Lambda_{\mathscr A,N,b}|
                  \le C_r D^r e^{-\gamma_rG_N}.                             \tag{10}
\]
The coefficient Λ has the same exact atom-matching description as before; importantly *all signed class types* may now be treated by augmenting rows, rather than a separate bad-equality geometric argument.

Expand the exact finite inclusion-exclusion over zero events w_i=0 and signed equalities w_i=η w_j, η=±1 for i<j. A fixed intersection imposes precisely a collection of new zero signed rows, active at every date:
\[
          w_i=0\quad\leftrightarrow\quad e_i\cdot w=0,
       \qquad w_i=\eta w_j\quad\leftrightarrow\quad(e_i-\eta e_j)\cdot w=0.       \tag{11}
\]
Here e_i denotes the i-th standard row, and equations are componentwise through all columns. These are legitimate signed rows of coefficients {0,±1}. Let \(\mathscr R'\) be the original family augmented by these new rows; its signed incidence atoms refine \(\mathscr A\) to \(\mathscr A'\), and F' the corresponding product of new zero projections. Duplicate row identities with incompatible desired original residues merely make some hard B_t=F'E_t zero; after global reversal, zero newly imposed rows always remain zero. For every window choose witness triples for all original rows (the hard comparison projection containment still holds even at conflicting dates), and any three consecutive dates there for new rows, since their zero constraints restrict B_t at every date. A row already present may use either existing witness or its new zero witness; they need not agree if the hard filter is zero. The soft factor for this IE intersection is exactly F'(E_t+z(I−E_t))V. All of these factors reduce the refined atom invariant space; on it F',V identity and E_t either identity or zero according as all **original active** targets are zero or not. Thus its invariant chronological factor is exactly z^h(a) \(\Pi_{\mathscr A'}\), irrespective of any duplicate conflicts. Off that space the window estimate §2 with the augmented row family yields uniform exp(−c_rG_N) on the half disk. This proves an exact per-intersection soft invariant expansion (including all bad patterns), without substituting independent record draws or assuming the original invariant space survives the added projections.

If a zero-record event occurs, its new row has a singleton sign group, forcing a singleton atom and hence zero invariant. If any η=+1 equality event occurs, its row has separately the singleton positive and singleton negative groups; again there is no refined invariant. If every equality event is opposite (η=−1) and there is no zero event, all new rows are the positive pair supports {i,j}. If two such events share a vertex, the two distinct pair supports intersect in precisely that singleton vertex, so the refined incidence partition includes a singleton. This includes inconsistent all-opposite odd cycles without requiring a separate analysis. Thus the only nonzero possible IE invariant term arises from a disjoint matching M of opposite events; its IE sign is (−1)^|M|, including empty matching. Some such matchings can still have zero invariant if further refinement creates a singleton. Therefore exact IE summing all invariant terms and taking the trace proves (10) with
\[
           \Lambda_{\mathscr A,N,b}=\sum_{M\ \mathrm{matching}}(-1)^{|M|}
                                   \operatorname{Tr}(B\Pi_{\mathscr A_M}),       \tag{12}
\]
where \(\mathscr A_M\) is the signed incidence partition of the augmented family using each pair as an additional positive row. This is the identical atom-partition matching formula as for unsigned subsets. A pair crossing two original **signed** atoms splits out singleton each; if contained within one atom it splits it into that pair and remainder, so the exact projected invariant span consists of those original atom-preserving derangements whose isolated two-cycles contain all M. These statements follow simply from additional membership bits and the permutation factorization. The Gram nuclear approximation to these finitely many projected derangement subsets gives \(O_r(N^{-1})\) error uniform over all row families and seams; summing the matching IE retains only derangements with no 2-cycles. No exact orthogonality or commuting projection IE is presumed.

The exact seam overlap calculation already proved for these atom-matching projections consequently yields
\[
 \boxed{\Lambda_{\mathscr A,N,b}=
   \sum_{\substack{1\le k<r,\ 2k\not\equiv0\ (\mathrm{mod}\ r)\\
                   \varepsilon_{\sigma^k(i)}=\varepsilon_i\ \forall i,\varepsilon\in\mathscr R}}
           \prod_{i=1}^r\frac{\operatorname{Tr}U_N^{b_{\sigma^k(i)}-b_i}}{N}
               +O_r(N^{-1}).}                                               \tag{13}
\]
Indeed only permutations commuting with full chronological cycle σ can have O(1) boundary overlap; all others cost O(1/N) by one-body tensor-cycle trace. Among rotations, preserving signed atoms is exactly preserving all signed incidence rows, and k=0 and the even half-turn are removed by fixed-point and transposition restrictions respectively. This formula includes arbitrary seams without positivity assumptions. |Λ|=O_r(1), exact Λ=0 if original signed atom partition has any singleton (all augmented partitions retain it), and O_r(1/N) if there is no eligible rotation. With zero/equal seams it equals the number of eligible signed-incidence-preserving rotations plus O_r(1/N). No extra same-sign Gram estimate is needed to eliminate bad classes: it follows from the uniform signed row gap and refined singleton atom geometry.

## 4. Whole raw signed calendar Hamming-ball deletion, and scope

For J=\(\lfloor\gamma_rG_N/(4\log2)\rfloor\), the circle |z|=1/2 and (10) give
\[
 \sum_{0\le j\le J}|[z^j]H_a(z)-\mathbf1_{j=h(a)}\Lambda_{\mathscr A,N,b}|
                     \le 2C_rD^r e^{-3\gamma_r G_N/4}.                      \tag{14}
\]
Thus when G_N/log N→∞ the complete signed Hamming-ball score is \(\mathbf1_{h(a)\le J}\Lambda\) plus O(exp(−γ'_rG_N)), without entropy cost for the detailed actual aggregate calendars and with arbitrary bounded weights depending only on the indicated defect counts. If there is a singleton signed atom, all such balls are exponentially negligible even if they contain zero. If the center avoids zero by distance >J, also exponentially negligible. Under a simultaneous or bounded-length staggered Heisenberg schedule G_N∼d/log² N up to fixed constants, and a staggered schedule of Θ(d/L) windows of lengths≤L gives G_N≥c d/[L(L+log²N)], as before. Under G_N/log N→∞ these are actual raw small scores.

At each active date the possible vector of signed row sums is a finite image of (Z/N)^r. It has at least N elements since any nonzero row with coefficient ±1 is individually onto, and at most \(N^{|\mathscr R|}\). For an attainable center the aggregate Hamming-ball cardinality logarithm is Θ_r(G_N log N) (at least (N−1)^J detailed aggregates by changing J active dates, possible because each chosen window has ≥3 active dates and J≤C(number windows)/log²N, and at most (J+1)d^J \(N^{|\mathscr R|J}\)). Uniform exp-small estimates therefore cover enormous genuinely signed-overlap aggregate libraries. Incompatible target centers still obey (14) with no size claim. Counts are of aggregate arrays, not underlying physical coordinate paths; the score sums those original raw signed paths exactly. No sign/phase randomness was introduced.

As before, for every original compact-band clock choose such a deterministic layout, row family and schedule, with G_N/log N→∞ uniformly. After the preceding zero/sign-repeat raw deletion, the designated whole signed-overlap Hamming ball may be deleted from the true original canonical N^-2 clock sum at cost O_r(1/N), or O_r(1/N²) for the invariant contribution if (13) has no eligible rotation, plus the corresponding exp-small error. A disjoint library of exp(c G_N) such balls avoiding zero is negligible by triangle over aggregate scores with c small; growing overlapping libraries, arbitrary different overlapping chronological layouts and all dense records remain out of scope. Equation (7) and the hard nuclear bound also allow arbitrary additional local coordinate refinements without sign-distinctness. For rows with coefficients other than 0,±1, any local orthogonal subprojection of the present constraints retains the hard rank budget, but a general such row is not asserted equivalent to this signed-incidence gap. The present theorem is fixed-order, uses homogeneous witness triples per row identity (or global reversal), and makes no assertion for isolated arbitrary sign changes with no adequate witnesses. Full BGS/Sine₂ and the pinned canonical scalar remain open.

Dependencies: actual uniform mixed-sign affine single-row gap and sign-class permutation invariants, Handoff source [native uniform mixed sign affine collective calendar gap](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_uniform_mixed_sign_affine_collective_calendar_gap.md) SHA 81ec9328c25d1d5b4c10e190733b609a4aee9e9e7d6d8eeb2cdcaad1501b9b92 (logical input); sixteenth overlapping subset atom gap exact source SHA74dc55131fb78f261eac1bc0e82f10d94054a1b74c13669b9f8e27eceab436c8, seventeenth direct asynchronous subset window theorem SHA28ff03d6650b7e1e68c916a0cdc067f5eb4afdbe7475842273f8f2eaa9b899de. Exact TRACE1911/1923 chronological identity and preceding projected derangement Gram & seam boundary algebra. New argument is the signed support angle (3) and uniform IE through augmented signed rows (11); finite tests/Lean kernels verify those constituent identities and incidence combinatorics, not the native semiclassical gap or unrestricted BGS.
