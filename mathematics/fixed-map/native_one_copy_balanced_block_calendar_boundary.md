# Actual one-copy chronological balanced block calendars: signed boundary law and cyclic-shift classification

**Registry:** BGS-TRACE-1936. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion actual theorem;** uses `native_every_balanced_static_calendar_survival.md` SHA 7f34df4b3818fc8106bd15d2fd8368f6393eda097eeddf90c966ecc58b0378ff and `native_signed_balanced_collision_calendar_total_variation.md` SHA e214f281d601fee49e59f34afb21deace3c00bca889b2a22bc8356bae98d7ac5. This evaluates specified histories in the *single* original static trace, not merely a product of simultaneous closed traces. In particular for contiguous equal-length chronological blocks, exactly the nonzero cyclic-shift balanced masks survive at positive order. A general free-seam boundary has one explicit slow matrix element, and the error holds in full date-resolved signed calendar coefficient norm.

## 1. Exact trace compression and arbitrary seam boundary

Keep the literal static S and notation of the above two sources with r≥2 fixed, π a derangement, weak assignment isometry J=J_W, T=J^*VJ for V=S^{⊗r}, uniform y. Let the original single static history of length m have r consecutive selected blocks of d steps, deterministic free seams of lengths b_1,...,b_r≥0, m=rd+sum b_a, and d in a fixed positive Heisenberg band. The blocks and seam lengths are predetermined; all the estimates are uniform over these choices. Impose throughout the d column dates the weak balanced π equalities between the r blocks, additionally marking the cross-class collision type subset by F_t exactly as in the signed calendar source. In the exact chronological tensor trace identity of TRACE1923 §6, let R be the cyclic replica rotation closing the original one-copy matrix-index cycle, and B the norm-one tensor product of the corresponding free seam powers of S. Use the fixed orientation where the full trace is
\[
 \operatorname{Tr}_{\mathcal R^{\otimes r}}
 [R B (J F_{d-1}J^*) V\cdots (J F_0 J^*)V].                    \tag{1}
\]
The identity follows by expanding the diagonal coordinate marks in the r blocks and using Tr[R(A_r⊗⋯⊗A_1)]=Tr(A_r⋯A_1) in that orientation. Thus it is exactly the selected signed one-copy microscopic path sum, not a simultaneous loop model. Cyclic trace rectangular compression of (1) gives
\[
   Z_{\rm one}(\mathbf z)=\operatorname{Tr}_{W}
         [K F_{d-1} T F_{d-2}\cdots T F_0],
      \qquad K=J^* V R B J,\qquad \|K\|\le1.                 \tag{2}
\]
In particular there are d−1 internal copies of T and the actual last connection is K, not an independently chosen transition on W. This distinction is essential if R or B does not preserve the weak sector.

Use the signed calendar companion's fixed similarity W_0=I+O_r(N^-1/2), whose first column is the right slow vector r_0 and whose inverse first row is the left functional ℓ, with ℓr_0=1, ℓT=λℓ, Tr T^d=λ^d+O(N^rρ^d), λ real in [1−C_r/N,1]. For each date set q_t=1+N^-1 Σ_e(z_{t,e}−1). There is precisely one actual boundary scalar
\[
                         k_{\rm seam}=\ell K r_0,             \tag{3}
\]
with |k_seam|≤1+O_r(N^-1/2). Uniform over arbitrary free seams as in (1), we claim the coefficient comparison
\[
 \boxed{\left\| Z_{\rm one}(\mathbf z)
       -\lambda^{d-1} k_{\rm seam}\prod_{t=0}^{d-1}q_t
       \right\|_{\mathcal A}
      =O_{r,a,b}(\sqrt{p_N}+N^{-1/2}+N^r\rho_3^d),\quad\rho_3<1.} \tag{4}
\]
Here A is the absolute coefficient norm of the polynomial in separate mark variables at every date, exactly the signed calendar source's norm. This is an unnormalized estimate even when k_seam is small or complex; no division by a possibly vanishing one-copy subtotal.

## 2. Open excursions with a terminal boundary

