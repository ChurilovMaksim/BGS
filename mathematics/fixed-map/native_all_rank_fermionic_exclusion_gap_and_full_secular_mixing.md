# All-rank fermionic exclusion gap and simultaneous raw secular mixing on the actual physical coordinate map

**Scope.** The unchanged original odd-dimensional physical unitary at the literal kick is used in its **physical position basis**. We obtain a rank-uniform singular gap for the exact exterior occupation compression, including macroscopic ranks k~N/2, and exponential raw trace mixing simultaneously in every rank at every positive Heisenberg band. This is actual matrix-coordinate determinant switching with repeated exact equality-of-occupied-subsets projections; it is not the unrestricted coherent trace. No independent physical phases are assumed or substituted at the pin. The bridge to the all-odd unmatched primitive term remains open.

## 1. Statement

For any N-dimensional unitary U, put P_ab=|U_ab|², J=11*/N, and suppose ||P-J||≤rho<1. On the k-subsets Omega_k of [N], let
\[
 Q_k(I,J)=|\det U_{I,J}|^2,\qquad J_k=\binom Nk^{-1}\mathbf1\mathbf1^*.
\]
This is doubly stochastic by the unitarity of V_k=∧^kU. Define F_l(k) to be the span of inclusion indicators f_I(S)=1_{I⊂S}, |I|≤l, with H_l(k)=F_l(k) ⊖ F_{l-1}(k), F_-1=0. The orthogonal levels exhaust all functions for 0≤l≤min(k,N-k). Both Q_k and Q_k* reduce these levels.

Let G=PP*, H=G-J. If G^L_ab≥1/(2N) for all a,b, the following bound holds for every k simultaneously:
\[
 \|Q_k|_{\mathbf1^\perp}\|^2\le1-\frac1{16L^2}.\tag{1}
\]
A stronger graded inequality applicable when rho is small is
\[
 \boxed{\quad\|Q_k|_{\mathcal H_l(k)}\|^2\le
             \frac{l-1}{N}+2\rho^2,\qquad 1\le l\le\min(k,N-k).\quad}\tag{2}
\]
Use the smaller of these and the trivial contraction. These inequalities are finite, with constants independent of k. For arbitrary fixed rho<1 one can choose L=O_rho(log N) by the one-body gap. If max P_ab≤C/N, choose a fixed L≥2 with C rho^{2(L-2)}≤1/2, since max G_ab≤C/N and
\[
 |(G^L-J)_{ab}|\le C\rho^{2(L-2)}/N.
\]
Indeed factor (G-J)^L between its first and last factors and bound each column norm of G-J by sqrt(C/N). Thus (1) is a dimension- and rank-independent gap for dense mixing U.

For the actual physical position basis along **all sufficiently large odd N**, FM-021 (position_chain_mixing.md, SHA acc979a4a6b8e4036ab0f317ac8fbbef630b792a16e01c76c80b982ee9005e2d) gives limsup ||P-J||≤10^-64; its §2 four-branch estimate and §4 give max P≤C/N (four_branch_parametrix.md SHA c696ebd39a52ca83205800a41fc30a9d570ebd3ed5dc96069f212948275600d7). Hence one may take rho=10^-63 eventually, and (2) gives norm squared ≤1/2+2rho² uniformly every 0<k<N. Separately in the exact kick-generator eigenbasis TRACE1363 gives a fixed rho<1 and TRACE1366 a polynomial entry cap (not assumed C/N there). The logarithmic-length form (1) applies to that basis, not automatically the constant-L conclusion.

## 2. Exact reduction by exterior and occupation harmonics

