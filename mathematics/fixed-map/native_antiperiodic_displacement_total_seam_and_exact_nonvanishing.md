# Actual half-clock anti-periodic displacement sector: broad total-monitor seam, primitive reduction, and exact signed nonvanishing

**Registry:** BGS-TRACE-1985. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Complementary raw theorem.** Retain the literal physical odd tower N=41^n, τ=10^-80, actual physical one-copy Weyl adjoint Q=Ad U_N, and full W6 rooted coefficient β_{N,m}. For m=2h on a fixed positive Heisenberg band, set
\[
 H_-=\ker(L^h+I:\mathbb T^2\to\mathbb T^2),\qquad
 H_+=G_h=\ker(L^h-I),\qquad G=G_{2h}.
\]
This note treats every nonzero **anti-periodic structural displacement** in H_-, distinct from the period-h displacement subgroup H_+ treated in the cyclic difference fold. Its exact compatible twist average is a true positive squared SECOND-power trace on the period-h Bloch return. The finite physical cut yields a broad same-sign total-Weyl monitor with a swap seam. The genuine scalar and physical swap invariants supply a baseline of 2; the actual retained distinct primitive geometric sector after subtracting both baselines is nonzero at every such clock at the literal coupling, by an exact negative bare witness and qualitative Lindemann–Weierstrass. Neither a quantitative nonzero lower bound nor a sign or limit at τ is claimed.

## 1. Exact annihilator and actual total-monitor cyclic fold

Use the exact cut conventions of [proper-period cyclic difference fold](native_proper_period_displacement_exact_cyclic_difference_fold.md), with T=S^T, R=T^T, L=JTJ^-1, physical compatible twist table Θ_m=ker(R^m−I), and physical winding pairing in T coordinates. Put A=T^h. Since T^{2h}−I=(A−I)(A+I), the windings of H_- are exactly (A−I)n for n∈Z² as lifts vary. Its annihilator is therefore Θ_h=ker(R^h−I), not the anti-periodic twists of the preceding difference fold. Every ξ∈Θ_h is already a compatible h-return, so the exact 2h-return is the square of that finite unitary (up to a common scalar irrelevant to its squared trace). Exact Fourier identity gives
\[
 E_-(h)=\mathbb E_{\xi\in\Theta_h}|\operatorname{Tr}(U_{N,h,\xi}^2)|^2
       =\sum_{v\in H_-}\sum_{x\in G}\beta(x+v)\overline{\beta(x)}.
\tag{1}
\]
Uniform probability on Θ_h incurs no extra group-order factor. On the right every ordered rooted pair is counted once.

As in the preceding fold cut the step at \(s_N=\lceil64\tau N\rceil\), with uniform operator error ε_N=2^{-s_N}. Every cut entry in ordinary Weyl label d→d' has a unique allowed integer Fourier innovation n≡d'−Td modN with |n|∞≤9s_N and adapted components bounded by16s_N. Its exact base phase is e(n·s) at native date s. Let d_{a,j}, n_{a,j} be the two blocks a=0,1, 0≤j<h; the seam of a true one-copy 2h closed history is d_{0,h}=d_{1,0}, d_{1,h}=d_{0,0}. Set w_a=Σ_{j<h}T^{h−1−j}n_{a,j}; total base Fourier index is w=A w_0+w_1. The Θ_h average retains exactly w∈(A−I)Z², equivalently w_0+w_1∈(A−I)Z². This means the unique real periodic lift
\[
     r_{j+1}=Tr_j+n_{0,j}+n_{1,j},\qquad r_h=r_0,
                   \quad r_0=(I-A)^{-1}(w_0+w_1)
\tag{2}
\]
is integral. The stable/unstable geometric series with forcing≤32s_N bound this entire length-h lift in the same adapted box G_b of radius4096τN used for the difference fold; no h-dependent prefactor. The ordinary pair SUM s_j=d_{0,j}+d_{1,j} modulo N satisfies the corresponding modular recurrence and s_h=s_0. Thus s_j−r_j=T^j z modN for some z with (T^h−I)z=0. Conversely if all sums s_j lie in T^j z+G_b modN for such z, take the unique integral lifts r_j in G_b. The congruence recurrence is an equality since the adapted norm of the difference lattice vector is ≤(1+λ)4096τN+32s_N, strictly smaller than any nonzero N-lattice vector; the common end sums/centers give r_h=r_0. Uniqueness of the real periodic solution gives exactly (2) and hence the selected Fourier-index condition, and uniquely determines z. This is a once-counted fold even though individual snapshot apertures can overlap.

