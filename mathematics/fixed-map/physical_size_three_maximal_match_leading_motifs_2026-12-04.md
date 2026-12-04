# Two leading size-three maximal-match motifs for the physical coordinate trace

4 December 2026. Exact coordinate path expansion of the unchanged U_N at literal τ=10^-80, all large odd N. This isolates pieces of the third marked factorial coefficient, not the full third coefficient, not the Boolean union, and not the full pair law. Use P_{ab}=|U_{ab}|², J_{ab}=1/N, K=U∘P, M=max|U_{ab}|=O(N^-1/2), and ||P−J||≤ρ<1 from [position-chain mixing](position_chain_mixing.md), with U_{ab} indexed by predecessor, then next vertex. Let t=k−1=ceil(K_0 log N)−1 for suitably large K_0. A maximal-start mark pairs t+1 consecutive vertices in the two rooted m-circles, in forward order, with the two immediately preceding vertices constrained UNEQUAL. A touching contact shares one vertex, so start-to-start advance t; marked blocks do not share edges in the motifs below. All powers of U,K are ordinary powers; K alone is formed entrywise as defined.

Write p_j=Tr U^j, q_j=Tr(K U^j), and D_j=p_j−q_(j−1) for j≥1. Put g=m−3t. Mark x at the starts of A,B,C exactly t apart in that order. Whenever g≥2, the outer free x path has length g from C_t to A_0. Each motif has a clean shared P^(t−1) wing from the common start of each mark to its penultimate coordinate; retain each penultimate-to-end transition as P. The maximal predecessor conditions therefore remain outside all eliminated P-wing interiors. After summing all other free vertices in each gap by powers of U, keeping its last predecessor vertex explicit where required, replacing the three wings by J gives the flat formulas below. No independence of phases or any reference spectral limit is used.

## 1. Directed triangle: x A→B→C, y C→A, and B separated in y

On y take the start order C,A,B with advances t, t+u, t+v respectively (cyclically), where u,v≥1 and u+v=g. The contact ids are A_t=B_0=b, B_t=C_0=c, C_t=A_0=a. The three free paths are therefore diagonal loops: on x a→a with length g; on y b→b length u and c→c length v. The mismatch for A requires that the last predecessor of the x g-loop differ from C_(t−1) (because y C→A); the mismatch for B requires that the last predecessor of the y u-loop differ from A_(t−1) (because x A→B); the mismatch for C analogously compares the y v-loop predecessor to B_(t−1). These three comparisons involve DIFFERENT penultimate labels.

For a loop of length j based at a, summing its last predecessor and the corresponding penultimate label d, with P_{da} at the final matched edge, gives
  sum_{r,d:r≠d} (U^(j−1))_{a r} U_{r a} P_{d a}
     = (U^j)_{aa} − (U^(j−1) K)_{aa}.
This also holds for j=1, since U^0=I. Sum the three disjoint loop labels; the exact J-replaced core per placement is
  N^-3 D_g conjugate(D_u D_v).                                    (1)
For each fixed u there are exactly m² UNORDERED three-mark placements of this particular oriented family: choose the x start of A and the y start of C, then all six sites are fixed. The names A,B,C are canonical from the unique long gap between x starts (m−2t>t), so there is no 3! or reversal factor. Swapping the two words is a distinct mirror family (the x and y contact counts differ), and conjugates the intersection. One may take the real part of this single orientation, or sum the mirror to obtain twice that real part. This distinction matters in any complete coefficient.

## 2. Reverse dimer with an attached tail: x A→B→C, y B→A, and C separated in y

On y use start order B,A,C with advances t, t+u,t+v, where u,v≥1 and u+v=g. Now A_t=B_0=b, B_t=C_0=A_0=a, C_t=d. The free x path d→a has length g, and the two free y paths are b→a length u and d→b length v. Write j=B_(t−1). Both A and C compare the last predecessor of their respective free intervals to this SAME j, whereas B compares the last predecessor of the y v-gap to A_(t−1). C_(t−1) is unconstrained and its final common edge P sums to 1. With e_a the standard basis vector, set
  Y_a=U^u e_a−U^(u−1)e_j U_{ja},
  X_a=U^g e_a−U^(g−1)e_j U_{ja}=U^v Y_a,
  Ẑ=U^v−U^(v−1)K.
Here X and Y enforce the two exclusions involving j exactly; Ẑ follows by summing A_(t−1) with its final P edge and the third exclusion, as above. The exact flat core is
  N^-3 Σ_{a,j} P_{ja} (ẐY_a)* X_a
  = N^-3 [N−2S+O(M)],  S=Σ_{j,a}P_{ja}²=O(1).                   (2)
To verify the error, Ẑ*U^v=I−K*U and ||Y_a||²=1−P_{ja}. If C=Σ_{a,j}P_{ja} Y_aY_a*, then Tr C=N−S and
  C=U^(u−1)[I−UK*−KU*+diag(Σ_a P_{ja}²)] U^−(u−1).