All subset function inner products are uniform probability inner products; scalar normalization does not change the subspaces or singular norms. On Omega_k represent f as the diagonal operator X_f in the standard exterior basis of V_k. For I of size l, the diagonal of V_k* X_{f_I} V_k at S is the inclusion probability
\[
 \sum_{T:I\subseteq T}|\det U_{T,S}|^2
  =\det[(U P_S U^*)_{I,I}]
  =\sum_{J\subseteq S,\ |J|=l}|\det U_{I,J}|^2.\tag{3}
\]
Here P_S projects on the occupied one-body coordinates. To see the first equality without any DPP premise on the physical eigenangles, V_k e_S is the normalized wedge of the k orthonormal columns Ue_s. The norm squared of successively contracting it by the l coordinate covectors of I is the left side in its standard wedge expansion (orthogonality of the remaining distinct complements); by the Gram determinant of their restrictions to the occupied column space it is the displayed determinant. Equivalently extend these covectors to an orthonormal coordinate basis and apply Cauchy-Binet to the resulting contraction. The second equality is ordinary Cauchy-Binet. Thus Q_k* preserves F_l, and using U* instead gives the same for Q_k. Both preserve each orthogonal harmonic layer. The filtration exhausts at min(k,N-k), since for k≤N/2 the degree k indicators are deltas, and otherwise products of 1−n_i over the complement of a fixed k-subset give deltas of degree N−k.

Write T_ab for the unitary operation of the transposition (ab) on subset functions. For real symmetric weights W let
\[
 L_W=\sum_{a<b}W_{ab}(I-T_{ab}).
\]
The complete graph Laplacian L_J has eigenvalue l(N-l+1)/N on H_l(k). Indeed for |I|=l,
\[
 N L_J f_I=l(N-l+1)f_I-(k-l+1)\sum_{a\in I} f_{I\setminus a}.
\]
This follows by summing f_{I-a+b} over b∉I and counting k−l+1 choices available at a subset containing I−a, minus the indicator of a∈S. Since L_J is self-adjoint and preserves the filtration, the leading coefficient gives the asserted eigenvalue on the harmonic quotient, hence on its orthogonal realization.

We will also need the exact equivalence between H_l(k) and H_l(l) as S_N representations. Temporarily use **counting** inner products on slices. Define the up operator U_r from r-sets to (r+1)-sets by summing over the removed element, and its counting adjoint D_{r+1}. Direct incidence counting gives
\[
 D_{r+1}U_r-U_{r-1}D_r=(N-2r)I.
\]
In particular H_l(l)=ker D_l, since range U_{l-1} is precisely the lower-degree span (the degree l−1 indicators already span all lower indicators on that slice; for l≥1 this follows by counting supersets of any smaller fixed set). If f lies in ker D_l, repeated up maps obey
\[
 D_{l+r}U^{r}f=r(N-2l-r+1) U^{r-1}f\quad (r\ge1),
\]
by induction from the commutator. For r≤N−2l their squared norm factors are strictly positive. Moreover for h in a lower top harmonic kernel, its up image is orthogonal to the up image of f on every common slice: move down operators to the lower-degree image until the higher kernel is encountered. Concretely, at slice k compare U^{k-l}f with U^{k-j}h for j<l; moving k−j down operators onto U^{k-l}f reaches D_l f=0. Inductively the lower-degree incidence ranges split as sums of these images; alternatively F_l(k)=range(U^{k-l} on l-sets), because each l-indicator is its corresponding delta image divided by (k-l)!. On the l-slice decompose into the orthogonal smaller harmonic images and ker D_l, inductively using range U_{l-1}. This proves H_l(k)=U^{k-l} H_l(l). After dividing by its explicit scalar norm multiplier (and converting counting to uniform inner products), U^{k-l} is a unitary isomorphism of these spaces. Up maps commute with every permutation, so this is a simultaneous intertwiner of **all** L_W, not just the complete graph.

## 3. Exact number-operator commutator, rank-independent gap

For a one-body vector v, n_v=dΓ(|v><v|) on ∧^k H is its fermionic number projection; for unit v it projects onto occupation of that mode. With the convention V_k* X_f V_k let v_i=U e_i. Normalized exterior HS norms satisfy the exact identity
\[
 \sum_i\|[n_{v_i},X_f]\|_2^2
 =\sum_{a<b}G_{ab}\|(I-T_{ab})f\|^2
 =2\langle f,L_G f\rangle.\tag{4}
\]
Indeed the only offdiagonal entries of n_v replace exactly one occupied b by an unoccupied a, with modulus |v_a conjugate(v_b)| (normal-order CAR sign cancels in square). On each unordered pair ab we count each directed source subset once, exactly the difference norm in (4), no extra multiplicity. Since sum_i |U_ai|²|U_bi|² = (PP*)_ab this proves the formula. The diagonal commutator is zero.

