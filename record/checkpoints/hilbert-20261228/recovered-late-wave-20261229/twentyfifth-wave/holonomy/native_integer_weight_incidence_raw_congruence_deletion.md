# Actual arbitrary integer-weight incidence atoms and staggered raw congruence-calendar deletion

**Native weighted raw theorem.** Retain the literal odd-dimensional native map and the exact full-mod-N physical offset records, not an auxiliary reduced-path or phase-randomized trace. The independently reviewed arbitrary fixed integer-weight polynomial arithmetic affine gap gives a uniform raw signed deletion theorem for every fixed covering family of integer-weight rows, variable moduli and targets, and staggered witness triples. Its atom invariant depends on **equal exact integer coefficients in every row**, including zero; the exact zero/sign-repeat inclusion-exclusion still takes place in the original full residue ring. We also obtain exact nonunit weighted congruence ranks on the actual *traceless* coordinate tensor factors and the exact number of original full-residue calendars aggregated by one congruence condition. In particular a designated arithmetic Hamming ball can sum exponentially many **actual full-residue weighted total calendars** coherently at bounded or negligible raw signed score. No unrestricted no-mark trace conclusion follows.

## 1. Exact weighted projections, ranks and images over composite moduli

Write \(\mathcal K=\{X\in\operatorname{End}(\mathbb C^N):\operatorname{Tr}X=0\}\) with normalized HS inner product, \(D=N^2-1\), \(Q=\operatorname{Ad} U_N|_{\mathcal K}\), and \(V=Q^{\otimes r}\) for fixed r. The original one-tape hop projections \(P_b\) have exact full residue b mod N: they are the spectral projections of the primitive observation adjoint \(\operatorname{Ad} Z\) restricted to \(\mathcal K\), and \(\sum_bP_b=I\). In the coordinate basis diagonalizing the primitive Z, its adjoint on all matrices has each residue of multiplicity N, since matrix units have eigencharacters given by a difference of two phase labels. Removing scalar identity only removes one dimension from b=0. Thus
\[
                    \operatorname{rank}P_b=N-\mathbf1_{b=0}.       \tag{1}
\]
Take a fixed finite covering family \(\mathscr R\subset\mathbb Z^r\setminus\{0\}\) of rows a=(a_i), meaning each tape i has a_i≠0 for at least one row; all integer entries independent of N, possibly zero. Global reversal a↦−a merely negates the residue. For any one row a, divisor h|N with h≤N^β (fixed 0<β<1), K=N/h, target c mod K, the physical congruence projector is exactly
\[
     R_{a,c}^{[h]}=\sum_{\sum_i a_i b_i\equiv c\ (\bmod K)}\bigotimes_iP_{b_i},\qquad
                                     b_i\in\mathbb Z/N.          \tag{2}
\]
All such projectors, including different moduli, commute. For each subfamily J of tape indices, including empty J, set \(g_{K,J}=\gcd(K,(a_i)_{i\in J})\), using gcd(K, empty list or all zeros)=K. The homomorphism from \((\mathbb Z/N)^J\) to \(\mathbb Z/K\) given by the indicated weighted sum has image \(g_{K,J}(\mathbb Z/K)\) and all nonempty fibers of size \(g_{K,J}N^{|J|}/K\). This follows by reduction modulo K and ordinary integer Bezout; no inverse of a weight or h modulo N is used. It is valid also for the trivial map, when only c=0 is in its image.

**Exact traceless rank.** Expanding the product of multiplicities (1) in the definition (2) gives the finite inclusion-exclusion identity
\[
 \boxed{\operatorname{rank} R_{a,c}^{[h]}=
   \frac1K\sum_{F\subseteq[r]}(-1)^{|F|}g_{K,[r]\setminus F}
                         N^{2(r-|F|)}\mathbf1_{g_{K,[r]\setminus F}\mid c}.}\tag{3}
\]
Indeed each positive N factor from (1) for i∉F contributes N, and each indicator factor for i∈F sets that original full residue b_i=0 mod N. The remaining free labels have the fiber count above. This is the rank on the exact native **traceless** tensor space, not the full N^{2r}/K times a gcd factor. It automatically leaves a zero-weight tape's multiplicity D as a free factor. A target outside the image of the full row has zero rank; since all rank(P_b)>0 for N≥3, every target in that image corresponds to a nonempty projector. The independent single-row gap also recognizes such empty projections as zero operators. With an arbitrary spectator carrying D_B^h and exact spectral projectors E_b, one can sum (3) with target c−b weighted by dim E_b; zero-weight actual tapes are simply the unconstrained spectator with D_B=I and V_B=Q on those tapes.