By cyclic movement of the last F_0 and the similarity, (2) is the trace of
\[
       K'_0 A_{d-1} \cdots A_1,
       \qquad K'_0=W_0^{-1}F_0 K W_0,\qquad
       A_t=W_0^{-1}F_t T W_0.                                 \tag{5}
\]
All four blocks of K'_0 have A norm O_r(1) from fixed number of monomials in F_0, ||K||≤1, and bounded similarity. The scalar block differs from k_seam q_0 by O_r(N^-1/2) in A norm: its exact value is ℓ F_0 K r_0; subtract ℓ K r_0, use expansion F_0−I supported C, ||ℓ1_C||=O(N^-1/2) from the signed calendar proof and ||K r_0||=O(1). Subtracting k_seam(q_0−1) costs only O_r(1/N). No rare projection bound on K itself is asserted. For t≥1 the marked blocks A_t satisfy the companion's coefficient estimates
\[
 \begin{aligned}\|a_t-\lambda q_t\|_{\mathcal A}&=O_r(\sqrt{p_N}/N+N^{-2}) ,&\quad\|b_t\|_{\mathcal A}&=O_r(N^{-1/2}) ,\\
 \|c_t\|_{\mathcal A}&=O_r(\sqrt{p_N}/\sqrt N),&\quad\|D_t\|_{\mathcal A}&\le\rho_1<1.                       \end{aligned} \tag{6}
\]
Expand the trace binary block path along the d−1 internal dates and the one closing boundary. If all internal states are scalar, (6) and the scalar boundary comparison give (4)'s main term up to O_r(√p_N+N^-1/2). If all states are centered, use the dimension trace bound |W| O_r(ρ_1^{d−1}). Otherwise cut the binary path at the distinguished boundary. Center runs completely internal to the line contain one b and one c, and length h≥1 contributes ρ_1^{h−1}. Sum over their departure dates (at most binom(d−1,k)) and all positive lengths, as in the cyclic excursion bound of the signed calendar theorem: total budget of k≥1 complete excursions O_r(exp(C_r d√p_N/N)−1)=O_r(√p_N). The line can also have a center run at the initial endpoint, or final endpoint, or both. An endpoint center run must change to or from the scalar state at an internal date, costing at most O_r(N^-1/2) (either weaker b or c bound), with its length bounded by a geometric ρ_1 sum. The two endpoints' lengths have no free departure-position factor: they are measured from the fixed ends. Thus all terms with at least one endpoint center run sum to O_r(N^-1/2) including all complete internal excursions, whose budget is bounded. The boundary blocks themselves are norm O_r(1), so with a scalar state anywhere the trace cut yields a scalar contraction with no dimension factor. These cases exhaust the binary sequences; disallowing overlaps only decreases the overcount. This proves (4). It also allows any bounded function of the exact calendar counts and arbitrary once-counted subfamilies described by full equality calendars, by coefficient extraction and the absolute coefficient discrepancy.

## 3. Contiguous equal blocks: exact positive survivors

For no seams B=I. Write the cyclic shift of replica labels as σ (orientation does not matter to commutation). Then R carries the support of π to that of σπσ^-1. If π commutes with σ, the support W is preserved and R_H=J^* R J is unitary, fixes y and commutes with T (since R commutes V). There is no seam loss: K=T R_H and R_H r_0=r_0, because the simple near-one line is preserved and its coefficient along y is fixed. Hence
\[
                           k_{\rm seam}=\lambda.              \tag{7}
\]
A permutation commuting with the full cyclic shift is a power of that shift: pick its action on one replica and use commutation to determine its action everywhere. The derangement powers are exactly σ^h for h=1,...,r−1. For these π the weak selected one-copy score is λ^d+o(1)>c_{r,b}>0, and (4) makes its full date-resolved signed equality-calendar distribution, normalized by that positive score, ℓ1-close to the independent categorical collision process. In particular its exact-distinct constant calendar score is λ^d e^{-J_π d/N}+o(1), and the fixed isolated switch count j relative to internal column adjacency has the Poisson proportions from the companion, since omission of the cyclic last-to-first adjacency does not affect the isolation of collisions away from endpoints except target mass O_r(1/N). We do not impose an extra artificial generator equality at a free seam. The count of nonbalanced dates and the number of open internal switches are respectively j and 2j on the target event of isolated collisions away from the first/last dates, whose complement has probability O_r(1/N).

If π does not commute with σ, the two distinct weak matching supports have common assignments only if at least two of the original r class variables coincide: at least one nonidentical pair equality is imposed. There are O_r(N^{r−1}) such assignments out of |W|=N^r(1−O_r(1/N)); hence 0≤<Jy,RJy>=O_r(1/N). The actual boundary scalar with B=I satisfies
\[
 |\ell J^*VRJr_0-\langle Jy,RJy\rangle|
 \le O_r(N^{-1/2})+\|(V^*-I)Jy\|=O_r(N^{-1/2}),               \tag{8}
\]
by the base rank leakage bound and r_0,ℓ near y. Thus (4) deletes the entire specified single-copy weak-sector exact-calendar vector in ℓ1 when π is not a cyclic-shift power, not merely its total score. For exact-distinct masks the same conclusion follows by setting all marks zero. Since r fixed, the once-counted union over cyclic-shift powers is given by the sum of their positive categorical target measures up to o(1) in exact-calendar coefficient norm: two distinct weak masks can overlap only if cross-class collision happens at every date, and (4) bounds the overlap absolute calendar norms by o(1) as in the signed calendar companion. The noncommuting masks' coefficients have already been deleted.

