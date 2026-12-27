# Two-sided near-volume conditional ball bounds by explicit homoclinic covering nets

**Companion to BGS-TRACE-1819.** Uniform lower conditional mass c r^{2(k−1)+2Σ oscψ_i/H} at all fibre centers via exact homoclinic covering net and Gibbs vertical translation comparability. Combined conditional bounds give full support and pointwise dimension squeeze; no exact dimension/AC/quantum-gap claim.

**Geometric companion** to `native-gibbs-homoclinic-conditional-frostman.md`, exact SHA256 `495c1475037856230b6768678f3ad514a64d21d4aecaae2278f75706edeb55c3`. The primary proof gives uniform upper conditional Frostman by separated homoclinic translations. Here an explicit *covering* net gives the converse lower mass bound. Both estimates hold for the exact conditionals on the same full-measure set of factor points, all centers at once. No new quantum spectral-gap implication asserted.

## 1. Statement

Use the primary's hyperbolic L∈SL(2,Z) with positive real eigenvalues λ>1, λ^-1, irrational eigenspaces, H=log λ. For fixed k≥2 Gibbs measures μ_i, fixed Hölder potentials ψ_i of oscillations Δ_i, and signed sum factor S(x)=Σ ε_i x_i with exact conditional measures κ_t, define

  D_0=2(k−1),  A=(2/H)Σ_i Δ_i.

Then for σ=S_*(⊗μ_i)-almost every t, every center z in the k−1 free-coordinate product torus, and all 0<r≤r_0,

  **c r^{D_0+A} ≤ κ_t{dist_max(π_free x,z)≤r} ≤ C r^{D_0−A}**      (1)

when D_0>A; otherwise the same lower bound holds and upper one is merely trivial after constant adjustment. The upper bound and conditional comparison of all vertical homoclinic shifts were proved in primary source; we prove lower bound here. Constants independent of t,z,r. In particular every conditional measure on this full σ-measure set has full support on its exact additive fibre, and all pointwise upper/lower local dimensions are squeezed between these two exponents (when D_0>A), no assertion exact dimensions or absolute continuity. For the actual native Gibbs μ and k=2, both exponents are extremely close to 2 with explicit oscillation bound as in the primary. This theorem concerns additive-fibre geometry under exact disintegration; no BGS or extra quasimode inference.

## 2. Height-M covering net of homoclinic points

Let q_0=tr L>2, Δ=q_0²−4>0 (nonsquare, since otherwise q_0²−r²=4 in integers implies r=0,q_0=2). Put C=q_0 I−2L, integer matrix. The characteristic relation L²−q_0 L+I=0 gives C²=Δ I, and tr C=0, hence det C=−Δ (eigenvalues ±√Δ, or direct 2×2 determinant). The stable projection is exactly

  Π_s=(λ I−L)/(λ−λ^-1)=I/2+C/(2√Δ).

For u∈Z² define m=2 adj(C) u, where adj(C) is the integer adjugate. Then m/2=adj(C)u is integral and C adj(C)=det(C) I, hence

  z_m=Π_s m mod Z² = −√Δ u mod Z² .                              (2)

Moreover |m|∞ ≤C_L |u|∞. Thus the family of height-O(M) homoclinic translations contains a product grid of independent circle rotations by the fixed irrational α=√Δ. This does not claim uniform distribution; we need only a covering net.

Here is the quantitative elementary net bound. For M≥2, Dirichlet pigeonhole on fractional parts {jα}, 0≤j≤M gives 1≤q≤M and integer p with |qα−p|≤1/M. Divide p,q by their greatest common divisor to get coprime p',q', still 1≤q'≤M and |q'α−p'|≤1/M. For every integer q'≥1 and p' with this small error, |Δ q'^2−p'^2| is a nonzero integer (α irrational). Because |p'|≤α q'+1,

  |q'α−p'| = |Δ q'^2−p'^2|/|q'α+p'| ≥ c_α/q'.                   (3)

For α>0 and the stated small error denominator nonzero; the same bound follows from |q'α+p'|≤C_α q'. Thus **reduced** q'≥c_α M, not just unreduced q. The points j p'/q' mod1, j=0,…,q'−1, are exactly the q'-uniform circle grid. Each jα differs on the circle from the corresponding grid point by ≤j|α−p'/q'|≤1/M. Hence {jα mod1:0≤j<M} is a C_α/M-net by nearest uniform grid point (distance at most 1/(2q')≤C/M). The same holds for −α. Apply this independent net in both coordinates in (2), and take products for k−1 free coordinates. We obtain a net of max radius C_k/M, with at most M^{2(k−1)} translations ((z_{m_1},…,z_{m_{k−1}})), all indices |m_i|∞≤C_L M. Complete each with m_k=−ε_k Σ_{i<k}ε_i m_i, still O_k(M), preserving the exact signed sum.

## 3. Cover and conditional lower mass

On the single full σ-measure set from the primary proof, all exact countably indexed vertical joint translations T_{mathbf m} compare κ_t and their translate by factors ≤C_k(1+M)^A in both directions for |m_i|≤C_k M. This is the primary equation (11), with the fixed C_k height absorbed in constant. For an arbitrary center z and radius r, choose M=ceil(C'_k/r) sufficiently large so the above net radius ≤r/2, M comparable to r^-1. The translates by the net of the product-max ball B_r(z) cover the entire free-coordinate torus, and via the factor identification their corresponding exact vertical translates cover the whole fibre. To see the cover, any free point subtract z, choose a net vector within r, and hence lies in the shifted B_r(z); last coordinate determined by the same t and automatically correct. For all t of the good set, use the upper measure comparison of each translated ball to the original ball, and sum over at most M^{D_0} translates:

  1 ≤ Σ_{mathbf m in net} κ_t(T_{mathbf m}(π_free^-1 B_r(z)))
     ≤ C M^{D_0+A} κ_t(π_free^-1 B_r(z)).

Thus κ_t(π_free^-1 B_r(z))≥c M^{-(D_0+A)}≥c' r^{D_0+A}. There is no disjointness requirement for lower mass, unlike primary packing upper bound. The same full-measure set valid for all centers/radii because the conditional measure comparison already holds for all Borel sets simultaneously. This proves (1). In particular zero-mass open sets inside a fibre impossible. For each center, the two log-ratio inequalities yield lower local dimension liminf≥D_0−A and upper local dimension limsup≤D_0+A, with no assertion the two limits coincide or measure smooth. The lower bound itself does not rely on A being small; positive upper exponent requires D_0>A.

**Audit boundary.** New mechanism only explicit independent-coordinate rotation sublattice from integer adjugate, reduced-denominator badly-approximable Dirichlet net, and exact conditional covering mass. Prior Gibbs quasi-invariance/disintegration/packing inherited from exact proof. Elementary arithmetic can verify projection identity and finite net diagnostics; no specialized new external theorem or absolute continuity. No further quantum, long-clock or pinned conclusion.