**Simultaneous exact rank.** More generally at a date with active rows indexed by \(\rho\), possibly distinct divisors \(h_\rho\), moduli \(K_\rho=N/h_\rho\), let \(E=\prod_\rho R_{a^{(\rho)},c_\rho}^{[h_\rho]}\). For J⊆[r] define the exact finite homomorphism
\[
 \varphi_J:(\mathbb Z/N)^J\longrightarrow\prod_\rho\mathbb Z/K_\rho,
         \quad (b_i)\mapsto(\sum_{i\in J}a^{(\rho)}_i b_i\bmod K_\rho)_\rho,
       \qquad I_J=\operatorname{im}\varphi_J .                   \tag{4}
\]
Then the same inclusion-exclusion gives
\[
       \operatorname{rank}E=\sum_{F\subseteq[r]}(-1)^{|F|}
          \frac{N^{2(r-|F|)}}{|I_{[r]\setminus F}|}
                    \mathbf1_{(c_\rho)_\rho\in I_{[r]\setminus F}} .\tag{5}
\]
The trivial image has order one. No independent-row or field-rank assumption is used; incompatible targets are detected exactly. If desired the image order can be computed as the finite quotient of integer lattices \((A_J\mathbb Z^J+\mathcal L)/\mathcal L\) with \(\mathcal L=\bigoplus_\rho K_\rho\mathbb Z\) and integer matrix A_J of the indicated row coefficients: K_\rho|N so this is the same image, including nonunits and duplicated rows. Equivalently its order is \(\prod_\rho K_\rho/[\mathbb Z^{\#\rho}:A_J\mathbb Z^J+\mathcal L]\). Thus (3)–(5) are exact composite modular rank formulas, not asymptotic estimates.

## 2. Exact integer-incidence atoms and the uniform staggered transfer

For one row a and each nonzero weight value w represented in it, put \(S_{a,w}=\{i:a_i=w\}\). The new fixed-weight subgroup theorem (`native_arbitrary_integer_weight_polynomial_affine_gap_harmonic_kernel_isolation.md`, final SHA1772c554…) restricted to the traceless tapes gives the precise invariant projector
\[
             \Pi_a=\prod_{w\ne0:S_{a,w}\ne\varnothing}\Pi_{S_{a,w}},\tag{6}
\]
where \(\Pi_S\) is the collective \(\operatorname{Ad} U(N)\) invariant projection on S factors and identity on the others. The factors in (6) commute because the weight sets of a single row are disjoint. The zero-weight factors are not included; their exact action is the unconstrained spectator. On the invariant span the actual weighted observation is fixed for **every** full original modulation power (not merely h multiples), so every modulus in (2) reduces this span and acts as identity if c=0 in its own ring and zero otherwise. The complement reduces Q^⊗r and all weighted row projections. For a fixed row a and single fixed modulus K within a witness triple, its two-edge squared loss is at least \(\delta\|(I-\Pi_a)x\|^2\) on its initial projection vectors when all three targets zero, and at least \(\delta\|x\|^2\) when any target nonzero, with \(\delta=c_{\mathscr R,r,\beta}/\log^2 N\). Indeed this is the norm gap of the weighted theorem on the complement, squared and with smaller constant, and the invariant part's exact zero/identity behavior. The exact equality of the invariant group in traceless factors follows from restricting the full weight-permutation commutant. The finitely many weights and rows permit this uniform constant. No heterogeneous triple modulus or within-triple changing weight is asserted.

Define the **integer-incidence atoms** \(\mathscr A\) by
\[
          i\sim j\quad\Longleftrightarrow\quad a_i=a_j
                      \text{ as integers for every }a\in\mathscr R .       \tag{7}
\]
This is the incidence partition of all nonempty nonzero-level sets \(S_{a,w}\); equality of every such membership bit is equivalent to equality of exact row coefficients, including zeros. In particular unequal weights that happen to be congruent mod some K do not define additional invariants; the theorem is asymptotic for fixed weights and polynomially growing K. The covering assumption ensures each atom is contained in at least one of the collective subsets. Let \(\Pi_{\mathscr A}=\prod_{A\in\mathscr A}\Pi_A\). Then
\[
     \bigcap_{a\in\mathscr R}\operatorname{ran}\Pi_a=\operatorname{ran}\Pi_{\mathscr A},\qquad
     \|(I-\Pi_{\mathscr A})x\|\le C_r\max_a\|(I-\Pi_a)x\|,\qquad
     \operatorname{rank}\Pi_{\mathscr A}=\prod_{A\in\mathscr A}!|A| .       \tag{8}
\]
Here !s is the derangement number, !0=1,!1=0. For clarity the dimension-free angle is the previous exact subset group-word proof, and can be verified without using the arithmetic moduli. Work with SU(N) acting by adjoint (same representation as U(N) modulo scalar). Every SU(N) matrix is a single commutator: diagonalize it; its diagonal eigenvalues product one are successive ratios of diagonal phases, giving a commutator of a diagonal and a cyclic shift (adjust determinants by harmless scalars and conjugate back). Thus for any subsets S,T the collective unitary on S∩T can be implemented by the commutator of two collective unitaries supported on S,T, since other coordinates cancel exactly. The group on S\T is generated by multiplying the collective operation on S with its inverse on S∩T. Iterating intersections/differences over the finitely many membership bits identifies every atom starting from a subset containing it. The length of these group words is bounded in r alone (there are at most 2^r distinct subsets, independent of weights and N). If \(\eta=\max_a\|(I-\Pi_a)x\|\), each original collective subset unitary moves x by at most 2η because it fixes \(\Pi_ax\). The bounded words then move x by at most C_r η for any product of collective unitaries on the disjoint atoms. Haar averaging that product gives the distance bound in (8) and the equality of invariant intersections. Conversely every atom-invariant vector is invariant under each row weight subset (a union of atoms), so belongs to each \(\Pi_a\). For N≥r, the exact collective permutation invariant dimension on s full matrix factors is s!; split each matrix factor into scalar/traceless invariant summands, so the traceless invariant dimension d_s satisfies \(s!=\sum_{j=0}^s\binom sj d_j\). Binomial inversion gives d_s=!s, as in the maintained projected-permutation theorem. This proves the rank formula in (8). All row projections and V reduce \(\Pi_{\mathscr A}\), with their exact identity/zero action on it determined by the row's own target.

At each date t let a finite active subset of weighted row constraints be prescribed; allow multiple constraints having the same row identity with different moduli/targets. Each individual modulus is of the form K=N/h with h≤N^β, actual labels remain full mod N. Let E_t be their product (empty product I). In each disjoint witness window I_ν of consecutive dates length L_ν≥3 assume every row a∈R has at least one triple of consecutive active dates where that row (up to global reversal with target negated) and a single modulus K are the same. Different witnesses may overlap, and each row may use different moduli across windows; other constraints on any date need not share moduli. Let
\[
                   G_N=\sum_\nu\frac1{L_\nu+(\log N)^2}.         \tag{9}
\]
Then exactly as the previous signed-incidence asynchronous comparison,
\[
       E_{d-1}V\cdots E_0V=\mathbf1_{c=0}\Pi_{\mathscr A}
                                  +O_{op}(e^{-c_rG_N}),             \tag{10}
\]
where c=0 means *all* actual active success targets zero modulo their respective rings, including dates outside windows. Any additional commuting orthogonal coordinate filters refining E_t, not necessarily preserving the original atom space, give nuclear norm ≤rankΠ_A+D^r exp(−c_rG_N), by the same minmax and variable Schatten estimate. Constants can depend on fixed row list and β. If a target is outside its image, E_t=0; the hard product is zero and its invariant factor vanishes, consistent with (10).

We detail the soft-window comparison to fix the compatibility with varying moduli. For commuting coordinate filter F_t put B_t=F_tE_t and form \(T_t(z)=(B_t+z(F_t-B_t))V\), |z|≤1/2. For unit initial state in one L-window x and x_{t+1}=T_t(z)x_t, let \(l_t=\|(I-B_t)Vx_t\|\) and \(\mathcal L=\sum l_t^2\). Actual squared norm loss is between (1−|z|²)\(\mathcal L\) and \(\mathcal L\), and total deviation from the unprojected path is ≤2√(L\mathcal L), by orthogonal decomposition and telescope. At any witness triple for a single fixed a,K, its three base row projections R_t,R_{t+1},R_{t+2} contain B_t,B_{t+1},B_{t+2}, respectively. Let y0=R_t x_{t+1}; then ||y0−x_{t+1}||≤l_t and ||y0||²≥1−2\mathcal L. The next two discarded base-row norms are bounded by \(l_t+l_{t+1}\) and \(l_t+2l_{t+1}+l_{t+2}\): compare y1=R_{t+1}V y0 to x_{t+2}; B≤R gives the latter factor difference ≤2l_{t+1}. Their squared sum ≤8\mathcal L. A nonzero target in that witness gives \(\mathcal L\ge\delta/(8+2\delta)\). Otherwise bound dist(y0,Π_a)≤√(8\mathcal L/δ), transfer back to x by the same unprojected V telescope (V commutes with Π_a). Taking maximum over the fixed rows and applying (8) shows \(\|(I-\Pi_{\mathscr A})x\|^2\le C_r(L+\log^2N)\mathcal L\) if all chosen witness targets zero. Therefore on the initial atom complement the window norm ≤1−c(1−|z|²)/(L+log²N), and the full window has this norm bound if there is nonzero witness or singleton atom. This argument uses each row's own homogeneous witness triple and its modulus-independent invariant; other moduli, incompatible residues and overlapping windows' row witnesses cause no issue. All disjoint windows multiply contraction on a reducing complement, or in the general nonreducing-filter case use that at most rankΠ_A singular values per window exceed the bound and generalized Schatten Hölder with exponents \(p_\nu=G_N(L_\nu+\log^2N)\), \(\sum p_\nu^{-1}=1\). This proves (10) and the nuclear refinement claim. If no windows are chosen, G_N=0 and only the corresponding trivial operator and nuclear bounds are claimed. It is precisely a uniform row-gap and incidence-angle argument, not an assumption of independent modular rows.

## 3. Exact full-mod-N sign/zero inclusion-exclusion and seam readout

Take the exact chronological folding of TRACE1911/1923: from a single original length-m raw trace take r disjoint equal-length chronological blocks of d≥a_0N columns, fixed free seams b_i≥0, m=rd+Σ b_i≤b_0N on a fixed positive Heisenberg band. The original full offset records \(w_i\in(\mathbb Z/N)^d\) are restricted to be nonzero and pairwise distinct even modulo whole-record sign reversal. Call this exact event F (hence full scalar histories excluded). The terminal unitary in the physical traceless tensor trace is \(B=\mathcal R_\sigma(\otimes_i Q^{b_i})\), σ its chronological r-cycle orientation. For the weighted congruence layout in §2 let q(w,c) be the number of dates with at least one failure of an original active weighted congruence in its own residue ring; let h(c) be the number of dates with at least one nonzero original active target. Use the actual raw polynomial
\[
 H_c(z)=\sum_{\mathbf w\in F}z^{q(\mathbf w,c)} Z_{raw}(\mathbf w),              \tag{11}
\]
where weights are the exact original path and seam amplitudes, summed coherently over all full residue histories. Then
\[
 \boxed{\sup_{|z|\le1/2}|H_c(z)-z^{h(c)}\Lambda_{\mathscr A,N,b}|
                  \le C_r D^r e^{-\gamma_rG_N}.}                  \tag{12}
\]
The invariant term uses exactly the integer-incidence atoms, independent of arithmetic moduli.

**Exact full-residue IE.** Expand the indicator of F by ordinary finite inclusion-exclusion of the exact bad whole-record events \(w_i=0\) mod N and \(w_i=\eta w_j\) mod N componentwise through all columns (η=±1). Every intersection is the projection F' formed by adding rows e_i and e_i−η e_j at **full modulus N** (h=1), target zero at every date. These are allowable weighted integer rows, with their own exact zero witnesses in every window. Retain every original weighted row and its original fixed-modulus witnesses. The added rows may duplicate exact signed support or be proportional to an original row of a different polynomial modulus; one need not merge the constraints: all are commuting coordinate projections. An incompatible target or a conflicting full-mod-N zero condition merely makes B_t=F'E_t zero at the date. Their exact refined atom partition \(\mathscr A'\) is determined by all original coefficient equalities and added integer coefficients, not equality modulo any coarser ring. The soft factor for this IE intersection is exactly \(F'(E_t+z(I-E_t))V\). On \(\Pi_{\mathscr A'}\), F' and V act as identity, and E_t either identity if all its original active targets zero mod their stated rings, or zero otherwise. Consequently the invariant chronological product is **exactly** \(z^{h(c)}\Pi_{\mathscr A'}\) regardless of duplicate/conflicting constraints. This is why impossible targets outside their weighted image are harmless, and why added full-zero rows do not add to h(c). Every factor reduces this refined atom space; off it the homogeneous-witness soft comparison above gives exp(−cG_N) on the half disk. Taking the trace with B costs at most D^r, and the number of IE terms is fixed in r.

If a zero-record event occurs, an added singleton row e_i forces the singleton atom {i}; if a same-sign equality w_i=w_j occurs, the row e_i−e_j has singleton positive and negative weight groups, again forcing a singleton atom. If only opposite equalities w_i=−w_j occur, their positive pair supports {i,j} are the new nonzero weight groups. Any two distinct such supports sharing one vertex have singleton intersection, hence refined singleton. Thus only disjoint matchings M of opposite events can contribute a nonzero invariant, with sign (−1)^|M|; if a matched pair crosses original weighted atoms it also forces singleton, if inside one atom it isolates precisely that 2-cycle. This exact membership/refinement argument gives
\[
    \Lambda_{\mathscr A,N,b}=\sum_{M\ \mathrm{matching}}(-1)^{|M|}
                                       \operatorname{Tr}(B\Pi_{\mathscr A_M}),  \tag{13}
\]
where A_M refines the integer atoms by membership in the additional pairs. At this stage no arithmetic residue averaging remains in the invariant formula. The same independently reviewed fixed-degree projected-derangement Gram nuclear approximation and exact chronological seam overlap as in the previous signed incidence theorem (SHA85c0fab5…, §3; arithmetic congruence extension SHA2667869…) applies to these **identical atom-permutation spaces**. Each pair isolates a 2-cycle, matching IE eliminates all two-cycles, and only rotations commuting with the primitive chronological seam σ can have boundary contribution O(1). The resulting explicit signed boundary formula is
\[
 \boxed{\Lambda_{\mathscr A,N,b}=
   \sum_{\substack{1\le s<r,\ 2s\not\equiv0\ (\bmod r)\\
                      a_{\sigma^s(i)}=a_i\ \forall i,\ a\in\mathscr R}}
           \prod_{i=1}^{r}\frac{\operatorname{Tr}U_N^{b_{\sigma^s(i)}-b_i}}N
                                    +O_r(N^{-1}).}                 \tag{14}
\]
Preserving an integer atom is exactly preserving **every integer row coefficient**, not just its sign/absolute value or residue. This applies also to unequal free seams, includes their exact sign through the one-body trace product, and does not presume Gram vectors orthogonal or IE projections commuting. The earlier finite-dimension Gram and seam calculation depends only on the atom partitions and B, not the source of the row invariants; (8),(13) give precisely those same spaces. Consequently Λ is O_r(1), exact zero with a singleton original atom, and O_r(N^-1) when no displayed rotation qualifies. The exact original full-mod-N selection of F remains essential; using mod-K zero/sign equalities instead would remove additional legitimate full histories and describes a different score. Equations (13)–(14) prove (12).

## 4. Larger exact raw arithmetic sectors and nonunit calendar counts

By Cauchy's coefficient bound on |z|=1/2 in (12), choose \(J=\lfloor\gamma_rG_N/(4\log2)\rfloor\) to get
\[
    \sum_{0\le j\le J}\big|[z^j]H_c(z)-\mathbf1_{j=h(c)}\Lambda_{\mathscr A,N,b}\big|
                           \le 2C_rD^r e^{-3\gamma_rG_N/4}.       \tag{15}
\]
When G_N/log N→∞, the entire designated weighted congruence Hamming-ball raw signed score is therefore \(\mathbf1_{h(c)\le J}\Lambda\) plus exponentially small error (absorbing polynomial rank); any bounded weights depending only on defect count may be inserted. Singleton atoms or h(c)>J give exponential deletion. At each original compact-band clock, if such one deterministic designated ball is selected with uniform G_N/log N→∞, summing with original N^-2 clock normalization costs O_r(1/N) from the invariant term (or O_r(1/N²) if no eligible rotation) plus negligible error. A disjoint library of at most exp(c G_N) balls avoiding the zero aggregate may also be summed by triangle for a sufficiently small fixed c. These are original raw signed scores after exact sign-distinct restriction, not a phase-averaged substitute. No assertion for the unrestricted or arbitrary overlapping collection of all centers.

To measure the increase in genuine full-residue calendars, fix one nonzero weighted row a_i, h|N, K=N/h. Let
\[
                    g_N=\gcd(N,a_1,\ldots,a_r),\qquad
                    g_K=\gcd(K,a_1,\ldots,a_r).                 \tag{16}
\]
The set of attainable **full mod-N** weighted totals is H_N=g_N(\mathbb Z/N); its projection to Z/K has image H_K=g_K(\mathbb Z/K), since K|N implies \(\gcd(K,g_N)=g_K\). The exact reduction map between these finite images is surjective, so every attainable specified mod-K value contains exactly
\[
                    \boxed{|H_N|/|H_K|=h\,g_K/g_N}\tag{17}
\]
original full mod-N weighted values (an integer, not necessarily h). Each original full value has exactly \(g_N N^{r-1}\) underlying offset label tuples in (Z/N)^r. Thus for one weighted congruence row active at every date with this modulus, an attainable specified congruence calendar is a disjoint union of exactly \((h g_K/g_N)^d\) different original full weighted total calendars, since full residue records are counted date-by-date as label arrays. Each full value is realizable by nonempty actual coordinate tensor projections because rank(P_b)>0. Formula (12) coherently sums these exact original paths after F, without multiplying an individual calendar estimate by their number. The array count is before the global sign-distinct restriction and says nothing about which arrays have nonzero raw signed weights. This distinction is essential. Since fixed nonzero row weights bound g_N by a constant, this is exponential in d log h for polynomially growing allowed h, even when all weights share nonunits. At unattainable prescribed centers no cardinality claim; (12),(15) remain valid, each empty date contributes one defect to all paths and is counted in original h(c).

For many simultaneous rows at mixed moduli, use the actual image I_{[r]} of (4) rather than multiplying (17). For any active row, its individual image size K/g_{K,[r]}≥c_\mathscr R N^{1−β} since row coefficients fixed, so the simultaneous image has at least this size and at most \(N^{s}\) for s active constraints. Assume the number of constraints per date is bounded independent of N (in particular any fixed family with at most a fixed number of duplicates). Then the log number of aggregate arrays in an attainable radius-J ball is Θ_{r,\beta,\mathscr R}(G_N log N) in the regime G_N/log N→∞: choose J active dates each with ≥c N^{1−β}−1 alternatives; enough active dates because each witness window contains ≥3 and J=O(#windows/log²N); upper count (J+1)d^J times at most \(N^{sJ}\). This is only an aggregate label-array count; overlap/multirow compatibility handled by (4), no independence or blindly multiplied per-row factors.

## 5. Boundaries

The actual signed sum over one designated polynomial-resolution weighted arithmetic congruence Hamming ball and any fixed library of such prescribed layouts as above is now controlled, with invariant term unchanged except for its exact integer-weight atom restrictions. The unrestricted original trace still requires coherent summation over exponentially many aggregate centers; there is no control of that final sum from these selected-sector estimates. The result is fixed-r, fixed-integer-weights, fixed polynomial exponent β<1; moduli may vary across homogeneous witnesses, not arbitrarily **within** a witness triple. No arbitrary contiguous coarse masks, growing weights, fixed residual alphabet, fixed unmarked BGS, or canonical −4/3 compensation are asserted.

**Dependencies.** Independently reviewed arbitrary fixed integer-weight full polynomial subgroup affine gap exact1772c554… (single-row invariant and stable norm); exact prior signed incidence atom/asynchronous theorem85c0fab5… and actual arithmetic signed raw congruence theorem2667869…; chronological raw trace identities TRACE1911/1923 and projected-derangement Gram/nuclear/seam-boundary proof therein. New here: general integer-incidence identification independent of moduli, exact traceless single/multirow composite ranks (3)/(5), compatibility with full-mod-N IE and seam preserving exact integer coefficients, and nonunit original total calendar count h g_K/g_N. Finite and Lean kernels cover the rank, exact full-rank IE/modular images and incidence arithmetic, not the underlying native analytic gap or unrestricted BGS.