A small extension for equal free seams b_a=b with b=o(√N): B=V^b, so under commutation K=J^*V^{b+1}RJ. The base rank bound gives ||(V^{b}-I)Jy||≤C_r b/√N by unitary telescoping, and replacing r_0 by y costs O(N^-1/2). Consequently k_seam=λ+o(1) for the surviving shift masks, and remains o(1) for other derangements by (8). The next section evaluates all sublinear seams, including unequal ones.

## 4. General sublinear seam evaluation

The complete-transpose special case admits the sharper arbitrary-length exact seam-graph formula of the independent chronological transpose fold theorem. The following rank argument instead handles every opposite-sign balanced cycle at all sublinear lengths.

### 4.1 Rank comparison


Let Q=Ad U on the full one-body Hilbert-Schmidt space. Its identity line is fixed, and on the centered space split relative to the centered generator-diagonal and exterior spaces, Q=[[A,B],[C,D]]. Extend actual S=S_0 to the full space by \(\widetilde S=I_{\rm diagonal}\oplus S\). Both Q and this extension are unitary and agree on the identity line. Their difference has rank at most 2(N−1): on the centered split its upper block row has range dimension N−1, while its lower block row is (C,D−S)=(C,−C(I−A)^{-1}B) and lies in ran C of dimension ≤N−1. For any positive integer ℓ,
\[
 \operatorname{rank}(\widetilde S^\ell-Q^\ell)\le2\ell(N-1),
 \qquad \|\widetilde S^\ell-Q^\ell\|\le2                     \tag{9}
\]
by exact telescoping and unitary norms. Compressing to the exterior, put D_ℓ=Π_ext Q^ℓ Π_ext; hence S^ℓ−D_ℓ has the same rank bound and op norm ≤2. No approximation in global op norm is claimed.

Use the base balanced theorem's weak assignment embedding J with normalized uniform vector y (the same rank argument is valid for exact-distinct assignments), and the full paired vector e_bal. Then J y has exactly uniform single-exterior-replica reduced density I_R/L, L=N(N−1), and is O_r(N^-1/2) away from e_bal (both viewed in the full one-body tensor). For any replica index a,
\[
 \|[(S^\ell-D_\ell)_a]Jy\|^2
       =L^{-1}\operatorname{Tr}[(S^\ell-D_\ell)^*(S^\ell-D_\ell)]
       \le 8\ell/N.                                           \tag{10}
\]
For large ℓ this bound may be vacuous but it becomes small if ℓ=o(N). By telescoping other commuting contraction factors, with \(\ell_a=b_a+1\),
\[
 \left\|\left[\bigotimes_a S^{\ell_a}-\bigotimes_a D_{\ell_a}\right]Jy\right\|
                            \le C_r\sqrt{\ell_{\max}/N}.       \tag{11}
\]
Each term applies its rank-small correction first to the unchanged state, so no additional hypothesis on reduced densities after other factors is used.

In the actual chronological boundary law, K=J^*V R B J with V=S^{⊗r}, R the cyclic replica rotation, B=⊗_a S^{b_a} in its chosen factor ordering. Since V commutes R, K=J^* R(⊗_a S^{ℓ_a}) J. The exact weak slow scalar k_seam=ℓ_left K r_0, writing ℓ_left for the functional ℓ to distinguish it from seam lengths, with ℓ_left,y and r_0,y deviations O_r(N^-1/2) by the base theorem. By ||K||≤1, (11), and replacing each outside Jy by the full e_bal in the bare unitary tensor contraction, we get
\[
 k_{\rm seam} =\langle e_{\rm bal},R(\bigotimes_a\operatorname{Ad} U^{\ell_a})e_{\rm bal}\rangle
             +O_r(N^{-1/2}+\sqrt{\ell_{\max}/N}).              \tag{12}
\]
The exterior compression of the bare product is just the restriction of the full tensor unitary, since R preserves the full exterior; no intermediate exterior projection is inserted across an unmarked seam. This is precisely why (9) compares the actual static power S^ℓ to a single full bare adjoint power Q^ℓ, not to the power D^ℓ of a compression.

### 4.2 Exact full one-body contraction

