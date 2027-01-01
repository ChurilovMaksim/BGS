# A dimension-uniform inverse for the Cartan bracket of su(d), and genuine Grassmann expansion for arbitrary type-A physical actions

All distances below are squared unless indicated. No irreducible, prime-power or even isotypic restriction is put on the representation in the physical theorem. We do not identify an unknown weighted tangent with an exact type-A domain. The conclusion is not a bound for unrestricted mixed four-leg rank, cold J₂, or BGS.

## 1. The dimension-uniform Cartan inverse

Write E=Herm₀(d) over R, with tr=Tr/d and inner product tr(XY); r=d²−1, d≥3. Use L(X,Y)=i[X,Y] and J(X,Y)=(XY+YX)/2−tr(XY)I. Letters A,X,Y independently have the centered isotropic Gaussian law of covariance I_E/r (the resulting multilinear averages depend only on this covariance). For any orthogonal T:E→E put

    e=E ||T L(A,X)−L(TA,TX)||²₂,d.

There is an absolute C such that

    min_(v∈U(d), φ=id or −transpose) E_X ||TX−v φ(X)v*||²₂,d ≤ C e.    (1)

This is normalized Frobenius average over r Lie directions on both input slots of the defect, not pointwise operator-norm stability. It controls the closest actual automorphism in the original dimension. No approximate-group lifting assumption or known almost-Casimir gap is used.

**Contractions and invariant projection.** Completeness of an orthonormal traceless Hermitian basis gives E X²=I and E X B X=(d² tr(B)I−B)/r. In particular for fixed traceless Hermitian K, E||J(X,K)||²≤||K||², by Jensen on the two products followed by removing the scalar. Direct expansion gives

    c_J=E||J(X,Y)||² = (1−1/r)/2−1/r=(1−3/r)/2≥5/16,
    c_L=E||L(X,Y)||² = 2(1+1/r)≤9/4.

Joint conjugation invariance and irreducibility of the real adjoint action give scalar covariance c_J I_E/r for J(X,Y), and c_L I_E/r for L(X,Y). Indeed an invariant positive self-adjoint operator has invariant eigenspaces, and invariant real subspaces of the adjoint are ideals in the simple compact algebra. For J_T(X,Y)=T⁻¹J(TX,TY), the first covariance is unchanged, since TX,TY are independent isotropic Gaussians. The tensor tr(J_T(X,Y)Z) is fully symmetric, not just symmetric in its first two legs.

Set Δ(A,X)=T L(A,X)−L(TA,TX). Equip bilinear maps with ||F||_B²=E||F(X,Y)||². Under adjoint transport let ∂_A F=L(A,F(·,·))−F(L(A,·),·)−F(·,L(A,·)). By the exact derivation law for L and J, applying T gives

    T (∂_A J_T)(X,Y)=Δ(A,J_T(X,Y))−J(Δ(A,X),TY)−J(TX,Δ(A,Y)).

The first term has mean squared norm c_J e because A is fresh. In the next two terms TY, respectively TX, is independent of the error to which the contraction applies. Therefore E_A||∂_A J_T||_B²≤3(c_J+2)e≤(15/2)e. No error uses a correlated double sample.

For Haar g∈U(d), take its Hermitian principal logarithm K, exp(iK)=g, and K₀=K−tr(K)I. The centered K₀ has E||K₀||²≤π², mean zero by conjugation invariance, and scalar covariance. In the tensor representation R on the bilinear maps, the central factor acts trivially, so R_g=exp(∂_{K₀}); the generator is skew-adjoint for ||·||_B. Integrating this unitary path gives ||R_g f−f||_B≤||∂_{K₀}f||_B. Thus for the Haar projection Π,

    2||f−Πf||_B² ≤ π² E_A||∂_A f||_B².                               (2)

This elementary dimension-free bound needs no claimed uniform spectral gap from a fixed-rank source. For fully symmetric tensors the invariant space is one-dimensional: on diagonal matrices the associated cubic polynomial is symmetric in the eigenvalues, and on sum-zero vectors every symmetric homogeneous cubic is a multiple of Σx_i³ (expand the three monomial orbits and use Σx_i=0). Diagonalization, then real polarization, determines the full cubic. J spans it, since c_J>0. Applying (2) to J_T gives ΠJ_T=cJ, |c|≤1. For s=sign(c), either sign at zero,

    ||J_T−sJ||_B²=2c_J(1−|c|)≤2||J_T−ΠJ_T||²≤(15π²/2)e.            (3)