If f∈F_l(k), X_f is a degree≤l polynomial in the standard commuting number projections. Under V_k* conjugation each of these becomes another one-body number operator. Each factor changes at most one label, so the exact matrix entries of Y=V_k*X_f V_k vanish if |S△T|>2l. This holds for products (the triangle inequality for symmetric difference across their intermediate subsets) and linear combinations; no orthogonality or semiclassical approximation is used. Conjugate the left side of (4) by V_k to standard number operators. The sum of squares is exactly
\[
 \binom Nk^{-1}\sum_{S,T}|S\triangle T|\,|Y_{ST}|^2
 \le2l\,\|Y-\operatorname{diag}Y\|_2^2
 =2l(\|f\|^2-\|Q_k^*f\|^2).\tag{5}
\]
Thus a high harmonic exclusion energy, linearly growing in l, cancels the l-body combinatorial factor. The high degree projector is never estimated by its dimension.

For (1), take a length-L Markov path x_0,...,x_L with transition G and stationary uniform starting distribution. Erase loops to a simple path between its endpoints; their transposition is a product of the edge transpositions going forward along the path and backward excluding the last edge, length≤2L−1. For a closed endpoint the transposition is identity. Unit-norm product telescoping and Cauchy give
\[
 \|(I-T_{x_0 x_L})f\|^2
 \le4L\sum_{t=0}^{L-1}\|(I-T_{x_t x_{t+1}})f\|^2
\]
(where equal-endpoint loops cost zero). Proof of telescoping: write I−A_1...A_j as the sum of prefix products times I−A_s, all applied to the same f. Average over stationary paths. The endpoint law is G^L_ab/N≥1/(2N²) and each edge marginal is G_ab/N. This yields L_J≤8L² L_G as quadratic forms, with the same factor for unordered rather than ordered pairs. Combined with complete graph eigenvalue l(N-l+1)/N≥l/2, (4),(5) give loss at least ||f||²/(16L²) on H_l. Sum the orthogonal reducing layers to get (1).

For (2), H=G−J is positive semidefinite with ||H||≤rho² and zero row sums. On the **l-subset** slice consider the hard-core symmetric compression B_H of the selfadjoint tensor sum Σ_{j=1}^l H^[j] to orthonormal symmetrized distinct-label tuples. It has B_H≤l rho² I by orthogonal compression; direct matrix entries have diagonal sum_{a∈S}H_aa and a one-replacement entry H_ab, with no factorial multiplier, since each ordered tuple in the normalized symmetric vector has exactly one matching originating tuple and replaced slot. By the zero row sums,
\[
 L_H=\operatorname{diag}\big(-\mathbf1_S^*H\mathbf1_S+
                        \sum_{a\in S}H_{aa}\big)-B_H
 \succeq -2l\rho^2 I.
\]
Here ||1_S||²=l and H_aa≥0; the comparison is on the whole l-slice. The unitary harmonic up intertwiner of §2 brings the same lower bound to H_l(k). Add L_J, then apply (4),(5) and divide by l>0 to obtain (2) for Q_k*, hence for Q_k on its reducing layers. This avoids any assumption of an entrywise lower bound for P or G. It is independent of the path comparison proof and useful for the actual very small physical-position rho. For k=0,N there is only one state, Q_k=J_k=1.

## 4. No exponential trace-rank loss: a block determinant identity

Now use max P≤C/N (in particular the actual physical coordinate case), dimensions N→∞ and fixed rho<1. Let B be the Hermitian unitary
\[
 B=\begin{pmatrix}0&U\\U^*&0\end{pmatrix}
\]
on 2N coordinates. Its principal subset S=I ⊔ (N+J) has zero determinant unless |I|=|J|=k, by rank of rectangular offdiagonal blocks. In the equal size case its determinant is (-1)^k |det U_{I,J}|²; empty case one. Thus with **ordinary**, not normalized, matrix HS norm,
\[
 \boxed{\sum_{k=0}^N\|Q_k\|_{HS}^2
        =\sum_{S\subseteq[2N]}|\det B_{S,S}|^2.}\tag{6}
\]
The audited TRACE1412 annealed principal minor theorem (native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md, SHA 6cabb19f8ea97f56a19cc98c1682661c89bbb98baf7aecbe16aca58da486e50f, equations (1),(2)) is for **arbitrary** unitary matrix sequences with max squared entry tending to zero, polynomial rate for its quantitative bound. No stochastic gap, oddness or physical provenance required for that theorem. B is a genuine unitary dimension 2N with max squared entry≤C/N. Thus the logarithm in (6) is O(N(loglog N)^2/log N)=o(N). This is collective determinant cancellation before estimating the rank costs: the full signed minors are squared only after their antisymmetric sums, not termwise.