Let P_{z,j}^{sum} be the projection in the two-copy ordinary Weyl space onto d_0+d_1∈T^j z+G_b; let S_ex be the exchange of the two adjoint-copy legs. Define
\[
 B_z^{sum}=P_{z,h}^{sum}(Q\otimes Q)P_{z,h-1}^{sum}
                         \cdots(Q\otimes Q)P_{z,0}^{sum}.
\]
The exact cut expansion with swap seam, followed by the same telescoping estimates as the previous difference fold (dimension N^4, at most N² centers, two tensors in each h-step) yields
\[
 \boxed{\quad
 E_-(h)=\sum_{\substack{z\bmod N\\(T^h-I)z=0}}
                          \operatorname{Tr}(S_{ex} B_z^{sum})
             +O(N^6 m\epsilon_N(1+\epsilon_N)^m).
 \quad}                                                     \tag{3}
\]
The cut identity itself has zero error. This uses sum monitoring of the ordinary Q⊗Q copies, not a conjugation of one copy and not a generic independently sampled phase monitor.

By the tower matrix valuation proof of the unique-center companion, the moving-center group is precisely 41^{n-s}(Z/N)^2 where s=0 for 5∤h, and s=min(n,1+v_{41}(h)) otherwise (T^5−I=41B, detB=−4 and the simultaneous binomial lift). In particular when 5∤h it is trivial. On that entire clock class the monitor is static P^{sum}, independent of h. Set C_N^{sum}=P^{sum}(Q⊗Q)P^{sum}; it commutes with S_ex. Equation (3) becomes the exact signed symmetric/antisymmetric trace difference of its two restrictions, up to exponential error.

## 2. Two genuine stationary seam contributions and retained primitive correction

On End(H⊗H) with H=C^N, Q⊗Q fixes pointwise both identity and the physical tensor exchange R_phys. These two independent operators are symmetric under the copy exchange S_ex (which on this operator space acts by A↦R_phys A R_phys). Both have ordinary total Weyl label zero: the identity is the scalar tensor and R_phys has the exact expansion N^-1Σ_d W_d⊗W_d^* in the ordinary one-copy unnormalized unitary Weyl basis. Thus every P_{z,j}^{sum} either fixes or kills their entire span, and preserves its orthogonal complement. At z=0 they give exactly +2 to the seam trace. At a nonzero returned z they cannot survive every date: otherwise T^j z has a short lift in the symmetric small box G_b for all j and closure. Consecutive short lifts follow homogeneous T exactly because the box is much smaller than the N-lattice jump threshold, and the real h-periodic homogeneous lift is zero. This forces z=0, contradiction. Consequently if B_{z,⊥}^{sum} denotes the complement of the two invariants,
\[
      E_-(h)-2=\sum_{z:(T^h-I)z=0}
             \operatorname{Tr}(S_{ex} B_{z,\perp}^{sum})
                  +O(e^{-c_\tau N}).                           \tag{4}
\]
In particular for 5∤h this is the signed symmetric/antisymmetric static seam difference after removing the two fixed invariant directions from the symmetric part, not just the scalar. No gap on the remaining broad monitor is asserted.