Thus ||C−I||_1≤2||K||_1+S=O(1) (||K||_F²≤M^4 N, ||K||_1≤√N||K||_F), ||K||≤M by entrywise domination by MP, and Tr K*U=S. This leaves error |Tr K*U(C−I)|≤O(M). Every mismatch was retained, including u or v equal to one, and (2) is independent of their sizes up to a uniform O(M).

For this orientation alone the count is exactly m²(g−1), by x earliest A and y earliest B, with one u choice. Give the coefficient its ordinary original-band normalization N^-2 and compact weight w(m/N) supported in a fixed positive Heisenberg band, as used in the actual work. Then (2) yields exactly the leading asymptotic
  N^-2 Σ_m w(m/N) [this oriented size-3 family's subtotal]
     → ∫_0^∞ x³w(x) dx.                                          (3)
Indeed m²(g−1)N^-2 per time, g=m−3t, t=O(log N); the O(1/N) relative error and t/N shift vanish. Thus this cluster is deterministically order one, even without any assumed CUE inputs. Its mirror contributes equally if included as a separate orientation. In the third factorial coefficient / Boolean UNION its sign is plus; in the complementary no-word expression it is minus. It is not a statement about the sum of all higher components or the net physical plateau.

## 3. Other both-triple touch geometries and coverage

If both x and y have two exact successive contacts, still x A→B→C. If the short y order starts A and is not already inconsistent, its A-start is not touched on either history; replacing that wing by J kills it exactly by the column relation for the two entering edges and its own mismatch. Orders B,C,A and C,A,B are impossible because a shared adjacent alignment appears in both histories, which forces the later predecessor equal. The two remaining cases are:
- y order C,B,A. Contact ids b=B_0=A_t=C_t and c=B_t=A_0=C_0. Free x and y both b→c of length g. Let A,B,C penult labels be a,j,e. Their mismatch conditions are x outer predecessor ≠j, a≠e, y outer predecessor ≠j. Sum a,e to get γ_b=1−Σ_aP_{ab}², then the exact flat core
  N^-3 Σ_{b,c} γ_b Σ_j P_{jc} |(U^g)_{bc}−(U^(g−1))_{b j}U_{jc}|²
  = N^-2(1+O(N^-1)).
  Without γ, summing over b removes the component along U^(g−1)e_j from the unit vector U^g e_c, giving N−S; γ differs uniformly from 1 by O(N^-1) and the remaining weight is nonnegative. There are exactly m² placements, hence O(N^-1) original band.
- y order B,A,C. Contact ids A_0=B_0=C_0=A_t=B_t=a and C_t=d. Both free loops d→a of length g. The A,B penult labels j,l must differ by the C mismatch; A and B compare one of j,l against the x/y outer predecessor. Summing d uses the same orthonormal columns U^(g−1); product of the two projections removing different j,l equals 1−P_{ja}−P_{la}. Sum P_{ja}P_{la} over j≠l and then all a. Exact flat core
  N^-3 [N−3ΣP²+2ΣP³],
  also m² placements and O(N^-1) original band.
If neither history has two contacts then at most two short contact edges can supply an incoming touch to three starts, so at least one uncovered start annihilates after J. When only x has two contacts, the other history must touch into A's start, exclusively the two cases in §§1–2. The word “coverage” refers ONLY to exact vertex touches/no common edges, not to arbitrary genuine positive-length overlaps. No claim is made for motifs with overlapping matched edges or arbitrary larger components.

Uniform error for all of the above: from the physical P powers, |P^(t−1)−J|∞≤Cρ^(t−3)/N by using the endpoint row/column ℓ² caps. After keeping just the 3 starts/ends (already identified by touches), three penults and ≤3 free predecessors, every other free interval is summed coherently as a unitary power entry of modulus ≤1. Replacing the 3 kernels by J thus costs at most C ρ^(t−3) N^6 per placement, by the deliberately crude maximum of 9 retained labels, all other entries ≤1, and 3 factors 1/N. This bound is uniform even at arbitrary m, since free power norms do not grow. K_0 sufficiently large makes the summed error O(N^-D) for any prescribed fixed D, both in the original compact band and in the Abel sum below. In the latter the m² placement factor cancels the m^-2 chosen weight and Σ_m m e^(-2sm/N)=O_s(N²). Although the raw sets of path PAIRS for different factorial diagrams can intersect, their different marked triples are counted exactly as distinct terms of that coefficient; none is silently asserted to force UNIQUE maximal marks in the pair.

## 4. The triangle's genuine fixed-height scalar Abel subtotal is bounded strictly positive

Apply the positive test m^-2 e^(-2sm/N) to the oriented triangle family (1), and take its real part or half its sum with its mirror. The prefactor m² cancels. Set r=e^(-s/N) and
  F(α)=N^-1 Σ_{m≥1} p_m r^m e^(imα),     F̃(α)=N^-1 Σ_{m≥1} D_m r^m e^(imα).
All g≥2 (u,v≥1) occur exactly, with m=g+3t; smaller g have no positive splits. The genuine scalar subtotal is
  e^(-6st/N) Re E_α F̃² conjugate(F̃)+O(N^-D).                    (4)
Orientation of the complex conjugation in (4) is immaterial after taking the real part. The actual matrix K is included; its effect is controlled below instead of silently set to zero.

With R=(I−r e^(iα) U)^−1, F̃−F=−r e^(iα) Tr(KR)/N. The physical coarse phase bound ([TRACE-113](fixed_kick_uniform_trace_bound.md) and the standard Erdős–Turán discrepancy bound) gives, uniformly in center, the number of eigenangles in an arc of radians radius u≤C N(u+1/log N). For each eigenphase distance d to the target center, the squared inverse denominator is ≤C_s[(s/N)²+d²]^−1. For d≤1/log N, at most C N/log N levels each cost O_s(N²), and outside the kernel is O(log² N) per level. Thus ||R||_F²=O_s(N³/log N) uniformly, and ||K||_F=O(N^-1/2) implies ||F̃−F||∞=O_s((log N)^−1/2). Since E|F|²=L_N(s), the difference in the mixed cubic expectations costs O_s((log N)^−1/2)(L_N(s)+1); the estimate follows by expanding the cubic difference and using the uniform bound on F̃−F and Cauchy–Schwarz. No a priori finite L_N limit was assumed.

The true Poisson density H=1+2Re F is nonnegative, E H=1, and E H²=1+2L_N(s). Pure positive-frequency products have mean zero, so Re E F² conjugate(F)=(E H³−3 E H²+2)/6. By Cauchy–Schwarz for H^{3/2},H^{1/2}, E H³≥(E H²)², giving
  Re E F² conjugate(F) ≥ L_N(s)(2L_N(s)−1)/3.                     (5)
For real s∈(0,1/2) the diagonal of the full Poisson difference measure already gives E H²≥[1+e^(-2s/N)]/[N(1−e^(-2s/N))]→1/s>2, so the RHS is bounded positively away from zero and dominates the K-error of order o(1)(L_N+1). The optional exact universal clock minimum L_N≥1/(e^(2s)−1) (TRACE-092) extends this strict positivity to every 0<s<(log 3)/2. This is a true physical signed leading-sized triangle subtotal for this Abel test, not a CUE assertion and not an assertion of its sign for compact ±weights. For the deterministic dimer+tail (2), its same m^-2 Abel subtotal tends exactly 1/(4s²), by Σ_{g≥2}(g−1) r^(2g)=r^4/(1−r²)².

Pure Haar-CUE benchmark for (1) with K set to zero as comparison only: E p_g conjugate(p_u p_v)=N+(N−g)_+−(N−u)_+−(N−v)_+ when g=u+v. This follows by expanding the CUE projection determinant to third order: the single multiplication trace is N, the three two-factor traces have counts (N−g)_+, (N−u)_+, (N−v)_+, and both cyclic three-factor counts are (N−g)_+ since their partial-sum range is g. Summation over positive splits is N(g−N)_+. Therefore the triangular pure-cubic Abel benchmark is e^(-6st/N) N^-2 r^(2(N+1))/(1−r²)²→e^(-2s)/(4s²). Its compact-band benchmark under original weighting is ∫ x²(x−1)_+ w(x)dx. These are comparison identities only: the exact physical D_j are not Haar p_j and no CUE mixed trace estimate on them has been assumed.

## 5. Exact discrete control and remaining obstruction

The [companion JavaScript replay](../../computations/verification/physical_size_three_maximal_match_flat_replay_2026-12-04.js) checks exact Gaussian-integer phases for U=H/sqrt2 with H=[[1,i],[1,−i]], hence P=J exactly. It merges the asserted t+1 pairs at each mark, retains the THREE independent literal predecessor mismatch conditions, and sums actual edge phases of all allowable assignments. For t=2..4, g=2..5 and all positive u,v of the two leading motifs, plus both full-touch cases, it checked 84 exact identities, 929,728 actual admissible assignments, and 72 nonzero outcomes. The triangle predicts 2^(3t−6) Tr H^g conjugate(Tr H^u Tr H^v) in the integer normalization multiplied by 2^m; the dimer-tail and full opposite are 2^(m−4); both-triple B,A,C has zero in this two-dimensional flat control. This is a finite check of signs, predecessor cuts and all short-gap cases, not a check of physical N asymptotics. The mathematical bounds use original physical flatness and mixing in addition to the unitarity identities.

These results show that connected components of size three cannot all be discarded as phase-decorrelated: (3) is deterministic on the original band, and (4) has a genuinely nonzero scalar cubic at fixed Abel heights. Existing all-order resummations of components only through size two do not evaluate either. But these are three-mark coefficients, not signed connected cumulants after the entire Boolean resummation, and cannot be summed with another overlapping mask to infer the final law. In particular no remaining ≥3 component, overlap drawing with more marks, or full signed plateau law is claimed closed.

Run `node computations/verification/physical_size_three_maximal_match_flat_replay_2026-12-04.js` for the finite check. The proof is analytic and not Lean-certified. For the distinct all-orders size-at-most-two subseries, see [the reverse-dimer resummation](physical_maximal_match_all_dimer_cluster_resummation_2026-12-04.md).
