# Depth-rank deletion further improves the actual native all-fixed-order Cayley window

**Registry:** BGS-TRACE-2004. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native scope and result.** Retain N=41^n, M_N the native zero-character bare unitary, A_N the actual unchanged Hermitian kick, U_N(t)=exp(iNtA_N)M_N, and u=N²|t|. For each fixed k≥2, every fixed compact Lipschitz or hard finite rectangle common-origin kth factorial local test transfers to the exact bare arithmetic cluster law uniformly on any window
\[
                    0\le u\le b_N=o(N^{1/3+1/(6k)}/\log N).   \tag{1}
\]
For k=2 the global canonical weighted squared trace scalar V_N also transfers to its bare non-CUE value in this window. This gives the same canonical exponent 5/12 and third-order exponent 7/18 as the preceding cubic stationary phase improvement, removes its extra logarithm for fourth order, and enlarges its windows at every k≥5. In particular **all fixed local factorial orders** of the actual native common-origin spectrum retain the precise arithmetic cluster hierarchy simultaneously whenever limsup log(1+b_N)/log N≤1/3, a stronger genuinely polynomial super-Planck window. This is separate convergence for each fixed order test, not a growing-order theorem. The larger weak-only window u=o(√N/log N) remains valid; no fixed literal τ inference.

## 1. Sparse source teeth and nearest-tooth rank deletion at one cut

Use the preceding three exact native Cayley results: summed L¹ cut bound, depth-resolved gap/block mass and pole-inclusive neighborhood/gap count transfer, and improved cubic stationary phase block mass. Their notation is p=41, T=5N/41, a=N/T=41/5, P_l the bare spectral tooth projectors (l∈Z/T), E_r the position valuation-depth projector (0≤r≤n), P_{l,r}=P_l E_r, each of rank at most eight including the extra singleton. In each depth r<n, P_{l,r} is nonzero only at the arithmetic subgrid l=0 mod p^r: the eight clocks have period T_r=5p^{n-r-1} and eigenangles on that subgrid of the full T circle. At r=n only l=0 occurs. The common rotation of all eigenangles does not change this grid relative to the tooth labels.