The full balanced matching pairs positive leg a with negative leg π(a), with one normalized maximally entangled sum per pair. Write σ for the replica cyclic rotation permutation (or its inverse, according to the fixed chronological orientation). Moving R to the bra replaces π by its conjugate under σ; equality of the pairings is equivalent to π commuting with σ. In the contraction on the right of (12), insert unrestricted balanced coordinate assignments x at the input and y' at the output, each with uniform coefficient N^-r/2. Every positive endpoint contributes one matrix U^{ℓ_a}, every negative endpoint its complex conjugate; the factors divide into a degree-two bipartite graph between r input class variables and r output class variables. Each connected component is an even cycle (including two parallel edges), whose unrestricted variable sum is the trace of the product of the corresponding unitary matrices, transposing those traversed backward. A transpose and complex conjugate of a unitary are unitary, so each cycle contributes at most N in absolute value. Thus if there are c cycles the normalized modulus is ≤N^{c−r}. If π does not commute with σ, the two class matchings differ and at least one component has >2 edges, hence c≤r−1; the normalized magnitude ≤1/N uniformly in the actual seam powers.

If π commutes with σ, R fixes the full e_bal, so it can be removed from the bra. All graph components are pairs of parallel edges, one U^{ℓ_a} and one bar U^{ℓ_{π(a)}}. Their variable sums are Hilbert-Schmidt inner products exactly Tr U^{ℓ_a−ℓ_{π(a)}}. Different classes have disjoint variables. Therefore
\[
 \boxed{\begin{aligned}
 k_{\rm seam}&=\prod_{a=1}^r \frac{\operatorname{Tr} U^{b_a-b_{\pi(a)}}}{N}\\
             &\quad+O_r(N^{-1/2}+\sqrt{(1+\max b_a)/N}),\quad \pi\sigma=\sigma\pi;\\
 k_{\rm seam}&=O_r(N^{-1/2}+\sqrt{(1+\max b_a)/N}),\quad \pi\sigma\ne\sigma\pi.
 \end{aligned}} \tag{13}
\]
Here negative powers are the actual unitary inverses. The ordering of b_a is precisely the tensor-factor order of B in the chronological identity, so each input replica leg is propagated across its corresponding seam before the replica rotation; a simultaneous cyclic relabeling changes neither conclusion.

For sublinear max b_a=o(N) the error tends to zero uniformly. In the commuting case π is a nonidentity cyclic power of σ (since π is a derangement). If the seam vector is constant on each cycle of π, all factors in (13) equal one, so the positive weak one-copy score is λ_W^{d−1}+o(1)>c_{r,b}; all longer cycles are included. This strengthens the no-seam or common extremely short seam result. If any paired seam difference is nonzero and of size |h|≤c_0 log(2N), with sufficiently small fixed c_0, its factor tends uniformly to zero. Indeed the actual all-positive-period W6 bound of TRACE625 gives each rooted amplitude ≤C λ_cl^{-h/2}(1+.0002)^h including the transverse remainder in the fixed bound, and at most λ_cl^h roots for h≥1 (λ_cl>1 is the expanding classical eigenvalue, not the static slow pole). Thus |Tr U^h|≤C exp((H/2+.001)h), H=log λ_cl, so normalized trace tends to zero in this logarithmic corridor by taking c_0(H/2+.001)<1. Conjugation handles negative h. The other normalized factors are at most one by unitarity, so the whole boundary is o(1) in this case.

Substituting (13) into the one-copy signed calendar coefficient law yields actual DATE-RESOLVED ℓ1 deletion for all noncommuting π and for commuting π with such a logarithmic nonzero seam difference, or positive Poisson calendar scores for commuting π with seam-constant cycles. We do not infer positivity for arbitrary unequal seams or estimate the actual trace factors for long sublinear seam differences. The full unmarked static trace and all remaining singleton-rich histories remain outside these statements.

## 5. Boundary of the result

The new positive surviving sectors and deletion for noncommuting masks are precise selected path-family statements of the single actual static trace. For any fixed r, they concern r equally long macroscopic blocks at predetermined positions and a single weak balanced matching imposed throughout their aligned columns, with arbitrary rare equality subfamilies inside it. They do not address unrestricted histories with switches between unrelated weak balanced pairings, singleton-containing columns, arbitrary chosen one-copy subsets, or a full unmarked signed trace. The stationary eigenspace subtraction and canonical BGS scalar require all remaining signed histories. Dependencies are the two preceding balanced-static theorems, TRACE1923 exact chronological identity, TRACE625 all-positive-period W6 bound for the logarithmic seam corollary, and elementary permutation/finite coefficient algebra; no positivity of arbitrary signed amplitudes or phase randomness is assumed.
