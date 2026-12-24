# Time-dependent bounded-degree edge markings: joint operator growth and signed recurrence deletion

**Stable claim:** BGS-TRACE-1197

On native traceless Hilbert–Schmidt space for the original fixed-τ map, one may mark a bounded number of disjoint bounded-degree graphs of split displacement edges at every date, arbitrarily time-dependent (including graph shapes depending on N and date). At each date each graph may also have its own complex amplitude of modulus at most R=1.0001. Allow one native step, or any of a fixed finite set of positive block lengths r with arbitrary interspersed exact center translations. Then, for every b>1, there exists C_b independent of N large, sequence length m, and all choices such that
    ||M_{N,m} ... M_{N,1}|| <= C_b b^m.
This strengthens the previous static spectral-radius result to arbitrary nonautonomous products. For one native step at every date and no center translations (or preassigned exact native translated model as separately described), it gives exact signed recurrence deletion for arbitrary time-dependent bounded-degree graph-color partitions. Scalar subtotal is 0 or 1 according to the actual all-zero displacement word's event membership, not automatically 1 for time-dependent labels. No full signed diffuse remainder or full canonical BGS value.

Inputs: audited affine high-input compactness (all fixed r, arbitrary center translations from /agent_notes/bgs_20261224_native_high_all_fixed_lag_innovation_twirl_deletion.md), existing ordinary graph compactness mechanism (/agent_notes/bgs_20261224_native_diffuse_arithmetic_edge_innovation_deletion.md), and weighted Fourier contraction q=e^(-0.0003)+10^-66<1 of the literal classical forward map on nonzero Fourier modes. We only need qualitative high-input mixing, not its polynomial rate.

## 1. Uniform family of classical compact perturbations

Work first on ordinary H=ell2 of nonzero integer physical Fourier modes. The finite H_N' embeds by centered Weyl labels as a finite coordinate subspace of H. At a date j let Q_{N,j} be a native adjoint propagator of one of finitely many fixed positive lengths r with arbitrary exact grid center translations. Fix at most K selected directed edge graphs G_{N,j,k}, of maximum in-/out-degree d fixed, disjoint within the date. On actual H_N' set

    E_{N,j,k} = sum_{(a,c) in G_{N,j,k}} P'_c Q_{N,j} P'_a,
    M_{N,j} = Q_{N,j} + sum_k (t_{N,j,k}-1) E_{N,j,k},   |t|<=R.

Here P'_d are the exact affine split displacement coordinate projections and exclude scalar. All M have uniform ordinary norm by the degree bound ||E||<=d, since Q is unitary. The exact graph compactness theorem extends uniformly to these arbitrary translated block choices: the affine high-input theorem holds uniformly over the compact family of translations, so blocks with all input labels escaping have arbitrarily small norm. The degree bound gives a uniform norm estimate on the union of these restricted high-input blocks. For finitely many bounded input labels, output high-label tails tend uniformly to zero by fixed-power Egorov with moving translation parameters (extract convergent parameters and use exact translation strong convergence). This proves uniform two-sided finite physical cutoff approximation of every E after taking N sufficiently large. More explicitly, for every delta>0 choose a common finite physical cutoff F_R0 such that

    limsup_N sup_{all admissible choices} ||E_N-F_R0 E_N F_R0|| <= delta.

If this failed, take increasing cutoff and offending choices; their high input tends to infinity and the affine-degree bound contradicts one of the high-input or fixed-column high-output estimates. For the output tail one may first approximate inputs by a fixed smaller cutoff and use compact parameter strong convergence on its finitely many columns. Since finite matrices are bounded and precompact, every sequence of choices with N→infinity has a subsequence of compact norm graph limits, and every Q_{N,j}, Q_{N,j}* converges strongly to a classical ordinary unitary and its adjoint. This also holds simultaneously for any fixed finite number of dates. All ordinary classical graph limit perturbations therefore form a collectively norm-precompact family of compact operators (uniform approximation by finite cutoffs). Marks may be extracted convergent.