In the split basis, all literal Weyl translations are units, giving the Hermitian depth decomposition
\[
 L_0=E_0 A_NE_0,\qquad L_r=A_NE_r=E_0 A_NE_r\ (1\le r\le n),
 \qquad A_N=L_0+\sum_{r=1}^n(L_r+L_r^*).                     \tag{2}
\]
For each r the squared Frobenius mass m_{ll'}^{(r)}=||P_l L_r P_{l'}||HS² has the proven cubic character bound
\[
 m_{ll'}^{(r)}\le C M_r,
 \qquad M_r=p^{-r}p^{-2(n-2r)_+/3}.                           \tag{3}
\]
The unnormalized Frobenius convention is important.

Fix 0<ε<min(1,a/8) and either sign of the preceding Cayley cuts θ_j^±=θ_j±2π ε/N. Let g(k)=|cot(π(k/T±ε/N))| and L_ε=ε^-1+log(2N). Then g is nonnegative, |D(θ_j^±)|^{-1}=Σ_l g(j−l)P_l, with D the bare diagonal tangent pencil. We have Σ_k g(k)≤CN L_ε and Σ_k g(k)²≤CN²(1+ε^-2). For each j and each r<n, choose one nearest source tooth l_{r,j} among the subgrid {l: p^r|l} to the actual cut in circular grid coordinates j±ε/a. If there are ties choose either. Put R_{r,j}=P_{l_{r,j},r}; choose the singleton projector for r=n. The rank of every R_{r,j} is at most eight. These projections commute with D and with the E_r. On the remaining r-source grid the improved harmonic estimate is
\[
 \sum_{\substack{l'\in\mathbb Z/T,\ p^r|l'\\l'\ne l_{r,j}}}g(j-l')
                                   \le \frac{CN}{p^r}\log(2N),  \tag{4}
\]
uniformly in j,r,ε; the singleton r=n leaves an empty sum. To see it, the source subgrid has spacing p^r in the T circle, and at most one nearest tooth has been removed. The next closest tooth is at distance at least p^r/2, even at a tie. More generally the kth next candidate on either side is at distance at least c k p^r in centered circular grid distance. The inequality |cot(π x)|≤C/dist(x,Z) on the circle, applied here with x=(j−l'±ε/a)/T, and a harmonic sum over at most T/p^r candidates give (4). This is an exact deterministic sparse-grid estimate, irrespective of how close the cut is to the removed tooth.

Decompose the Hermitian A_N for this cut into A_near+A_far as follows. In L_0 keep (I−R_{0,j}) L_0 (I−R_{0,j}) as the far part, and put the rest in the near part. The removed part R_{0,j}L_0+(I−R_{0,j})L_0R_{0,j} is Hermitian and has rank at most twice rank R_{0,j}. For r≥1 keep L_r(I−R_{r,j}) and its adjoint in the far part, moving L_r R_{r,j} and its adjoint to the near part. At r=n all of it is near. The two parts are Hermitian, and
\[
                   \operatorname{rank}(A_{near})\le16(n+1).   \tag{5}
\]
They need not be spectral compressions of A_N; the rank statement is purely at that cut. The far parts from different depths and adjoints remain orthogonal in every bare spectral block Frobenius inner product, even after weighting by |D|^-1/2 on both sides, since the depth projections commute with D and mark disjoint row/column annuli. The far L_0 part deletes some rows as well as columns, which only helps its nonnegative block mass. Thus (3),(4) and Σg bound its total **weighted** Frobenius square:
\[
 \begin{split}
 \||D|^{-1/2}A_{far}|D|^{-1/2}\|_{HS}^2
  &\le C N^2 L_\epsilon\log(2N)\sum_{r=0}^{n-1} M_r p^{-r}\\
  &\le C N^{4/3}L_\epsilon^2.                                \tag{6}
 \end{split}
\]
Indeed one sums all target teeth weighted by g, and only the sparse far source teeth, using (4) and (3). The sum of both reciprocal adjoints is bounded by the same expression since the weights are real and identical on both sides. For r≤n/2, M_r p^-r=N^{-2/3}p^{-2r/3}; for r>n/2 it is p^-2r. The total is ≤C N^-2/3 by summing two geometric series. This is the reason no factor n is lost in the far Frobenius bound. Equations (5),(6) require no actual perturbed spectral flatness or uniform microlocal count bound.

## 2. Rank plus Frobenius at one cut, then all cut-defect moments

Write δ=Nt and X=tan(δ A_N/2), E=X−δ A_N/2; on all considered windows δ→0 uniformly. The Cayley congruence at the cut gives J=sgn D and B=|D|^-1/2 X |D|^-1/2. With B=B_near+B_far+B_E according to the depth deletion above (with δ A/2) and the correction, |D|^-1/2 is invertible since cuts are neither bare zeros nor poles. The earlier finite inertia rank argument gives
\[
 \begin{split}
 D_j^\pm&:=|n_-(J-B)-n_-(J)|\\
 &\le \operatorname{rank}(B_{near})+\|B_{far}+B_E\|_{HS}^2\\
 &\le C\bigl[n+1+u^2N^{-2/3}L_\epsilon^2
                     +u^6N^{-3}(1+\epsilon^{-2})\bigr].       \tag{7}
 \end{split}
\]
For the first line bound the change from adding B_near by its rank (rank≤16(n+1)), then use the exact Hermitian eigenvalue truncation at absolute threshold one for the remaining perturbation. Thus the far perturbation need not be small in operator norm for this estimate. The second line uses (6) multiplied by δ² (since δ²N^{4/3}=u²N^-2/3), and the previous **sum** bound for the correction ||B_E||HS² summed over all cut positions ≤C u\({}^{6}\)N^-3(1+ε^-2), which also bounds any one nonnegative correction. Constants uniform in the cut and depth. The strict negative inertia convention accommodates zero eigenvalues at the actual cuts.

Independently the original summed Cayley theorem gives, for each sign,
\[
 \frac1N\sum_j D_j^\pm
    \le C\left[u^2L_\epsilon^2/N
                         +u^6N^{-4}(1+\epsilon^{-2})\right].    \tag{8}
\]
Combine maximum and mean for the positive integers D_j^± to get
\[
 ||D^\pm||_{k,N}^k\le C_k\left[n+1+u^2N^{-2/3}L_\epsilon^2
                                 +u^6N^{-3}(1+\epsilon^{-2})\right]^{k-1}
                   \left[u^2L_\epsilon^2/N+u^6N^{-4}(1+\epsilon^{-2})\right].  \tag{9}
\]
For each fixed ε and fixed k≥2 on (1), the correction terms are negligible uniformly: the largest exponent of u considered is 5/12, so u\({}^{6}\)N^-3=O(N^-1/2). Also the mean correction term is at most a constant times u² L_ε²/N because its ratio is bounded by C_ε u⁴/N³→0 (at u=0 everything vanishes). Expanding the fixed power via the elementary sum-power inequality reduces (9) to
\[
 ||D^\pm||_{k,N}^k\le C_{k,\epsilon}\left[
    (\log(2N))^{k-1}\frac{u^2 L_\epsilon^2}{N}
   +\frac{u^{2k} L_\epsilon^{2k}}{N^{1+(2/3)(k-1)}}\right].     \tag{10}
\]
The first term tends to zero because u=o(N^{1/3+1/(6k)}/log N) with exponent≤5/12<1/2. The second tends to zero by the exact equality [1+(2/3)(k−1)]/(2k)=1/3+1/(6k). This proves the desired uniform cut moment bound for each fixed ε. For windows with limsup log(1+b_N)/log N≤1/3, the margin 1/(6k)>0 for each fixed k ensures (1); equivalently the maximum (7) is subpolynomial and its normalized mean (8) is N^-1/3+o(1).

## 3. Exact arrival count and factorial/canonical readout

Apply verbatim the pole-inclusive half-open count identity of the preceding depth theorem (12)—valid even when an actual eigenvalue equals a bare antipodal pole—and its cut comparisons (15). The original bare near-tooth count is r_l and each bare intertooth gap count is zero. Thus both the near-tooth count discrepancies and the actual arrival counts in all complementary gaps have normalized L^k bounded by C_k(||D^-||_{k,N}+||D^+||_{k,N}), tending to zero at fixed ε. Matching min(actual count,r_l) labels to each bare tooth moves those good labels by at most ε in unfolded turns. The source and destination unmatched bad bin vectors have normalized L^k tending to zero by exactly the disjoint-region occupancy estimate (16) of that theorem, including all gap arrivals. Bare source occupancies have every fixed finite moment by the exact arithmetic depth formula; good destination occupancies are bounded by the fixed-radius convolution of the source since good displacements≤ε<1. Hence bad-containing terms vanish by local Hölder/Young; good-only compact Lipschitz differences and hard rectangle boundary-origin strips have O_f(ε) bound by source local kth moments. Let ε↓0. This transfers local factorial tests, not merely weak laws or count expectations. For k=2 the global Fourier pair canonical estimate separately uses its summable absolute/derivative kernel at both endpoints as in §5 of that theorem; it too gives limsup O(ε) plus vanishing bad term. Thus canonical and all stated local limits follow with their respective windows, no destination count assumption or weak-to-moment inference. All fixed k may be taken separately on the polynomial 1/3 window; the exact cluster factorial limit is the bare arithmetic one defined in the previous all-fixed bare theorem. No fixed nonzero τ assertion follows.

**Dependencies and verification boundary.** Exact split depth decomposition and Cayley cut/pole/arrival readout of the preceding depth-resolved theorem; normalized summed L¹ from the preceding weak Cayley theorem; improved primitive cubic character mass from its cubic stationary phase companion; canonical summable pair estimate TRACE1977/1984 and exact arithmetic cluster law companion. The new ingredient is the sparse-depth nearest-tooth rank deletion at each cut plus the positive maximum/mean moment bound. No external theorem beyond those maintained results and finite Hermitian inertia rank/HS inequalities already proved. Independent analytic review, finite combinatorial/numerical and Lean constituent checks separate. Literal BGS remains open.
