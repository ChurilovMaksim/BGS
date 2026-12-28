# Uniform conditional Frostman bounds on additive fibres of actual Gibbs measures by homoclinic translations; polynomial coherent covariance cap

**Registry:** BGS-TRACE-1819. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new theorem for independent review.** This is a geometric strengthening of TRACE1293's qualitative atomless conditional measures and of the recent conditional packet-purity argument in `native-logarithmic-packet-filter-uniform-phase-and-purity-companion.md` (SHA 75e68f06…, §3). It uses the actual geometric Gibbs equilibrium of the native linear conjugacy, **not Haar**, not absolute continuity of convolution and not Shannon entropy alone. The key device is uniform quasi-invariance of a Gibbs measure under finite-height homoclinic translations, obtained directly from its two-sided linear Bowen-box Gibbs bounds and Lebesgue approximate identity. Vertical joint translations preserve the **exact** additive factor, so the same bounded-Radon–Nikodym inequalities pass to the true conditional disintegrations. Separated algebraic homoclinic lattices then yield a uniform conditional Frostman exponent, and a Gram Schur bound yields a nearly optimal incoming-packet operator covariance cap without dropping any mass. This is a near-cubic logarithmic-time quasimode rank input, not a long-time pin or BGS universality theorem.

## 1. General theorem on a quadratic hyperbolic torus

Let L∈SL(2,Z) be hyperbolic with positive eigenvalues λ>1, λ^-1 and irrational real eigenspaces, H=log λ. (The following proof works also if both eigenvalues negative by using their absolute values.) For each i=1,…,k, k≥2 fixed, let μ_i be a Gibbs equilibrium of a fixed real Hölder potential ψ_i for L, with uniform fixed-radius Gibbs Bowen-ball bounds. These inputs hold for the actual native mixing linear cat and its geometric equilibrium μ=h_*area by TRACE1307 eq. (3). Write Δ_i=osc ψ_i=max ψ_i−min ψ_i. Fix signs ε_i∈{−1,1} and define additive factor S(x_1,…,x_k)=Σ_i ε_i x_i mod Z². Let σ=S_*(⊗_i μ_i), and let κ_t be the exact regular conditional probabilities on S^-1(t). Let π_free denote the projection to the first k−1 coordinates, which identifies each additive fibre with the full product torus (the last coordinate uniquely determined by t and the others). Use the maximum of individual torus distances. If

  d_k = 2(k−1)−(2/H) Σ_i Δ_i >0,                                (1)

then for σ-a.e. t **simultaneously every center** z∈(T²)^{k−1} and every r>0,

  κ_t{dist_max(π_free x,z)≤r} ≤ C_k r^{d_k}.                       (2)

The constant may depend on the fixed map, potentials, equivalently chosen norm, and k, but **not t**. This uniform Frostman bound quantitatively excludes atoms and slow conditional concentration; it requires neither absolute continuity nor a dimension assumption on σ. The conditional measures can remain singular. In the actual repeated native μ of TRACE1293, k=2, d_2=2−4 oscψ/H, with ψ=-φ the geometric pressure-zero potential. TRACE1307's explicit native estimate ||φ−H||_α≤3·10^10 τ at τ=10^-80 gives Δ≤6·10^-70, so d_2 extremely close to 2. Formula extends directly to fixed k identical μ with d_k=2(k−1)−2kΔ/H.

## 2. Explicit homoclinic translations with controlled Gibbs cost

Let Π_s,Π_u be the real stable/unstable projections of L; for m∈Z² define z_m=Π_s m mod Z². Since Π_s+Π_u=I, z_m is also represented by −Π_u m. Its linear orbit distances satisfy

  d(L^j z_m,0) ≤ C_L |m| λ^{-|j|},   j∈Z,                        (3)