With sigma<1 from (1) (or the improved physical (2)), constants reduce Q_k. For m≥2,
\[
 |\operatorname{Tr}Q_k^m-1|
 =|\operatorname{Tr}(Q_k-J_k)^m|
 \le\sigma^{m-2}\|Q_k-J_k\|_{HS}^2.
\]
This is Schatten Hölder (isolate two HS factors and the remaining operator factors), not an assumption of normality. The sum of the HS squares on the right is bounded by the left side of (6), because the rank-one constant projection is orthogonal in HS to Q_k−J_k. Therefore
\[
 \sum_{k=0}^N|\operatorname{Tr}Q_k^m-1|
 \le \sigma^{m-2}\exp[O(N(\log\log N)^2/\log N)].
 \tag{7}
\]
In particular for **every** fixed a>0, uniformly for m≥aN this is O_a(e^{-c_a N}). More generally m≫N(loglog N)^2/log N suffices. There is no exponential dimension factor for a high exterior rank; no k! factor or fixed-degree limit. The simultaneous raw trace conclusion applies at every positive Heisenberg time to the actual physical-position U for all sufficiently large odd N. In the generator eigenbasis the polynomial cap still supplies (6) and its subexponential estimate, but (1) with L=O(log N) has a shrinking gap; we do **not** infer (7)'s exponential Heisenberg conclusion in that basis.

## 5. Exact secular Gram interpretation and the missing unmeasured bridge

The original Q_k is the equality-of-occupied-subsets compression of Ad(V_k) at a **single time**; its powers count closed determinant paths with the same subset on both shores at each time. Thus (7) evaluates their complete simultaneous signed determinant sum (products of full minors taken before modulus).

For example, conditionally fix the actual U and draw auxiliary independent phase torus masks D_1,...,D_m, one per **time** with independent uniform diagonal phases in the same position basis. Put W_m=D_m U ... D_1 U. Exterior occupation phases multiply by the product of the selected k phases. Exact Fourier orthogonality at each time gives
\[
 E\big[\operatorname{Tr}\wedge^k W_m\,
       \overline{\operatorname{Tr}\wedge^l W_m}\big]
 =\mathbf1_{k=l}\operatorname{Tr}Q_k^m .
\]
Unequal k,l vanish already under a common scalar phase; otherwise literal coordinate Fourier integration selects the same occupied subset at each date. Consequently the entire secular-polynomial covariance of this **auxiliary masked evolution** equals the finite CUE secular covariance+O_a(e^{-c_aN}) uniformly for |z conjugate(w)|≤1 and m≥aN. The determinants themselves are not independent. There is no identification of these refreshed masks with either the literal fixed kick or the one common uniform origin of BGS.

For the unmeasured map the propagation on End(∧^k H) is unitary; deleting the subset equality projection recovers its full trace, not a contraction. Cross-color LGV switching does not preserve the weight U_{ij} versus its conjugate under exchange of unconstrained tails. Particle-hole complement moves a finite **numerator** exterior to the same orientation but not the full bosonic inverse determinant; outside-disk continuation changes the coefficient extraction. Even the exact wedge/number-operator contraction is an intertwiner, so without the actual equality mask it supplies no loss on a surviving nontrivial representation. Neither the full TRACE2464/65 primitive matched Schur/triangular identities nor the rank-uniform bound above identify dense geometrical primitive unmatched pairs with these monitored physical subset histories. We have no such bridge. In particular no estimate on actual J₂, the unmeasured V, or Sine₂ is claimed. This is a dimension-uniform fermionic occupation-mixing theorem, not an all-rank assertion for bosonic symmetric or arbitrary hook representations.

All algebraic harmonic/exclusion ingredients are proved here; no priority claim for standard CAR, Cauchy-Binet, or Johnson scheme. Analytic inputs are precisely the cited previously audited native flatness, singular gap and TRACE1412.
