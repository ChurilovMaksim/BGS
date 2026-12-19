# Actual dense lifted wraps following native kick graphs

Registered scope: **BGS-TRACE-954**.

This is a signed theorem about selected histories in the exact Weyl expansion of the original fixed-strength map U_N=K_N M_N, tau=10^-80, for m comparable to N and nonzero equal Weyl endpoints. It includes the four top clocks on N=41^n, but does not estimate the full echo. It strictly extends small GLOBAL jump dictionaries at the level of admissible edges: one native graph can contain c_tau N^2 distinct capped total large wrap instructions while staying sparse in every row and column. The membership statements below are about capped histories and exact weighted sums, not positive path probabilities.

## 1. Exact lifted inputs and norms

Use the raw Weyl lift of the [large-wrap diversity theorem](physical_native_large_wrap_diversity.md) and its cited [logarithmic blank winding theorem](physical_logarithmic_blank_winding_suppression_2026-12-04.md). A=S^T is the true bare Weyl index matrix, with S=[[3,4],[2,3]], and its spatial forward action is L=S^-1. D_v=W(-Jv/N) with J the corresponding symplectic quarter-turn, J^2=-I. Every label ell is centered mod N, and allowed endpoints are nonzero. A total integer jump u has wrap d when A ell+u=ell'+Nd. The lifted generator includes all exact Dyson words contributing to this total u; no expansion in the fixed tau is made here.

Cap all total jumps in the fixed box |u|_infty <= J_0, J_0=ceil(C_0 tau N+D_0 log N), C_0>=240 (may enlarge the fixed constant if using an equivalent norm). The exact lift tail and telescoping imply an exp(-c_tau N) error for the full power matrix element, not for individual arbitrarily masked uncut sums. For all sufficiently large N, 2J_0<N; thus fixed ell,ell' have at most one possible capped u, and its coefficient differs from the full finite one-kick entry (including unimodular bare and alias factors) by exp(-c_tau N). The uncapped lifted zero-wrap step T0 has ||Q^s T0 Q^-s||<=8^-s by the exact diagonal-weight interpolation from the logarithmic blank winding theorem; its capped version changes this only by an exponentially small error, since lifted zero-wrap tail is its compression. Here Q is diagonal positive with condition number <=(CN)^8 and s>0 is fixed.

Let B_small be the sum of wrapped edges with |u|<=N^eta0, where eta0>0 is small. A capped true wrap implies b=cent(A ell mod N) is macro: if ||b|| were <rho N for a fixed sufficiently small rho, A^-1 b would equal the centered ell; then A ell+u=b+u would still be centered, disallowing the wrap. This argument uses the LITERAL small fixed fraction J_0/N, not |u|=o(N). The actual macro-input uniform-output one-kick estimate ([TRACE-942](physical_native_macroscopic_kick_gram.md)) bounds every wrapped capped coefficient by C_tau N^-gamma for one fixed gamma>0, including phases. Choose s,eta0 such that 8s+2eta0<gamma, and set G=T0,capped+B_small. Uniformly for large N, ||Q^s G Q^-s||<=rho1<1. Ordinary and capped small-wrap jumps are thus **unrestricted** between the classified large wraps. All masks below refer only to capped large wraps |u|>N^eta0. Let eta>0 and s satisfy nu=gamma-2eta-8s>0 as well.

## 2. Concrete original kick graph and exact degrees

Let C_tau=x+D(x) be the actual forward Hamiltonian one-kick map, lift equivariant. In the fixed-map convention it is the time-tau flow of Z=(-g_p,g_q)/(2 pi), inverse to the pullback kick. Physical packet center x is taken just BEFORE the kick (after L); successive such packet centers in the original map evolve by F_in=L C_tau (conjugate to C_tau L). In Weyl units B=b/N, the second incoming center is x-JB. Its outgoing chord has Weyl coordinate

    Gamma_x(B)=J[C_tau(x-JB)-C_tau(x)]
              = B+J[D(x-JB)-D(x)] mod Z^2.                       (1)