using stable lift forward and unstable lift backward. No guessed single lift at every date is used. It is an exact toral homoclinic point; z_{m+m'}=z_m+z_m' mod1. Let ψ be any of the fixed potentials and set

  D_ψ(m) = Σ_{j∈Z} sup_{x∈T²}|ψ(x+L^j z_m)−ψ(x)| .              (4)

For a fixed Hölder exponent α>0 and seminorm K, the terms are at most min(Δ,K[C_L |m| λ^{-|j|}]^α). Choose integer n_m=ceil(H^-1 log(C_0(1+|m|))) with C_0 sufficiently large fixed. The terms |j|≤n_m have sum≤(2n_m+1)Δ; outside this range (3) and Hölder give a tail bounded by a fixed geometric sum C_{psi,L}, uniformly m. Hence

  D_ψ(m) ≤ (2Δ/H) log(1+|m|) + C_{psi,L}.                        (5)

The same D bounds m and −m by translation of the supremum variable. In particular the cost grows only logarithmically in the integer index and depends on the potential **oscillation**, not its full entropy or norm.

## 3. Quasi-invariance from two-sided Gibbs Bowen balls without reference to a density

Fix once a sufficiently small radius δ of a translation-invariant adapted torus distance, and define two-sided Bowen sets

  B_n(x)={y:d(L^j y,L^j x)<δ, −n≤j≤n}.

By linearity on the torus, B_n(x)=x+B_n(0) exactly. With δ fixed small enough uniqueness of centered lift differences each date implies diameter ≤Cδ λ^-n: the unstable component at +n and stable component at −n bound their initial components. The same geometry was used explicitly in TRACE1307. Lebesgue volume strictly positive because B_n(0) contains a small ordinary ball of comparable radius. These are **two-sided** balls, with diameters tending to zero, not one-sided balls retaining fixed stable width.

The asserted Gibbs property for the measure μ of potential ψ is uniform at every x,n, for this fixed δ:

  C_G^-1 exp(Σ_{j=-n}^n ψ(L^jx)−(2n+1)P(ψ))
       ≤ μ(B_n(x)) ≤ C_G exp(Σ_{j=-n}^n ψ(L^jx)−(2n+1)P(ψ)).    (6)

For standard one-sided Gibbs property this follows by invariance and starting at L^-n x with length2n+1; the constants unchanged by n or x. TRACE1307 states precisely this form for actual μ. Pressure cancels when comparing translated centers. Equations (4),(6) give, simultaneously all x,n,

  C_G^-2 exp(-D_ψ(m)) μ(B_n(x))
       ≤ μ(B_n(x+z_m)) ≤ C_G² exp(D_ψ(m)) μ(B_n(x)).               (7)

We now derive actual measure comparison from these ball estimates; no differentiation of singular densities and no hidden doubling assumption. Write b_n=Leb(B_n(0)), using normalized Haar Lebesgue **only as an integration kernel**, not as μ. For any continuous f≥0, multiply (7) by f(x)/b_n and integrate x with Lebesgue. By Fubini, the right expression for μ(B_n(x)) converges to ∫f dμ: its inner normalized integral is the average of f over y−B_n(0), uniformly tending to f(y) by vanishing diameter and uniform continuity. Similarly the translated center expression converges to ∫f(y−z_m)dμ(y). Hence for translation T_z, its pushforward measures satisfy

  K_m^-1 μ ≤ (T_{z_m})_* μ ≤ K_m μ,
  K_m = C_G² exp(D_ψ(m)) ≤ C(1+|m|)^{2Δ/H}.                       (8)

Here use ±m (same D), and the passage from continuous nonnegative test inequalities to Borel measures follows regularity on compact space. The statement says mutual absolute continuity with bounded Radon–Nikodym derivatives for every single homoclinic translation, not that μ itself has a Haar density. The Gibbs radius and C_G were fixed once, and (5) controls all m. Thus constants in (8) are uniformly polynomial in |m| as explicitly given, independent of B_n scale and center. This argument is purely scalar, no quantum holonomy approximation.

## 4. Separated homoclinic lattice and preservation of exact product-conditionals

We need a uniform packing estimate at height M. Since L is an integral 2×2 hyperbolic matrix, stable projection Π_s=(λ I−L)/(λ−λ^-1) has entries in a fixed real quadratic number field K=Q(λ). Its conjugate under λ↔λ^-1 is Π_u. Choose fixed positive integer d clearing denominators so all dΠ_s entries are algebraic integers in K. (Any fixed rational denominators of the projector entries can be cleared; the eigenvalues are algebraic integers.) If m,m' are distinct with |m|_∞,|m'|_∞≤M, put v=m−m'. If Π_s v were integral, it would be an integer vector on the irrational stable line, hence zero. Then v lies on the irrational unstable line and is an integer vector, so v=0, contradiction. Thus at least one coordinate of Π_s v−a is nonzero for the nearest integer vector a to Π_s v. For such coordinate α, dα is a nonzero algebraic integer in K, so |d²α α'|≥1 by integer field norm. The conjugate satisfies |α'|≤C(1+M), since it equals the corresponding coordinate of Π_u v−a and both v and nearest integer a are O(M). Therefore |α|≥c/(1+M). With fixed equivalent torus norm, this proves

  d(z_m,z_m') ≥ c_L/(1+M),   m≠m', |m|_∞,|m'|_∞≤M.               (9)

In particular all (2M+1)² height-M points distinct and separated. This proof includes both coordinates (at least one necessarily has nonzero difference), and does not assume any Haar distribution of these points. For the actual cat K=Q(√2), the same elementary quadratic norm argument is exact.

For k variables take arbitrary m_1,…,m_{k−1} with |m_i|_∞≤M and define integer m_k = −ε_k Σ_{i<k}ε_i m_i, so |m_k|=O_k(M) and Σ ε_i z_{m_i}=0 exactly on the torus by linearity of Π_s. The product translation T_{mathbf m}(x_i)=x_i+z_{m_i} therefore preserves S **exactly**, not just a finite aperture. Product measure ν=⊗μ_i and its translate compare by (8), using product Radon–Nikodym bounds (equivalently iterate nonnegative product integrations):

  K_M^-1 ν ≤ (T_{mathbf m})_* ν ≤ K_M ν,
  K_M=C_k(1+M)^{(2/H)Σ_i Δ_i}.                                   (10)

Both measures have the exact same factor σ, since S T_{mathbf m}=S. Their conditional measures over σ may thus be respectively κ_t and (T_{mathbf m})_*κ_t, by disintegration uniqueness. Integrate (10) on any Borel factor subset and on any set of the total space; since it holds for every subset of factor, it follows that these conditional comparisons hold σ-a.e. for that set. To make the statement simultaneous for all Borel sets, first use a countable generating algebra of Borel sets in the compact product torus, remove the corresponding countable union of null sets, then extend the measure inequalities to all Borel sets by monotone class. Since the choices of integer tuples mathbf m are themselves countable, remove their countable union of null sets as well. Hence on **one full σ-measure set**, simultaneously all such translations and Borel sets,

  K_M^-1 κ_t ≤ (T_{mathbf m})_*κ_t ≤ K_M κ_t.                    (11)

This works even if σ singular, and indeed the native μ*μ is non-Haar. It avoids any exchange of finite coarse conditioning with exact conditioning or assumption of relative Gibbs specification for the factor.

Project to the first k−1 free coordinates of the fibre. Let A be a closed product-max ball of radius r centered arbitrarily. Its translates by ((z_{m_1},…,z_{m_{k−1}})) for all |m_i|∞≤M are pairwise disjoint when 2r<c_L/(1+M), by (9) in at least one differing free coordinate. For any t in the single full-measure set, each translated A has conditional mass at least K_M^-1 times that of A by (11) (use inverse translation if desired). Sum over the (2M+1)^{2(k−1)} disjoint translates. Thus

  κ_t(π_free^-1 A) ≤ K_M/(2M+1)^{2(k−1)}
                    ≤ C (1+M)^(-d_k).

Choose M a fixed small multiple of 1/r (integer floor, with sufficiently small coefficient), so disjointness holds and 1+M comparable to 1/r for all small r. This proves (2); enlarge constant for large r. All centers and radii at once are legitimate because conditional inequality (11) already valid for all Borel sets. The proof gives a uniform individual conditional Frostman bound stronger than averaged purity or atomlessness and no convergence rate theorem about disintegrations was assumed.

## 5. Actual rounded coherent packets, uniform covariance operator cap and no trim

Specialize to the native L, actual μ=h_*area, potential ψ=-φ, k fixed. TRACE1293/1307 give actual uniform Hölder exponent b=b_τ=1/(1+10^-70) for h, and the geometric Gibbs property already used. Consider a conditional point y=(y_1,…,y_k) sampled from κ_t in linear conjugacy coordinates, and its physical positions x_i=h^-1 y_i. Round each physical position to the nearest equal-area N^-1 grid center as in TRACE1817 (ties any fixed measurable convention). Let Ψ_{in,N}(y) be the tensor product of the actual normalized periodized Gaussian coherent vectors on those rounded centers, conjugated on incoming shore when needed, and D_{t,N}=∫ |Ψ_{in,N}(y)><Ψ_{in,N}(y)| dκ_t(y). This is exactly the conditional packet covariance used in the arithmetic companion (for k=2). It is positive trace one, measurable t through finite grid cells.

For fixed unrounded physical center tuple w, the physical event max_{i<k} d(x_i,w_i)≤r implies max_{i<k} d(y_i,h(w_i))≤C r^b by the actual **forward** Hölder inequality (not derivative of h^-1). Equation (2) consequently gives, for the same full-measure t-set and every such w,r,

  κ_t{max_{i<k} d(h^-1 y_i,w_i)≤r} ≤ C r^{b d_k}.                 (12)

The actual covariance-preserving Weyl frame satisfies the uniform Gaussian overlap (TRACE1297 eq. `native-coherent-gaussian-overlap`), |<ψ_v,ψ_w>|≤C exp(-c |v−w|_N²/N) in finite centered Weyl integer labels. Physical distance is this label distance divided by N, up to fixed norm. Rounding moves a center by O(1/N), so adjusting fixed constants gives for arbitrary original physical center pairs |overlap|≤C exp(-c' N dist(physical,physical')²): indeed rounded distance ≥d−C/N, and (d−δ)_+²≥d²/2−δ²; the resulting exp(CNδ²) bounded uniformly. Product overlap for k remains bounded by C_k exp(-c' N max_{i<k} dist(x_i,x_i')²), since all factors individually≤1 and conjugation preserves absolute overlaps. A single physical coordinate suffices in k=2; use the maximum over free coordinates for general k.

