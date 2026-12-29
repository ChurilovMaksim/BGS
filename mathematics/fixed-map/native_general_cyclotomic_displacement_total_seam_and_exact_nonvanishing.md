# General fixed-block cyclotomic displacement sector of actual W6: exact cyclic total seam, retained primitive score, and bare nonzero witness on the 41 tower

**Registry:** BGS-TRACE-1991. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Actual general-order raw theorem.** Retain literal odd N=41^n, τ=10^-80, actual physical Q=Ad U_N and exact W6 coefficients at m=kh on a fixed positive Heisenberg band. Fix integer k≥2 with the strict small literal aperture and modulus margins below (in particular every fixed k≤10^60). Write
\[
 A=L^h,\quad P_k(A)=I+A+\cdots+A^{k-1},\quad
 H_+=G_h=\ker(A-I),\quad H_k=\ker P_k(A)\subset G_m.
\]
Here H_k denotes the complementary block-polynomial subgroup, including composite k, not just the primitive cyclotomic factor. It extends the anti-periodic subgroup at k=2. The genuine actual signed pair subtotal with relative displacement in H_k is a positive-compatible twist average of the kth power trace of the period-h return. It folds exactly to a k-copy broad same-sign total-monitor cyclic seam with a finite moving-center group. The trace contribution of its exact collective permutation invariant span is k, not k!: the seam acts by conjugation of the k-cycle. After removing this exact pedestal and exponentially small signed/absolute repeat and same-geometric terms, the result is precisely the retained primitive distinct-geometric H_k signed interference. A separate exact bare computation identifies this retained polynomial's nonzero bare value and thus its nonvanishing at the true nonzero algebraic τ via qualitative Lindemann–Weierstrass. No bound on size/sign of its literal value or broad spectral limit is asserted.

## 1. Complementary block subgroup and raw cyclic total fold

Use the physical integer Weyl cut conventions of the earlier exact difference and anti-periodic folds: T=S^T, R=T^T, L=JTJ^-1 with J the fixed integral symplectic relabeling, and use T-coordinate for winding integers. The winding indices of H_k are precisely \((T^h-I)\mathbb Z^2\), since \(T^m-I=(T^h-I)P_k(T^h)\). Therefore the annihilator of H_k in the exact physical compatible twist table Θ_m is Θ_h=ker(R^h−I). Every ξ∈Θ_h is already a compatible h-return so its m-return is the kth power of that actual finite unitary, up to unit scalar. Exact W6 character inversion yields
\[
   E_k(h)=\mathbb E_{\xi\in\Theta_h}|\operatorname{Tr}(U_{N,h,\xi}^{k})|^2
       =\sum_{v\in H_k}\sum_{x\in G_m}
                      \beta_{N,m}(x+v)\overline{\beta_{N,m}(x)}.    \tag{1}
\]
The average is uniform probability on Θ_h, with no cardinality factor.

Set A_T=T^h. Use the same actual uniform cut with \(s_N=\lceil64\tau N\rceil\), error ε_N=2^{-s_N}, and exact ordinary Weyl entry innovation n≡d'−Td modN, adapted components ≤16s_N and uniqueness from |n|∞≤9s_N. For a closed 1-copy history of length m, denote d_{a,j}, n_{a,j}, 0≤a<k,0≤j<h, with seam d_{a,h}=d_{a+1,0} cyclic. Write w_a=Σ_{j<h}T^{h−1−j}n_{a,j}. The actual compatible twist mean retains precisely
\[
  w=\sum_{a=0}^{k-1}A_T^{k-1-a}w_a\in(A_T-I)\mathbb Z^2
  \quad\Longleftrightarrow\quad
  \sum_a w_a\in(A_T-I)\mathbb Z^2.
\]
This is equivalent to integrality of the unique real periodic lift
\[
 r_{j+1}=T r_j+\sum_{a=0}^{k-1}n_{a,j},\qquad
 r_h=r_0,\qquad r_0=(I-A_T)^{-1}\sum_a w_a .                    \tag{2}
\]
Its stable and unstable bounds by convergent geometric series are respectively 16ks_N/(1−λ^-1) and 16ks_N/(λ−1), both within the adapted box
\[
 G_{b,k}=\{r\in\mathbb Z^2:
       \max(|r_1+r_2/\sqrt2|,|r_1-r_2/\sqrt2|)\le2048k\tau N\}.
\]
We take k fixed with radius and innovation margin \((1+\lambda)2048k\tau+1025k\tau\) much smaller than the shortest unit lattice vector in the adapted norm, and later use κk<H/4 for the literal pointwise product exponent κ (the coarse κ=3·10^10τ of TRACE1897 is sufficient). These hold throughout the declared k≤10^60 range and can be relaxed subject to the same inequalities. No k-growing assertion.