**Associative inverse, including the global phase.** Set S_E=T if s=+, and S_E(X)=−T(Xᵗ) if s=−. Transposition preserves J but reverses L, so the negative-transpose branch keeps the Lie defect e and corrects the Jordan sign in (3). Extend S_E unital and complex-linearly to S:M_d→M_d. It is unitary as a map on the *matrix Hilbert space*, preserves adjoints, and need not send each individual unitary to a unitary. Since XY=J(X,Y)+tr(XY)I+L(X,Y)/(2i), S preserves the scalar trace pairing and the Lie error is anti-Hermitian after division by 2i. Real Hilbert orthogonality of Hermitian and anti-Hermitian errors gives, for independent Haar matrices U,V,

    m=E||S(UV)−S(U)S(V)||² ≤ (15π²/2+1/4)e.                         (4)

Indeed the multiplication defect is complex-bilinear and vanishes on scalar slots; the traceless Hermitian basis plus I is an orthonormal *complex* basis for M_d. The Haar unitary covariance on the matrix space is I_{M_d}/d², versus I_E/r in (3), giving the extra innocuous factor (r/d²)² in (4).

Write K=L²(M_d), left multiplication L_U:X↦UX, and ℒ={L_B:B∈M_d}. On End(K) use Tr/d²; ||L_B||₂=||B||₂,d. Isotropy of S(V) on K yields
E_V||S(UV)−S(U)S(V)||²=||S L_U S*−L_{S(U)}||²₂,d². Hence the mean squared leakage f of the exact full left algebra ℒ under conjugation by the matrix-space unitary S is ≤m. Explicitly, let S=Σ_a s_a V_a⊗W_a be an operator Schmidt decomposition in normalized matrix Hilbert norms for K≅C^d⊗C^d, with nonnegative s_a, Σs_a²=1 and orthonormal V_a,W_a. The projection of S(U⊗I)S* onto ℒ has first matrix Σ_a s_a² V_a U V_a*. Its mean squared norm over Haar U equals Σ_{a,b}s_a²s_b² |tr(V_a*V_b)|²=Σ_a s_a⁴. Thus 1−s₁²≤1−Σs_a⁴=f≤m. A closest rank-one product tensor has squared error 1−s₁². Polar decomposition on its two factors, with any unitary extensions on kernels, gives a product unitary closest to that tensor among *all* unitaries; even if this tensor is singular, the resulting product is within 2√m of the unitary S. In matrix notation its map is P(X)=v X w*, physical v,w∈U(d). Consequently a=E_U||P(U)−S(U)||²≤4m.

The one-point fact S(I)=I would not control the independent left/right phases at dimension-free scale. Instead compare P(UV) and P(U)P(V) on two independent Haar inputs. The terms inserted are P(UV)−S(UV), S(UV)−S(U)S(V), (S(U)−P(U))P(V), and S(U)(S(V)−P(V)); their squared means are a,m,a,a, respectively. The last uses E_U S(U)*S(U)=I by matrix-space isotropy, not pointwise physical unitarity. The third uses physical unitarity of P(V). By pointwise unitary invariance on the left side,

    ||w*v−I||²₂,d=E||P(UV)−P(U)P(V)||² ≤4(3a+m)≤52m.

Thus E_U||S(U)−vUv*||²≤2a+2·52m≤112m. Restriction back to E multiplies by at most d²/r≤9/8. This proves (1), e.g. C=10000. Both branches at e=0 and the excluded d=2 zero cubic are genuine boundary conditions. Related but different formulations include L. Ioos, D. Kazhdan and L. Polterovich, *Almost representations of algebras and quantization*, https://arxiv.org/abs/2005.11693, and W.T. Gowers and O. Hatami, *Inverse and stability theorems for approximate representations of finite groups*, https://arxiv.org/abs/1510.04085. Neither is used as a dimension-uniform Lie Cartan inverse in (1). No claim of historical priority is needed.

## 2. A physical compression implies the precise averaged Lie hypothesis