For each coherent center tuple y in the kernel, set w_i=h^-1 y_i. By (12) and layer-cake (or summing dyadic Gaussian shells), uniformly t and y,

  ∫ |<Ψ_{in,N}(y),Ψ_{in,N}(y')>| dκ_t(y')
   ≤ C_k ∫ exp(-c N max_{i<k} d(h^-1 y_i,h^-1 y_i')²) dκ_t(y')
   ≤ C_k N^{-b d_k/2}.                                            (13)

For clarity, integrating the Gaussian via level sets u∈(0,1), (12) bounds each such set by C[(−log u)/(cN)]^{b d_k/2}, also for large radii after constant enlargement. Its integral is a fixed finite gamma integral independent of y,t,N. Absolute kernel symmetric, so the same bound holds in the other variable.

Define bounded synthesis map J_t:L²(κ_t)→(C^N)^{⊗k} (conjugate representation if needed) by J_t f=∫ Ψ_{in,N}(y) f(y)dκ_t(y); ||J_t||≤1 by Cauchy. Then D_{t,N}=J_t J_t*, while J_t*J_t has integral kernel the complex inner products of packets. Both have same op norm ||J_t||². The elementary Schur bound on the integral kernel (13) therefore gives the **operator** estimate

  **||D_{t,N}||≤C_k N^{-γ_k},  γ_k=b d_k/2=b[(k−1)−k oscψ/H].** (14)

In particular Tr D_{t,N}²≤||D_{t,N}||·Tr D_{t,N}≤C_k N^-γ_k; no square-root purity loss. The estimate holds uniformly t outside the single null set, every N, not merely integrated on good t. For k=2, Δ≤6·10^-70, H>1, b=1/(1+10^-70), so γ_2=b(1−2Δ/H)>1−10^-68, and the exact q_N of the arithmetic companion obeys q_N=∫||D_{t,N}||dσ≤C N^-γ_2.

We spell out the direct covariance corollary for the exact nonpair relatively independent joining ν_h=∫κ_t⊗κ_t dσ(t) from TRACE1293 (general identical-sign version for k), pushed by h^-1 on each shore. Group the joint four-leg (or 2k-leg) rounded covariance Ω_N by outgoing rounded product cell w. Since the outgoing marginal is exact physical product area, each cell has p_w=N^-2k and its outgoing product packet projector P_w. Incoming conditional covariance given the outgoing cell is a probability mixture of D_{t,N} at the actual outgoing signed sums; positivity and (14) give D_{w,N}≤C_k N^-γ_k I **for every cell** of nonzero probability (no bad-cell discard). Exact product coherent resolution then gives

  Ω_N=Σ_w N^-2k P_w⊗D_{w,N}
     ≤C_k N^-γ_k (Σ_w N^-2k P_w)⊗I
     =C_k N^{-k-γ_k} I .                                          (15)

Its trace remains exactly one; original joining, all marginals and invariance unchanged. For k=2 this is the cap C N^{-2−γ_2} needed by the previous truthful logarithmic packet construction, strictly better than its qualitative trimmed bound. Combining with the already proved positive squared-defect and filtered-trace estimates in that construction, replacing only the covariance cap and keeping their actual logarithmic-time cutoff, gives unconstrained rank at least c N^{2+γ_2}, and phase-constrained rank at least c N^{2+γ_2}/logN (provided the same F_z operator bound of that source used). The exact packet subspace proof and near-singular interpretation remain in its own separate companion; this conditional geometry does not itself produce a longer-time operator estimate or prove any near-phase eigenvalues. In particular it says nothing about a particular pinned spectral sample, a full supercritical growing-corridor joint gap, or BGS universality.

**Audit boundary.** Native inputs TRACE1307 actual Gibbs normalized Bowen property and near-constant potential; TRACE1293 actual conjugacy and precisely identified disintegration; TRACE1297 actual Gaussian coherent overlap. New conditional homoclinic translation proof is self-contained with the elementary quadratic integer norm and exact two-sided Gibbs estimates, no primary source beyond these needed inputs and no absolute continuity of σ. Finite tests can verify algebraic projection identities, quadratic norm separation, exact sum-preserving vertical translations, and disjoint-ball mass budget plus narrow Lean arithmetic. Not a Lean formalization of native Gibbs theory, disintegration, or coherent asymptotics. No external new theorem about conditional dimension invoked.