The ordinary sum s_j=Σ_a d_{a,j} modN satisfies the same modular recurrence and s_h=s_0 by the cyclic seam. Thus s_j−r_j=T^j z modN with (T^h−I)z=0. Conversely such a returned center and the condition s_j∈T^j z+G_{b,k} define unique short integer lifts r_j. Their recurrence holds over the integers: its residual is an N-lattice vector of norm ≤(1+λ)2048kτN+16ks_N, below the lattice threshold. At the seam r_h=r_0 by the same uniqueness. The unique periodic solution is exactly (2), and determines z uniquely. No overlapping snapshot mask creates duplicate whole path labels in this fold.

On the k-copy Weyl space of dimension N^{2k} let P^{sum}_{z,j} project onto these exact modulo-N total labels and
\[
 B_{z,k}=P^{sum}_{z,h} Q^{\otimes k}P^{sum}_{z,h-1}
                           \cdots Q^{\otimes k}P^{sum}_{z,0}.
\]
Let S_c cyclically permute the k adjoint-copy legs, taking the start tuple (d_0,…,d_{k−1}) to (d_1,…,d_{k−1},d_0). The preceding unique fold, with exact cut entries, yields the seam trace with S_c^{-1}. Replacing cut by true factors exactly as in the difference fold, dimension N^{2k}, at most N² centers and k tensor factors per step, proves
\[
 \boxed{\quad E_k(h)=\sum_{z:(T^h-I)z=0\pmod N}
                     \operatorname{Tr}(S_c^{-1} B_{z,k})
                       +O_k(N^{2k+2}m\epsilon_N(1+\epsilon_N)^m).\quad}\tag{3}
\]
Thus a true static same-sign broad total monitor is obtained whenever the returned center group is trivial. On the literal tower this happens for **all** 5∤h, independently of k; for 5|h the center is 41^{n-s}(Z/N)^2, s=min(n,1+v41(h)), by the elementary T^5−I=41B, detB=−4 and matrix binomial lift proved in the unique-center companion. At z=0 the aperture is constant P^{sum} and C_{k,N}=P^{sum} Q^{⊗k}P^{sum} commutes with the cyclic seam.

## 2. Exact invariant pedestal k and primitive distinct retained readout

In the actual k-copy End(H^{⊗k}) representation every physical tensor permutation R_π (π∈S_k) is fixed by Q^{⊗k}, and its ordinary total Weyl label is exactly zero because it commutes with collective Weyl conjugation by W_l^{⊗k} at every l. These k! matrices are independent for N≥k. Their span Π is fixed by any mask containing zero total, killed otherwise, and reduces every true factor. The seam S_c acts there by conjugation cycling physical tensor factors, i.e. permutation of the basis R_π→R_{σπσ^-1} (up to replacing σ by its inverse, where σ is a k-cycle). Its trace, for either S_c or S_c^{-1}, is exactly |centralizer of σ in S_k|=k: a commuting permutation is determined by the image of one label and must be a power of σ. In particular the pedestal is k, not k! and not just the scalar. Nonzero returned centers cannot contain zero in all masks, by exactly the homogeneous short-lift recurrence argument of the anti fold: all T^j z within the small symmetric adapted box imply a real homogeneous h-periodic short lift, hence zero. Therefore only z=0 contributes this invariant trace. If B_{z,k,⊥} denotes the orthogonal complement of the full actual collective permutation span, (3) gives
\[
                   E_k(h)-k=\sum_z\operatorname{Tr}(S_c^{-1}B_{z,k,\perp})
                                         +O(e^{-c_{k,\tau}N}).    \tag{4}
\]
No claim that these are the only surviving broad directions is made.

