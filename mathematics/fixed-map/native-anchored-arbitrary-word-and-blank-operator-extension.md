# Anchored winding operators: arbitrary-word and old-blank deletion; odd obstruction after both

**Companion to BGS-TRACE-1775.** Unwrapped endpoint seam guard and operator signed deletion after both families.

**New scoped extension of the two independently reviewed mechanisms.** Use the exact anchored operator Fourier resolution \(\mathscr L_a\) of `unshadowed-odd-winding-operator-obstruction.md` SHA ffc122f082141efe77855f30cdd54c42413420dc1013403572699c6f73940921 and the arbitrary narrow-word block signed union proof `arbitrary-word-block-signed-union.md` SHA 3a42e1843cb8fcb2b47309777a578e5a03108d995eda718fd9959457eab160a1. The endpoint guard below is essential: a matrix entry with input/output labels not equal has an unwrapped terminal mark of size O(N), so its lift is not an ordinary closed unmarked recurrence. No cyclic permutation of the anchored physical expression is assumed. The conclusions concern operator sums whose ordinary traces equal the true scalar sums, not a scalar lower bound.

## 1. Statement

Under the arbitrary disjoint-block library hypotheses in the cited proof (with its precision constants adjusted), write U for its once-counted nonzero selector and B_0 for the original old cyclic zero-digit-run family with length ceil(C'_D log(2N)). Uniformly in canonical m and every physical character χ_0:
```
|| Σ_{a∈U} χ_0(a) L_a || = O_D(N^-D),
|| Σ_{a∈B_0} χ_0(a) L_a || = O_D(N^-D),
|| Σ_{a∈U∩B_0} χ_0(a) L_a || = O_D(N^-D).
```
The same holds for U∪B_0 and U\B_0 by exact inclusion-exclusion. One may include any of the rational-shadow libraries of TRACE1702 in the enlarged U by the ordinary block restriction procedure of the arbitrary-word proof (with adjusted constants), so the conclusion can remove those shadows as well as arbitrary high-conductor words. Alternatively add any separately bounded rational-shadow operator union only with an explicitly controlled intersection or via inclusion in U; no operator-subset monotonicity assumed.

Let χ_y be the fixed half-character y=(1/2,0), and set
```
O_m=Σ_{a∉U∪B_0, χ_y(a)=−1} L_a .
```
On at least one of each two consecutive canonical clocks,
```
||O_m||op ≥ c,       ||O_m||_{S2,avg} ≥ c,       ||O_m||_{S1}≥c' N²
```
for fixed positive constants, allowing any permitted libraries at each clock. This is a genuine lower bound on the signed **operator residual after both deletion mechanisms**, no longer only the rational shadow complement. Its ordinary trace is precisely the corresponding scalar signed odd-winding subtotal; no lower bound for that scalar is obtained.

## 2. Anchored seam and common projections

Fix input d/output d' in the actual finite one-copy ordinary Weyl basis, use the unwrapped mark k=d−d' and the scalar entry f_{d',d}(χ)=e(k·z)<e_{d'},Q_z e_d>. This is the matrix entry of a unitary-valued physical characteristic function after actual deck diagonal gauge (as in cited pinned theorem §1). A cut branch's Fourier phase is e(N b·z), b=[ν+k+(A^m−I)d]/N integral, where ν=sum A^{m−1−j}v_j is the total transported raw innovation. A prescribed direction a selects b congruent κ=J(L^m−I)a_0 modulo (A^m−I)Z², so relift d by the unique N-integral translate enforcing equality. This changes no physical finite coefficient. Using rounded affine carrier b_j=round(NJ a_j) and c_j=NJ(a_j−L^j a_0)−b_j gives
```
ell_j=w_j+c_j, ell_{j+1}=A ell_j+v_j+E_{j+1}−A E_j, ell_m+k=ell_0,
E_j=NJ a_j−b_j.
```
The forced periodic bulk has |ell|_*≤2(J_cut+4). The seam impulse k has |k|_*≤N−1 and contributes at date j at most (N−1)(λ^-j+λ^-(m−j))/(1−λ^-m). This follows by stable-forward/unstable-backward geometric series for the additional periodic forcing at the seam (use actual unwrapped mark). Fix r_τ independent of N with 4λ^-r_τ≤τ. At every retained date r_τ≤j≤m−r_τ the extra bound is ≤τN, hence
```
|ell_j|_*≤2(J_cut+4)+τN.
```
The physical ordinary label is congruent to b_j+ell_j, not bare ell_j. Choose all retained projection sites inside this fixed seam guard.

For arbitrary-word blocks trim r_τ+O(1) from both ends of a block if necessary, leaving ≥H−2r_τ−O(1) edges, and keep disjoint projection sites. With J_cut≤241τN in the new-dominant regime of the original proof, the added impulse is far below the fixed narrow aperture margin:
```
dist∞(d_physical/N,J c_s)≤ρ_a+(√2(2(J_cut+4)+τN)+2)/N<.001.
```
Thus every term of the **specified entry** in its selected Fourier mask survives the same assigned-cell projection schedule, just as in the unmarked proof. The actual scalar endpoint e(k·z) is unimodular; projection and terminal extraction cost no more than one for this matrix entry (the prior bound N² is more than sufficient). Since the true scalar/traceless lanes reduce all steps/gauges, if either d or d' is zero the nonzero Fourier coefficients at issue vanish exactly. All remaining entries are estimated solely in the traceless incoming/propagating lane. The arbitrary-center cut gauge telescopes as already proved and genuine TRACE1703 traceless norm bound remains uniform. The fixed seam trim only changes its exponential by an immaterial constant.

For old zero-digit blank windows use the old two-ended logarithmic trim to force |NJ a_j|_*<1/2 on all retained sites (can increase the fixed trim so both coordinate rounding errors yield b_j=0). Intersect with the seam-guard interval. At most one cyclic blank wraps the actual cut; on a wrapped or endpoint-near blank choose the longer surviving ordinary subblock. After sufficiently long C'_D logN initial blank length all selected disjoint blanks retain at least one ordinary subblock of B_0length/3 edges, because the two logarithmic endpoint trims plus fixed r_τ are small relative to length. In particular no rotation of the anchored trace is made. On these retained sites b_j=0 and the actual finite ordinary residue has its representative in
```
|w|_* ≤ 2(J_cut+4)+τN ≤ R' := 3(J_cut+4),
```
since J_cut≥240τN. In the old-dominant regime J_cut<N/100 with C'_D sufficiently large. The no-modular-alias margin across two such ordinary labels is
```
||w'−Aw−v||∞ ≤ √2(7R'+J_cut)<N
```
eventually. Thus the original exact zero-deck clean finite step comparison and dyadic weighted contraction apply with this slightly enlarged aperture R', still retaining all physical coefficients and ordinary Weyl phases. For nonzero winding there is no scalar contribution; for this entry scalar entries are separately zero whenever a≠0. Undo the dyadic weight only at the two ends of each clean block, costing (8R')^8 per block; block norm ≤(8R')^8·8^(-B_0length/3) (as in winding source / TRACE1702). All remaining factors contract up to the total-jump uniform tail, and the unimodular endpoint phase untouched.

## 3. Exact unions and final operator norm

For U alone use the q-block/cell disjointification and q-adaptive cutoff in the arbitrary-word proof. The preceding support implication holds for each specified endpoint (no need one simultaneous seam mark across all entries). Number/count and Wiener-norm bounds independent of endpoints, so every anchored entry of the complete selected signed sum is O_{D'}(N^-D') with arbitrary prescribed precision D'. For B_0 alone use the original blank entrance inclusion-exclusion with r-adaptive cutoff and the preceding clean block comparison at R'. The enlarged polynomial aperture factor and fixed seam trim are absorbed by the same sufficiently large blank-length coefficient. For U∩B_0 use the exact two-family expansion, with cutoff J_qr proportional to 240τN+K[(q+1)Λ+r log N]; if the arbitrary-library budget qΛ dominates, insert only its disjoint blocks and use J_qr≤241τN; if old blank budget dominates, insert only the old clean blocks and use J_qr<N/100. All intersection mask costs paid with the dominant budget; true cutoff error paid before projections. This is exactly the two-family proof already written for scalar traces, now at each anchored endpoint with the necessary seam margin. There is no multiplication of norms of overlapping unlike blocks. A single final matrix row bound costs at most N², turning entrywise O_{D+2}(N^-D-2) into op-norm O_D(N^-D), uniformly all χ_0. Precision adjustment decreases σ_D or increases H constants as needed. This proves all three assertions and their signed union/difference.

## 4. Residual unitary obstruction

Finite Fourier inversion on the anchored matrix function gives sum L_a=Q^m at χ=1 and sum χ_y(a)L_a=H_y^m at the fixed physical half shift, with H_y=diag(e(d·y))^* Q(y) diag(e(d·y)), as in the cited odd proof. Thus
```
O_m=1/2 (Q^m−H_y^m)+O_D(N^-D)op .
```
The error is half the difference of the two bounded full-deletion sums at χ_0=1 and χ_y, not a bound asserted on an arbitrary signed subfamily. The true one-step robust seam sign gives ||H_y−Q||_{S2,avg}≥c_0 and op norm≥2−o(1): for initial label box d_1/N∈[1/4,3/10], d_2/N∈[0,1/20], both output wraps q=(1,1) under every actual Taylor-cut innovation, so H_y^cut e_d=−Q^cut e_d; ||(H_y+Q)e_d||≤2ε and unitarity yields ||(H_y−Q)e_d||≥2−2ε. The box contains ≥N²/1000 labels. Unitarity inequality ||H_y−Q||≤||H_y^(m+1)−Q^(m+1)||+||H_y^m−Q^m|| holds in both norms. Hence at least one of every pair has residual normalized S2 and op norms bounded below. Also ||O_m||op≤1+o(1), so its ordinary S1≥||O_m||S2²/||O_m||op≥c' (N²−1). All selected a are nonzero odd so their scalar line vanishes exactly. None of these lower bounds forces a signed scalar trace lower. The same natural anchored operator is provably large after strictly expanded actual coherent deletions; a trace-sensitive argument remains necessary for the pin.