Define the ACTUAL retained anti-periodic displacement score
\[
 R_-(\tau)=\sum_{\substack{x,y\text{least period }2h\\{}[x]\ne[y],\;y-x\in H_-}}\beta(y)\overline{\beta(x)}.
\tag{5}
\]
Here [x] is the geometric cycle, so v=0 is already excluded. We prove uniformly
\[
               \boxed{R_-(\tau)=E_-(h)-2+O(e^{-c_\tau' N}).}       \tag{6}
\]
First the literal zero displacement contribution is H_2=1+O(e^-cm) by TRACE1249. For every primitive x the same-geometric pair y=L^h x has nonzero displacement in H_-, since L^h y=x. Its full mass is exactly Σ_prim|β(x)|²=1+O(e^-cm) by true cyclic coefficient invariance and primitive squared-mass trim. All other nonzero lags j≠h have gcd(j,m)≤m/3, and for each v∈H_- the equation (L^j−I)x=v has fiber cardinal ≤D_gcd by integer Bézout. Since |H_-|=|det(L^h+I)|=λ^h+λ^-h+2=O(e^{Hm/2}), their total raw absolute mass is bounded by O(m e^{5Hm/6}) times the literal pointwise product bound C e^{−(H−κ)m} with κ≪H/6. Thus all other same-orbit corrections are exponentially small.

For imprimitive endpoints with period d<m other than h, d≤m/3 and the direct count D_d|H_-| gives the same exponential suppression. The exceptional endpoint x∈G_h need NOT force y∈G_h in this anti case. Use the genuine signed repetition bound instead: TRACE684 exact W17, with repetition p=2, d=h, gives on G_h
\[
           \sup_{\chi\in\widehat G}\left|
                     \sum_{x\in G_h}\beta_{N,2h}(x)\chi(x)\right|
                         \le C N e^{-c h},
\tag{7}
\]
because restricting any character to G_h is a unit-Wiener mark. The full actual all-character transform on G is bounded by N. Expand the constraint v∈H_- by uniform annihilator-character average. The whole complex mixed endpoint subtotal with x∈G_h is the corresponding product of transforms, one of which is bounded by (7), the other by N. Hence it is exponentially small, and likewise for y∈G_h. Their overlap x,y∈G_h forces v∈H_-∩H_+ which is killed by 2, at most four shifts, so its absolute mass is exponentially small by D_h count. Removing the v=0 part here also costs only the exponentially small improper squared mass. This is actual signed selected removal, not transfer of a full imprimitive sum to an arbitrary mask. First remove the complete union of the two exceptional endpoint events by exact inclusion-exclusion; the remaining improper endpoints or same-geometric pairs have the positive absolute bounds above. In particular no subset of the signed exceptional block is claimed small without a new bound. Thus (6) holds. Equations (4) and (6) give the true primitive distinct-geometric anti-periodic displacement sector at raw precision e^-cN.

## 3. Bare witness and exact algebraic nonattainment for the retained anti sector

Let b_{N,m}(x;t) for real t be the exact finite all-twist Fourier coefficient of the true rational plane propagators with kick parameter t on the same structural group G. By TRACE1242 every rational-twist return is a finite exponential polynomial with algebraic coefficients and real algebraic frequencies (the finite algebraic Hermitian generators' spectral projections supply the expansion); Fourier inversion algebraic. Real-line conjugate simply negates frequencies. Thus the finite fixed-mask subtotal defining R_-(t) in (5), using the structural primitive and distinct-geometric labels, is such an exponential polynomial. At t=τ this is the actual W6 sector. No stationary continuation at nonliteral arbitrarily large t is used.

At bare t=0 every coefficient has modulus D_m^-1/2, where D_m=|G|. The exact bare quadratic chirp χ(x) (up to a common unit scalar) has polarization
\[
             \chi(x+v)/(\chi(x)\chi(v))=e(N\det(Dx,v)),\qquad D=L^m-I
\tag{8}
\]
in the physical forward label convention of physical_arithmetic_radical_suppression_20261204 §3. The pairing B_0(x,v)=e(det(Dx,v)) on G is perfect, and bare autocorrelation equals 1 on K_N=G[N] and 0 otherwise (same source §3). On the 41 tower L^h+I is invertible modulo N for every h, since both split eigenvalues modulo41 have order5. Therefore H_-∩K_N={0}, so E_-(h;0)=1 exactly by (1).

At bare the zero displacement mass is 1, and the primitive geometric half-reroot mass is |P_m|/D_m=1+O(m λ^-m/2). Other same-geo lags and non-half improper periods are absolutely exponentially small by the same counting argument in §2. To excise the exceptional bare repeated endpoints x∈G_h one cannot use (7) at t=0 (it is a literal nonlinear oscillatory bound). Instead use the exact finite chirp arithmetic.

For x∈H_+=G_h and v∈H_-, take \(n_h=(L^h-I)\widetilde x\in\mathbb Z^2\). Then \(D\widetilde x=(L^h+I)n_h\) and, by symplecticity,
\[
 \det(D\tilde x,v)=\det(n_h,(L^{-h}+I)v)=0\pmod1 .
\]
Thus H_+ is orthogonal to H_- under B_0. The pairing is symmetric modulo one: expanding det(L^m x,L^m v)=det(x,v) gives det(Dx,v)−det(Dv,x)=−det(Dx,Dv), an integer on G. Their orders multiply exactly to D_m by the determinant factorization, so perfection of B_0 implies H_+ is the full annihilator of H_-. The restriction radical of B_0 on H_- is H_-∩H_+ (killed by 2), of order ≤4. Multiplication by odd N is invertible on H_- because H_-[N]=0, so B_0^N has the same restricted radical. Applying (8) and exact group orthogonality to the finite Gauss sum gives
\[
   \left|\sum_{v\in H_-}\chi(v)\right|^2
   =\sum_{u\in H_-}\chi(u)\sum_{v\in H_-}B_0(v,u)^N
   \le4|H_-|.
\tag{9}
\]
Here the formula is the ordinary expansion of squared modulus using χ(v+u)overline{χ(v)}; only radical terms survive and each has modulus |H_-|. It does not require invertibility of 2 on H_- or a prime field. Using orthogonality of H_+ to H_-, every product b(x+v;0)overline{b(x;0)} for x∈H_+,v∈H_- equals χ(v)/D_m. Hence its complete repeated-endpoint subtotal equals (D_h/D_m)Σ_{v∈H_-}χ(v), of modulus at most 2 D_h√|H_-|/D_m=O(λ^-h/2), since D_m=D_h|H_-|. The other repeated endpoint has the conjugate bound, and their overlap again costs at most 4D_h/D_m absolutely. The excluded zero displacement from these repeated sums is ≤D_h/D_m. This proves exponentially small **signed** mixed repetition removal at the bare endpoint, separately from W17 at τ.

Combining the exact bare total, zero displacement and primitive half-reroot diagonal with the stated corrections gives
\[
                     \boxed{R_-(0)=-1+O(m^C e^{-c m}).}             \tag{10}
\]
Thus it is strictly negative for all sufficiently large N on the fixed band, including h divisible by the bare order. The exact elementary evaluation lemma used in the reviewed W6 radical/cross nonvanishing theorem (EXT-POPESCU-2023 Theorem3.2, arXiv:2306.14352v2) says: a finite exponential polynomial with algebraic coefficients and algebraic real frequencies which equals an algebraic c at nonzero algebraic τ must be that constant identically, by grouping distinct exponents and linear independence over algebraic numbers of their exponentials. Since (10) is nonzero, the actual R_-(τ) is nonzero. Any nonzero nonnegative algebraic-weighted finite sum of these clocks has strictly negative bare value and therefore is nonzero at τ as well (if algebraic it must equal that exact bare sum). If some actual sequence tends to zero, its values are eventually different from the bare witness and hence transcendental. These are exact qualitative statements on a true selected native signed sector, not a numerical lower bound, sign result or contradiction to a zero limit.

## 4. Scope and remaining broad problem

The adjacent period-h displacement subgroup H_+ gave a static **difference** seam with scalar pedestal1 for every h on the tower; the present anti subgroup H_- gives a broad **total** seam with pedestal2 and zero center for 5∤h. Their selected retained interference scores (primitive distinct geometric) must not be conflated, nor summed as if disjoint without handling their finite 2-torsion intersection. The exact folded raw trace and nonvanishing witness are useful tests of any proof claiming exact deletion or replacing all relative phases by independent ones. The full fixed pin contains very many displacements outside both proper subgroups; even within (4), no broad norm or nonstationary symmetric/antisymmetric trace cancellation proved. Full BGS/Sine₂ and the actual normalised 8/3 remain unresolved.

**Dependencies.** TRACE522/502/1613/1763 exact physical cut and Bloch character chronology as in earlier difference fold, TRACE1458 exact 41-adic valuations (elementary proof in unique-center companion), TRACE1249 true pressure and primitive squared trim, TRACE684 W17 exact signed repeated-root all-character cap, physical_arithmetic_radical_suppression_20261204 §3 exact bare phase polarization/autocorrelation, TRACE1242 algebraic finite all-twist Fourier family and registered EXT-POPESCU-2023 Theorem3.2. New integer sum fold, all-center pedestal, mixed repeat correction in both regimes and bare subgroup Gauss witness are proved here. Separate finite and Lean controls concern narrow arithmetic and trace identities, not native broad spectral gap or LW formalization.