Take ordinary adjoints so the classical unmarked base is forward Koopman T_j=f∘F_{a_j}, unitary on ordinary H. Its matrix acts on weighted W=ell1_w(nonzero modes), with actual anisotropic weight from the audited geometry proof. Each center translation is a diagonal unit-modulus multiplier, so ||T_j||_w<=q^r<=q for any allowed fixed r. In the limit, the marked operator L_j=M_j* has entries equal to those of T_j multiplied by at most one mark (conjugates) because the selected graphs are disjoint. Indeed two fixed bounded nonzero modes have eventually fixed equality/inequality of membership in their affine colors, and passing to a subsequence fixes their graph membership. Each limit entry is either the bare entry or one marked multiple (if bare entry zero, both zero). Thus the weighted column absolute sums give

    ||L_j||_w <= R q =: q' < 1.

All classical L_j act consistently on H∩W by finite-coordinate truncations and identical matrix coefficients. Write C_j=L_j-T_j. Their family is collectively compact in ordinary H as above; all T_j ordinary unitary. No weighted-to-H global embedding is assumed.

## 2. A joint growth lemma for nonautonomous compact perturbations

Let (T_j,L_j) be any sequence from the preceding family, on ordinary H. Fix delta>0; collective compactness gives a finite Fourier cutoff F for which, uniformly over j,

    B_j=F C_j F,    E_j=C_j-B_j,    ||E_j||_H <= delta,
    T'_j=T_j+E_j,  L_j=T'_j+B_j.

Then ||T'_j||_H<=1+delta. Because each B is the same finite-coordinate compression, there is M_F<infinity uniformly such that ||B_j||_{H→W}, ||B_j||_{W→H}, ||B_j||_H <= M_F. Indeed the finite weights w(u) on F are fixed positive constants and ordinary ||C_j|| uniformly bounded.

Expand L_k ... L_1 exactly by the leftmost and rightmost occurrence of B in each distributive word. The term with no B is T'_k...T'_1. The k terms with one B_i have only T' factors elsewhere. For first/rightmost index i and last/leftmost index l>i the entire contribution is precisely

    T'_k...T'_(l+1) B_l L_(l-1)...L_(i+1) B_i T'_(i-1)...T'_1.