Let ρ:E→Herm₀(D) be the Hermitian generator map of any nonzero unitary representation of SU(d), so L(ρA,ρB)=ρL(A,B); arbitrary irreducibles, their multiplicities and trivial summands are allowed. Let κ=E tr_D ρ(A)²>0 and K=||E ρ(A)²||op (thus κ≤K). By real adjoint irreducibility, ι=ρ/√κ is isometric. Put P=ιι*, the projection onto the true linear Lie subspace. For any physical g∈U(D), write u=Ad_g and z=Tr[(I−P)uPu*]/r. The compression T₀=ι*uι on E has singular values s_i≤1 and mean 1−s_i² equal to z. Choose an orthogonal polar extension T. By orthogonality of projection,

    E||gρ(A)g*−ρ(TA)||²=κ(z+Σ_i (1−s_i)²/r)≤2κz.                 (5)

For independent A,B, either B'=gρ(B)g* or B'=ρ(TB) has E(B')²≤KI. For any independent Hermitian F,
E||[F,B']||²≤4K E||F||², by the two products and the positive second moment. Subtract the exact physical commutator identities, inserting successively one changed argument; use (5) with L(A,B), whose covariance is c_L I/r, for the remaining output. Triangle squared over the three terms gives

    κ e(T) ≤ 3(2c_L κz + 16Kκz),    e(T)≤(14+48K)z.               (6)

Apply (1), then (5), to obtain a genuine domain automorphism Φ=Ad_v or Ad_v ∘(−transpose) with

    E_A ||gρ(A)g*−ρ(ΦA)||² ≤ C κ(1+K) z.                          (7)

This estimates the actual physical infinitesimal intertwining error, including any rare part of the representation. It does not divide the conclusion by a small physical support fraction.

**Haar integration in a possibly reducible representation.** Let R:SU(d)→U(D) integrate ρ and Φ act also on SU(d) (inner or conjugate-outer). For Haar h∈SU(d) we need a *traceless exact logarithm of h*, not a U(d) logarithm modulo an uncontrolled center: nonisotypic representations need not have scalar center action. Take principal eigenangles θ_i∈(−π,π] with sum 2πk. For k>0 subtract 2π from the k largest; for k<0 add 2π to the −k smallest. With Haar probability one eigenvalues are simple; the measurable spectral choice gives a conjugation-equivariant traceless K_h with exp(iK_h)=h and ||K_h||op≤3π. Its covariance is scalar ≤9π² I_E/r by adjoint irreducibility. Duhamel along h=exp(iK_h), using unitary left/right factors in the physical HS norm, converts (7) to

    E_h ||g R(h)−R(Φh)g||²₂,D ≤ 9π² Cκ(1+K) z.
    ||g−H_g||²₂,D ≤ C' κ(1+K) z,                                  (8)

where H_g is the Haar orthogonal projection of g onto {H:H R(h)=R(Φh)H for all h}. Indeed twice this squared distance equals the averaged group defect. Polar rounding is *not* assumed to yield a global unitary intertwiner for inequivalent multiplicities. This is the reason for the next physical step.

## 3. Unconditional native expansion for arbitrary type-A simple Lie actions

At each actual base on the original tower N=41ⁿ, use the fixed physical test mixture of the all-model normalizer theorem at parameter γ (possibly decreasing parameters), whose exact source is SHA256 e70ce84cd030f7445dd36c3ac4bf6ce82d08e00c7800f77d8009c65139508f62. It includes a true one-copy gap law, the true Lie-dispersion law, and the original full-dimension amplified winding/clock probes. The full-dimension flux provenance is SHA256 1ba5e9b4839daf81fede69b73d8655ff3d50a6ea40ec26ed7f2a539ab09c2ede, independent receipt fadec03c449e662b671ae9b7314d05a97fa65591523938ecb8c65cecfb050171. Fix 0<γ<1. Uniformly for every embedded **simple Lie algebra h isomorphic to su(d)** with N^γ≤r=d²−1≤N^(2−γ), even if its physical action on C^N is arbitrary reducible/nonisotypic,

    E_g Tr[(I−P_h) Ad_g P_h Ad_g*]/r ≥ N^(−1+η(γ))                (9)

for some fixed η(γ)>0 and all large n. No irreducibility or factor power of 41 is used in the representation analysis here. All h may depend on N and on the true base. The bounds apply unchanged to a fixed-positive-mass genuine marginal in the opposite-label physical joint law; there is no assumption of independent coordinates.

**Why K is uniform.** Every irreducible in the integrated physical SU(d) representation has dimension ≤N≤d^(2/γ), and d→∞. Weyl dimension grows monotonically in dominant Dynkin coefficients. An occupied node j has dimension at least binom(d,j), so is within bounded distance of an end. At each such bounded distance j, the dimension of Tω_j grows as a positive constant times d^(Tj) for fixed T, by the rectangular hook formula (duality treats the right end). Choosing T>2/γ+2 first bounds all coefficients. Every constituent thus belongs to a mixed tensor power of at most k(γ) copies of the defining representation and its dual: take tensor products of the appropriate fundamental exterior powers, and use the highest-weight tensor vector. For a unit vector ξ in this tensor product, E||Σ_j A^{(j)}ξ||²≤k Σ_j E||A^{(j)}ξ||²≤k², since each factor is A or −Aᵗ and E A²=I. Restricting to an invariant constituent gives K≤k², uniformly, also for arbitrary direct sums/multiplicities. This positive Casimir bound does not require a fixed-prime dimension sieve.

**Isotypic transport, including unequal multiplicities.** For any union S of irreducible equivalence classes let P_S be its physical isotypic projection. For either chosen automorphism Φ the intertwiner H_g satisfies H_gP_S=P_{ΦS}H_g, where the target union uses the induced permutation on *all* irreducible types (using the inverse convention gives the same permutation for the type-A outer involution); an absent type contributes zero. Therefore

    ||gP_Sg*−P_{ΦS}||₂,N ≤ 2||g−H_g||₂,N.                          (10)

The two central projections P_S and P_{ΦS} commute. If no single isotypic component has rank >3N/4 there is a union of rank in [N/4,3N/4]: take a component in that interval if present, else sum small ones until reaching N/4. The actual all-observable Lie dispersion for traceless P_S−tr_N(P_S)I bounds E||[P_S,gP_Sg*]||² below by N^−o(1)(3/16)², whereas (8),(10) bound it by C_γ E z on this probe. It cannot coexist with E z≤N^(−1+η) on the mixed law for a small η>0.

Otherwise let P_* be the unique isotypic giant of rank >3N/4. If Φ moves this type then P_{Φ*} has rank <N/4, so (10) implies ||g−H_g||²≥1/8 by the rank difference lower bound for two projections. Call such labels bad. On all other labels H_g is block diagonal for P_*. Thus E||gP_*g*−P_*||²≤C_γ E z on every component, paying the full trivial bound on bad labels using (8). For the actual one-copy gap q<1, its left-hand side is at least 2(1−q)(b/N)(1−b/N), b=N−rank P_*. Hence b≤C_γ N E_ν z. Under the assumed E_ν z≤N^(−1+η), taking η<γ/4 shows the giant type is nontrivial: otherwise h acts faithfully on the b-dimensional exception and r≤b² contradicts N^γ≤r. No approximation to an individual irreducible copy inside the multiplicity space was taken.

Fix h_* equal to the original action on P_* and zero on its complement. Its real dimension is exactly r by simplicity and nontriviality. On good labels, H_g on the giant has form v_Φ⊗B, with v_Φ a unitary implementing the equivalence of this single irreducible and its Φ-twist, and B an arbitrary matrix on its multiplicity space. This follows by Schur after selecting one equivalence; Φ retaining this isotypic type does not require equal multiplicities for *all the other* types. Take a polar unitary v_Φ⊗W on the giant, extend by a polar unitary of the exceptional block of H_g. The full block product is a closest unitary to H_g, including singular matrices, so is within 2||g−H_g||₂ of g; it normalizes the one fixed h_*. On bad labels squared distance to this group is ≤4≤32||g−H_g||². Thus the mean physical squared distance of these same true g to N(h_*) is ≤C_γ E z. The actual normalizer theorem at rank window γ lower-bounds it by N^(−1+η₀(γ)), for the same fixed test law and full original dimension. Taking η<min(γ/4,η₀/2) absorbs the fixed constants to prove (9).

Finally, if a true law has Q≥α E u Q u*, P is a rank-r leading eigenspace and t_r=Tr[(I−P)Q], then t_r≥α λ_r E Tr[(I−P)u P u*]. The Grassmann triangle therefore gives the same tail-versus-shape bound as for the irreducible theorem, now against *every* such exact type-A simple model, including arbitrary multiplicities in arbitrary block dimensions, with no nonlinear normalizer closeness hypothesis. It gives no spectral floor λ_r, and does not manufacture an exact or approximate su(d) identification of an arbitrary physical top eigenspace. These are separate open conditions.