Let R_k(τ) be the actual rooted pair subtotal over both primitive period-m endpoints x,y, mutually distinct geometric cycles, with y−x∈H_k (zero automatically excluded). We show
\[
                       R_k(\tau)=E_k(h)-k+O(e^{-c_{k,\tau}'N}).   \tag{5}
\]
First remove the full imprimitive endpoint union by exact signed subgroup conditioning. The maintained exact W17 in TRACE684, followed by ordinary divisor Möbius inversion (all proper divisors d≤m/2), gives full imprimitive field I_m=β1_{nonprimitive} the uniform all-character cap \(||\widehat I_m||_\infty\le C N^{C'}e^{-c m}\); restricting a character to G_d costs unit Wiener norm. The full β cap is N. The subgroup selector v∈H_k is the exact average of characters on its annihilator. Thus replacing one shore by I_m costs only polynomial N times e^-cm uniformly in that character mean, and both shores by I_m is exponentially small as well. Inclusion-exclusion removes the whole imprimitive union, retaining all other terms. This applies to every displacement subgroup, not to an arbitrary mask. It is the true signed W6 repetition estimate, not the corrected orbit approximation. No separate uncontrolled mixed-endpoint mass remains.

Zero displacement on primitive roots contributes 1+O(e^-cm) by TRACE1249. For same-geometric distinct primitive labels y=L^j x (unique lag 1≤j<m), displacement in H_k is equivalent to \((L^j-I)P_k(A)x=0\). The map \(P_k(A):G_m\to G_h\) is surjective, with kernel H_k, by the integer determinant factorization and image inclusion; in particular each fiber size is |H_k|. Thus exactly |H_k| D_gcd(j,h) roots satisfy the condition without primitivity restriction. If j is a nonzero multiple of h there are k−1 such lags and all roots qualify. On primitive roots their exact cyclic coefficients coincide, giving (k−1)(1+O(e^-cm)) mass. Every other lag has gcd(j,h)≤h/2; since |H_k|=D_m/D_h=O(e^{H(m-h)}), these possible pairs number at most O(m e^{H(m-h/2)}). Uniform true W6 product modulus ≤C e^{−(H−κ)m} (literal κk<H/4) makes their raw absolute total exponentially small. This is stronger than counting all |H_k| possible displacements with kernel gcd(j,m), which can fail for composite block structures. Subtracting zero plus geometric contributions establishes (5) with no hidden reroot overcount. For every clock with \(5\nmid h\), the retained score agrees with the static cyclic total seam on the complement of the \(k!\) collective permutations, up to exponential error.

## 3. Bare retained witness for every declared fixed integer k

For fixed N,m, let β(x;t) from the exact inverse all-character Fourier formula of the rational-twist plane returns at real coupling t. By TRACE1242 every such coefficient is a finite exponential polynomial with algebraic coefficients and real algebraic frequencies, including the N scaling; its real-line conjugate negates frequencies. The finite structural mask defining R_k(t) is fixed in t (primitive and geometric labels refer to L). At t=τ this equals actual W6; at t=0 it is the exact bare-root expression. No continuation of nonlinear stationary roots for arbitrary t is assumed.

At bare every coefficient has modulus D_m^-1/2. Up to the common unit scalar its chirp χ on G_m has exact polarization χ(x+v)/(χ(x)χ(v))=B_0(x,v)^N, where
\[
                    B_0(x,v)=e(\det(D\tilde x,\tilde v)),
                         \qquad D=L^m-I .
\]
This pairing is perfect and symmetric modulo one: symmetry follows by expanding the symplectic equality det(L^m x,L^m v)=det(x,v), the correction being the integer −det(Dx,Dv). The bare autocorrelation in direction v equals +1 on K_N=G_m[N] and 0 otherwise by the odd quadratic deck phase theorem. Consequently the entire bare subgroup sum is
\[
                          E_k(h;0)=|H_k[N]|=41^{2s_k},
\tag{6}
\]
where s_k=min(n,b(k,h)) is the exact block-polynomial matrix valuation of the unique-center companion:
\[
 b(k,h)=v41(k)\ (5|h),\qquad
 b(k,h)=1+v41(h)+v41(k)\ (5\nmid h,5|k),\qquad
 b(k,h)=0\ (5\nmid h,5\nmid k).
\]
Indeed \(H_k[N]\) is the kernel of \(P_k(L^h)\) on the \(N\)-torsion grid, integrally conjugate to the kernel of \(P_k(T^h)\). For gcd(k,205)=1 it is trivial at every h; (6) also covers all arithmetic-resonant clocks for general fixed k.

We need an exact **bare** improper-endpoint deletion, since nonlinear W17 is not valid at t=0. Orthogonality under B_0 of H_+ and H_k follows by writing \(D\widetilde x=P_k(A)n_h\) for x∈H_+, with \(n_h=(A-I)\widetilde x\) integer and using \(\det(P_k(A)n_h,v)=\det(n_h,P_k(A^{-1})v)\); \(P_k(A^{-1})=A^{-(k-1)}P_k(A)\) and v∈H_k. The two orders multiply to D_m, so H_+ is the full annihilator of H_k in the perfect pairing. Its restricted B_0 radical on H_k is H_+∩H_k, which equals H_+[k] since A fixes H_+ and P_k(A) is k there; its cardinal ≤k². For B_0^N the radical is the preimage of this intersection under multiplication by N on H_k, of size ≤k² |H_k[N]|≤k² N². Squaring any twisted chirp sum and using exact finite subgroup orthogonality therefore gives
\[
    \sup_{\gamma\in\widehat H_k}
              \left|\sum_{v\in H_k}\chi(v)\gamma(v)\right|
                    \le k N\sqrt{|H_k|}.                       \tag{7}
\]
This bound also covers the nontrivial tower-center cases. For a given improper x, the sum over v of bare pair products equals D_m^-1 times exactly such a twisted Gauss sum, with γ(v)=B_0(x,v)^N. The number of improper roots is \(O(m\lambda^{m/2})\), since every proper divisor is at most \(m/2\). Thus each of the two bare improper endpoint sums has raw modulus O(kNm e^{-Hh/2}) exponentially small on the band. It remains to justify the intersection of those endpoint events; a signed bound on each separately alone would not suffice.

If both endpoints are improper and at least one has period d<m/2, then d≤m/3 and the other period ≤m/2. Their total absolute contribution over any displacement subset is \(O(m^2D_{m/2}D_{\lfloor m/3\rfloor}/D_m)\)=O(m² e^{-Hm/6}). If both endpoints belong to G_{m/2}, assume m even and consider the restriction of P_k(A) to that group. For even k, put j=k/2. On G_{m/2}=ker(A^j−I) we have P_k(A)=2P_j(A), and P_j(A):G_{m/2}→G_h is surjective. Thus its kernel after multiplying by 2 is at most \(4D_{m/2}/D_h\). For odd k, h is even and put B=L^{h/2}, so G_{m/2}=ker(B^k−I) and A=B². Since doubling permutes residues mod k, P_k(A)=P_k(B) on this group; the latter map is onto G_{h/2} and kernel has order D_{m/2}/D_{h/2}. In both cases the number of ordered pairs in G_{m/2} with displacement in H_k is at most \(4D_{m/2}^2/D_{\gcd(h,m/2)}\), giving raw bare absolute mass O(e^{-Hh/2}) after dividing by D_m. Inclusion-exclusion now gives exponential bare improper-endpoint deletion. This argument does not assume nonlinear W17 at bare.

The primitive zero displacement and j∈{h,2h,…,(k−1)h} geometric lags together have mass k+O(poly(m)e^{-cm}), and all other same-orbit lags are exponentially small by the same fiber-count argument of §2 (bare κ=0). Combining with (6) proves
\[
                     \boxed{R_k(0)=41^{2s_k}-k+O_k(m^C e^{-c_km}).}\tag{8}
\]
For every fixed integer k≥2, this bare witness is nonzero uniformly for all macroscopic h once n is large. Indeed if k is not an even power of41, the integer difference 41^{2s_k}−k is nonzero. If k=41^{2j}, j≥1, then 5∤k; for h divisible by5, s_k=2j eventually and 41^{2s_k}=k²; otherwise s_k=0 and the value is1. Neither equals k. Integer separation at least one dominates the exponential error. In particular for gcd(k,205)=1 the bare witness is the uniformly negative value 1−k+exp-small.

Now apply exactly the algebraic evaluation lemma from the previous W6 nonvanishing proofs (registered EXT-POPESCU-2023 Theorem3.2): if a finite exponential polynomial with algebraic coefficients and real algebraic frequencies equals an algebraic c at nonzero algebraic τ, it is identically c by the full Lindemann–Weierstrass linear independence after grouping equal exponents. Since (8) is nonzero, R_k(τ)≠0 at each such actual clock. If algebraic it must equal the exact bare value. In the uniformly negative bare-witness regime (e.g. gcd(k,205)=1), every nonzero nonnegative algebraic-weighted finite clock sum of the retained scores is likewise nonzero at τ. For general k, signs of bare values across clocks may differ; no automatic nonzero statement for such sums is claimed. If R_k(τ) tends to zero, its values eventually differ from the bare witness and are transcendental. None of these qualitative facts estimates its value away from zero or prevents convergence to an algebraic limit.

## 4. Boundaries

These are true selected primitive distinct-geometric unmarked W6 pair products, with block-polynomial displacement subgroup H_k, same-sign broad total projection and exact cyclic seam. They generalize the anti-periodic k=2 theorem and complement the period-h difference fold. The exact collective pedestal k and actual mixed repetition removal are structural identities, not a local Haar conjecture. The known narrow affine collective theorem and earlier same-sign microscopic monitors do not give a broad same-sign gap; the broad static trace difference for k=2 or cyclic trace at k>2 remains open. Nor may multiple complementary subgroup results be summed without accounting overlaps or the full dense displacement complement. Full unmarked canonical 8/3 and BGS/Sine₂ remain unresolved.

**Dependencies.** Previous exact proper-period difference fold TRACE1972 and anti-periodic total fold TRACE1985, actual cut and Bloch chronology TRACE1613/1763, TRACE1458 exact 41 matrix lift, TRACE684 W17, TRACE1249 exact quantum diagonal pressure, TRACE1897 pointwise modulus bound, TRACE1242 algebraic all-twist finite Fourier, exact odd trace and algebraic rigidity §§7–10 and physical arithmetic radical suppression §3 for bare quadratic polarization/autocorrelation, elementary collective permutation span/trace, registered EXT-POPESCU-2023 Theorem3.2. The new general k-block fold, exact seam trace on Π, full subgroup mixed repetition and geometric fiber deletion, general twisted-Gauss bare witness and composite nonvanishing are proved above. Separate finite and Lean arithmetic/trace kernels, no formalization of native broad-gap or LW.