For fixed x this is a genuine diffeomorphism of T^2: it is the composition of a quarter-turn, a translation, C_tau, another translation, and the inverse quarter-turn. Both Lipschitz bounds are uniform in x; moreover the impulse I_x(B)=Gamma_x(B)-B is a globally small periodic lift, with ||I||_infty<=2||D||_infty. The model's explicit vector bound ||X_g||<=400 even gives 2||D||<128 tau, safely inside J_0/N; one can use the stronger literal Fourier support bound instead.

Set delta=N^(-1+eta). The x-template consists of **capped LARGE wrapped** edges with d_T(ell'/N,Gamma_x(B))<=delta. Fixed input ell gives O((1+N delta)^2)=O(N^(2eta)) grid outputs. Fixed output ell' gives the same bound on B because Gamma_x^-1 is uniformly Lipschitz; ell->b is a grid permutation by A in SL(2,Z/N). Lift uniqueness above turns grid endpoints into at most one capped total u, not N-fold copies. Seam balls cost only a fixed factor. For any further arbitrarily detailed subset of one such template, the row and column counts still hold. Thus by Schur

     ||Q^s B_x Q^-s|| <= C_tau N^-nu,  nu=gamma-2eta-8s>0.        (2)

The same applies to restricted B_x without assuming cancellations in its individual entries. If degree exponent is denoted eta_* rather than eta, use width N^(-1+eta_*/2). A union of any fixed set of templates, or even o(N^nu) templates, can be summed in one gate by assigning the overlap once (or directly counting row and column union). Then G plus such a fixed union is a strict weighted contraction. This already permits arbitrary switching among any fixed few templates, without a separate entropy cost.

**One template has a genuinely large distinct-jump alphabet.** Take x0=(1/4,alpha/(2 pi)) with cos alpha=-3/5,sin alpha=4/5 from the native g, and B0=(1/4,0). A^-1 B0=(3/4,-1) so the centered source is (-1/4,0); its bare wrap digit is (-1,-1). A fixed small subbox around B0 has this same genuine wrap, fully away from the output seams. The second center x0-JB0 shifts p by a signed quarter-turn. At this shifted point g_pp=0 and g_qp/(2 pi)^2 is -8/100 or +8/100, since r(3/4)=1 and its angular derivatives of orders one and two are 8 and 14. Consequently det Hess g at that point is -64(2 pi)^4/10^4, regardless of g_qq. By the fixed model bounds ||X_g||<=400, ||DX_g||<=3000, ||D^2X_g||<=200000, the derivative of C_t differs from I+t DZ by O(10^8 t^2) for |t|<=10^-8: integrate DC'_t=DZ(C_t) DC_t, with position shift <=64|t| and ||DC_t-I||<=500|t| on this time range. Since D_B I_x(B)=J(DC_tau(x-JB)-I)(-J), the literal derivative is invertible there, with positive smallest singular value >=c tau. On a smaller convex B-subbox it stays within half that minimum of its reference derivative, hence I_x0 there is co-Lipschitz. Shrinking further if needed its image stays a fixed positive distance from zero in units tau (local diffeo). For each N-grid B in that subbox round N I_x0(B) to a nearest integer u. Then the output satisfies (1) to O(1/N), the total jump is capped and large for all sufficiently large N, and the genuine wrap persists. A fixed rounded u has O_tau(1) such B grid preimages by the co-Lipschitz bound. Hence one template admits at least c_tau N^2 distinct integer TOTAL wrap impulse labels. This is a geometric cardinality of allowed edges, not a claim that every entry is nonzero or that all these labels occur on one returned path.

## 3. Exact small-switch signed class

Let an arbitrary preassigned ordered codebook of templates have M_N<=C N^kappa members. Assign each large wrap which belongs to at least one template to its first eligible color, once only. No uncolored large wrap is allowed in this section. Ordinary and small-wrap steps G may appear anywhere. A color run begins on the first large-wrap edge or when the color of the next large wrap changes; the intervening G steps do not change the color. Write B_a for the disjoint wrapped gate of color a and G_a=G+B_a. Choose zeta<1 with all weighted G_a and G norms <=zeta for large N.

A fixed list of q distinct run starts (in increasing dates), with consecutive run colors different, has exact operator word: before t1 use G, at each t_j use B_(a_j), between t_j and t_(j+1) use freely G_(a_j), and after the final start use G_(a_q). Ordinary products are chronological, rightmost earliest. This partitions the signed histories (including the no-large-wrap case G^m). The norm bound for the fixed term is zeta^(m-q)(C N^-nu)^q. There are at most binom(m,q) M_N^q lists. Thus for q<=epsilon m/log N the complete signed subtotal is exp(-c m) uniformly, once epsilon>0 is fixed sufficiently small: the binomial cost is exp(o(m)), and the net exponent beyond m log zeta is at most ((kappa-nu)_+ epsilon+o(1))m. At equal Weyl endpoints the Q^s conjugations cancel exactly. This does not claim an arbitrary existential recoloring has few runs, which is why the next section uses a different deterministic state.

## 4. Exact existential regular tracking with arbitrarily many switches

Take a quasiuniform mesh X_N on the x-torus with spacing comparable to delta, mesh radius <=delta/(4 max(1,L_x)), L_x a uniform Lipschitz bound for (1) in x. Thus M_N=O(N^(2(1-eta))). Fix kappa0>0 before N. A large edge e=(ell,ell') has E(e) consisting of centers a in X_N satisfying both the graph test of §2 and

     sigma_min(partial_x Gamma_x(B)|_(x=a))>=kappa0.               (3)

There is a constant B0(kappa0) bounding |E(e)| uniformly in N,B,Y. To see it, partition the center torus into a fixed number of small convex coordinate boxes; their diameter is << kappa0 divided by the global Lipschitz bound of partial_x Gamma. If any regular eligible mesh point a0 belongs to a box, lift Gamma to that chart so that its derivative everywhere in that box is within kappa0/2 of the derivative at a0. The lift is co-Lipschitz there. Choose the boxes still smaller so that every two lift images differ by <1/4, preventing distinct output deck representatives of the same shrinking target ball. All eligible centers in the box therefore lie in a ball of radius O(delta/kappa0) about a0. Quasiuniform mesh packing gives O_kappa0(1) members per box. This is a global finite-multiplicity argument; neither global invertibility of x->Gamma_x(B) nor one preferred branch is assumed.

Fix t1<...<t_r the exact dates of all LARGE wraps. Set h_j=t_(j+1)-t_j. Allow a tracking transition from a to a' across h dates if

     d_T(a',F_in^h a)<=C_* Lambda^h delta,                         (4)

where Lambda>=max(2,Lip F_in) and C_* fixed. Given a, there are at most C Lambda^(2h) possibilities in X_N: for small radius this is torus mesh counting, for large radius the trivial whole codebook is even smaller. We ask **existentially** whether there is a_1,...,a_r with a_j in E(e_j) and (4) at every gap. This is an exact finite mask, not a relaxed signed sum over all witnesses.

Define the attained-state recursion

     S_1=E(e_1),    S_(j+1)=E(e_(j+1)) intersect N_(h_j)(S_j),

where N_h takes the union of allowable next colors for the current subset. The mask is true exactly when every S_j is nonempty (equivalently the last one is). For fixed dates and nonempty state sequence this gives an exact product of partial gates: at a wrap keep the edges whose deterministic state update is exactly the prescribed S_j; in unclassified gaps use G. Each retained gate lies in the single-template support of ANY a in that nonempty S_j. Thus its weighted norm is <=C_tau N^-nu, irrespective of how many additional conditions were used to choose the exact subset. These products partition the existential mask without double-counting, positivity, or IE.

The first subset has at most B=B0(kappa0) colors, so has at most C_B M_N^B choices. At a gap h the next subset is drawn from at most B C Lambda^(2h) points and has size at most B. Its choices are <=C_B Lambda^(2Bh). With sum h<=m the total number of state sequences for fixed wrap dates is <=N^(O_kappa0(1)) exp(C_kappa0 m). Count the dates by <=2^m and combine the exact norm cost

     rho1^(m-r) (C_tau N^-nu)^r.                                 (5)

For r>=C'_kappa0 m/log N, C'_kappa0 fixed sufficiently large, the existential subtotal is O(exp(-c m)). For any fixed r/m>=epsilon0>0 it is O(exp(-c_epsilon0 m log N)); no upper bound on the number of switches or number of nonempty unclassified gaps is required. This is strictly different from §3 and from exact jump dictionary suppression.

If a single actual classical center orbit x_t=F_in^t x_init has at each **large wrapped** date graph distance <=delta/2 and smallest derivative singular value >=2 kappa0, its rounded mesh centers satisfy all these tests for large N, by the mesh radius, uniform derivative continuity, and d(F_in^h x,F_in^h a)<=Lambda^h d(x,a). This says exactly which literal regular trajectories belong to the MASK that is proved small; it does not assert that an arbitrary further restriction to those witnessed actual orbits has the same signed bound.

For an explicit nonsingular true-wrap chart, in (1) at x0,B0 from §2 the normalized Hessian difference of g at the two centers is (1/100)[[-14,±8],[±8,1]], determinant -78/10^4, since the two p cosines are respectively 1 and 0, while their sines are 0 and ±1. Then partial_x Gamma=J(DC_tau(x-JB)-DC_tau(x)) has smallest singular value >=c tau by the same controlled first jet. The singular exclusion (3) is therefore not vacuous, with a threshold kappa0 fixed below c tau and fixed neighborhoods of x0,B0.

## 5. Clustered large wraps: exact existential tracking even at singular centers

There is a separate estimate when there are few nonempty internal G intervals. Use the same mesh and (4), but drop condition (3) altogether, so the eligible sets can be huge. Fix the large-wrap dates, and let g be the number of nonempty gaps of G steps **between** these wraps. The existential event depends only on the large-wrap endpoints, not on the interiors of any of the G runs. Sum these runs exactly first, yielding matrix factors G^ell. This regrouping is consistent with all exact lift phases and the capped expansion; at equal endpoints conjugate every factor by Q^s. Now take entrywise absolute values of these already summed interval matrices and of the wrapped gates. For a nonempty internal interval,

     || |Q^s G^ell Q^-s|_entry || <= ||Q^s G^ell Q^-s||_F
                                    <= N rho1^ell,                 (6)

because the tracefree Weyl space has dimension N^2-1. Empty intervals are identities, and the initial and final interval have a fixed endpoint w; the entrywise-absolute column/row has the same Euclidean norm as before and costs only rho1^ell, no N. Each chosen template's entrywise-absolute weighted large gate still satisfies (2) by Schur. Once absolute values have been taken AFTER the exact interval sums, replacing the existential indicator by the sum over all tracking color strings is legitimate, because every factor is nonnegative. For each list of dates at most M_N C^r Lambda^(2m) such strings by the mesh step count; even allowing different colors at every wrap has only exp(O(m)) entropy.

The resulting bound along these fixed dates is

     M_N exp(Cm) rho1^(m-r) (C_tau N^-nu)^r N^g.                   (7)

Sum over dates (at most 2^m). If g<=nu r/2 and r>=C' m/log N with sufficiently large fixed C', the result is exp(-cm); if in addition r is a fixed positive fraction of m it is exp(-c m log N). For example sufficiently near full large-wrap density is covered, since g<=m-r. Arbitrary singular actual center orbits that meet the graph test with margin may be rounded into this mesh-tracking mask. This statement does not require the deterministic subset bound, but its nonempty-gap cost is essential in the given proof. It yields only an upper bound on the modulus of the exactly classified signed subtotal; no termwise absolute bound before summing the G runs is claimed.

## 6. Boundaries

All theorems use the actual cap on lifted total jumps, exact integer deck and exact one-kick coefficients. The cap differs exponentially from the full echo only when one compares complete powers; subtracting a classified capped subtotal leaves an unresolved signed complement within the same capped expansion. Between the designated large wraps, G includes all zero-wrap and small-wrap histories, not just linear legs. No need for independence, fixed distinct jump usage, identical kth-center branching, or asymptotic Egorov along a whole quantum path. The graph center motion is a criterion imposed on a selected path class, not a theorem that a typical quantum Weyl path has any coherent center trajectory. Untracked dense histories and, for the unconstrained-branch result, numerous nonempty gaps remain open; no top-clock scalar cap or full BGS sign follows.

The accompanying finite replay independently compares the exact signed reachable-state transfer with brute force over all mesh witnesses. It checks the discrete identity only, not the native analytic or semiclassical estimates.