Every interior word is included exactly once through its two boundary defects. The middle product acts on W with norm <=(q')^(l-i-1); B_i sends ordinary input to finite support W∩H and B_l maps the resulting W vector back to ordinary H. The two operator definitions agree on the common vectors at each intervening stage. Therefore

    ||L_k...L_1||_H
    <= (1+delta)^k + k M_F (1+delta)^(k-1)
       + M_F² sum_{1<=i<l<=k} (1+delta)^(k-(l-i+1)) (q')^(l-i-1)
    <= C_F (k+1)(1+delta)^k.

In the final inequality the geometric sum over l-i has ratio q'/(1+delta)<1. For any prescribed b>1 choose 1+delta<b0<b then a sufficiently large but FIXED k such that this upper bound is <=b0^k uniformly over every sequence. This is a true arbitrary-sequence bound, not an inference from individual spectral radii.

## 3. Native fixed block comparison and uniform arbitrary-sequence growth

For this fixed k, suppose some native block product has ordinary norm >b^k along N→infinity. Extract convergent translations, marks and compact graph masks simultaneously at its k dates. In forward adjoint order, the bare product Q_{N,1}*...Q_{N,k}* is unitary on H_N', extended by zero to H, and converges strongly with adjoints to the unitary product T_1...T_k. The marked-minus-bare product difference converges in norm to the corresponding compact classical difference K. To see this, expand the fixed k product into bare and compact-defect factors; every term of the difference has a factor converging in compact operator norm, all other factors bounded strongly with adjoints. Products with one such compact factor converge in norm by finite-rank approximation. The variable date order creates no issue since the joint growth lemma holds for any order.

We use the following elementary finite-dimensional escape lemma. If U_N are contractions on a common Hilbert space, U_N,U_N* strongly tend to a unitary U and its adjoint, and K_N norm-converges to compact K, then
    limsup ||U_N+K_N|| <= max(1,||U+K||).
Indeed take unit almost-maximizing f_N along a subsequence, and extract f_N weakly→f. Let g_N=f_N−f. Then g_N weakly→0, ||g_N||²→1−||f||², K_N g_N→0 in norm by compactness, U_N g_N weakly→0 by strong adjoint convergence, and (U_N+K_N)f→(U+K)f in norm. Thus the squared output limsup is <=||(U+K)f||²+1−||f||² <= max(1,||U+K||²). This works with zero extensions outside H_N' and does not require ordinary norm convergence of the unmarked unitary.

The exceptional native block has limsup norm <=max(1,||L_1...L_k||)<=b0^k<b^k, contradiction. Hence all sufficiently large N and every admissible k-block satisfy norm<=b^k. Split an arbitrary sequence of m dates into full k-blocks and at most k−1 remaining dates; the fixed one-step uniform bound controls the remainder by C_b, independent of N and m. This proves the theorem. No growing-block semiclassical approximation was taken; k depends on b, K, d and fixed lag family, never on N or m.

## 4. Exact time-dependent recurrence corollary for the original unmarked path model

Take the actual Q_N at every date with no extra translations. Prescribe for every cyclic date a partition of its directed displacement pairs (d_j,d_(j+1)) into graph colors, each graph degree<=d. The graph shape and label assignments may differ arbitrarily by date. Empty graphs permitted. Label set across dates may always be chosen of cardinal at most m N², since each nonempty date partition has at most N² pieces. Let a path pair satisfy event E_c when its assigned label c occurs at least h=ceil(epsilon*m) times. A fixed path pair satisfies at most floor(1/epsilon) such events, because one color per date. For any fixed selection of J<=floor(1/epsilon) labels, mark them by J complex variables t_c common across dates, using their date-specific graph masks in M_{N,j}. The full rooted cyclic trace polynomial has exactly one amplitude product for every original physical pair and monomial t_c to its exact count; this follows from multiplication in the original split state-unit basis, including closing edge. Centered/traceless trace is this polynomial minus the scalar all-zero word monomial, because scalar is fixed by Q and only belongs to displacement0, and every graph-marked transition reduces scalar/traceless.

By the arbitrary-sequence growth theorem, on the product circles |t_c|=R,
    |Tr_{H_N'} M_{N,m}...M_{N,1}| <= C_b N² b^m.
Choose b=R^(epsilon/2). Multivariate Cauchy extraction and summation over at most (m+1)^J exact count vectors show each selected nonempty intersection of E_c has centered signed subtotal <=C_b N² (m+1)^J R^(−epsilon*m/2), uniformly when m~N in a compact positive band. Exact inclusion-exclusion for the once-counted union stops at J<=floor(1/epsilon); polynomially many labels/selections for m~N. Thus the actual once-counted union has traceless signed subtotal O(exp(−c_epsilon N)). The full signed subtotal differs only by the scalar monomial's coefficient contribution, equal to 1 if the all-zero displacement word belongs to this prescribed union (some zero-edge label is used on >=h dates) and 0 otherwise. For stationary partitions the scalar contributes 1. This includes every time-dependent bounded-degree partition of arithmetic edge innovations or any preassigned Latin-square graph-color permutations at different dates. For several simultaneous partitions with disjointness only within each family, the same proof uses a smaller fixed radius R with R^L q<1 and entrywise product marks; their ordinary compact perturbation is a finite combination of bounded-degree intersection-graph masks, so the growth theorem and Cauchy intersection deletion hold, with scalar membership tested in the actual multi-family union.

**Scope.** This does not mark arbitrary vertex projections by the same compactness argument, nor arbitrary sliding overlapping block-lag relations; those need their audited separate proofs. It controls arbitrary time variation of edge graphs and all fixed-block translated choices, but no growing lag, no arbitrary time-dependent event selection after inspecting amplitudes, and not the full signed diffuse sector. This new joint growth mechanism avoids spectral-radius-only arguments and yields nonautonomous stability for all time-dependent prescribed edge masks.
