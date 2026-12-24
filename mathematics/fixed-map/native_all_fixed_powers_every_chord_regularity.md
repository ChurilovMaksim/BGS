# All fixed-power native chord regularity at every nonzero displacement (including directional limits)

**Stable claim:** BGS-TRACE-1177

**Literal setting.** F=Φ_τ L on T² (L=[[3,-4],[-2,3]], λ=3+√8), actual g of TRACE-659/747, τ=10^-80. Φ_τ is its Hamiltonian kick in the native convention B_0=-J∇g/(2π), J(q,p)=(p,-q), and B=(Φ_τ-id)/τ the periodic real displacement. This gives a classical geometric input toward fixed-power arithmetic stabilizer mixing. It is substantially stronger than product-area generic regularity of TRACE-957: for every positive integer r, and **every prescribed nonzero** a∈T², the two-dimensional endpoint chord map x↦F^r(x+a)-F^r(x) has nonidentically-zero real Jacobian determinant. In addition every directional normalized limit at a=0 is regular somewhere. No uniform semiclassical growing-r propagation is asserted.

## 1. Anisotropic finite-block supercontraction

Use G=LΦ_τ, a torus area-preserving analytic map with lift L y+ε(y), ε=L(Φ_τ-id). Let T f=f∘G and T_0 f=f∘L. Write each Fourier integer n in the eigenvectors of L^T as
n=A(1,-√2)+B'(1,√2),
A=(n_1-n_2/√2)/2, B'=(n_1+n_2/√2)/2.
Set ν_u(n)=|A|, ν_s(n)=|B'| and w(n)=exp(α[ν_s(n)-ν_u(n)]), α=10^-3. These are scalar Fourier weights, distinct from the kick displacement B. For n≠0,
ν_u(n)ν_s(n)=|2n_1²−n_2²|/8≥1/8,       ν_u(n)+ν_s(n)=max(|n_1|,|n_2|/√2)≥.4|n|_1.
Also ν_u+ν_s≤|n|_1, and |log w(n+k)-log w(n)|≤α|k|_1. On the zero-mean weighted Fourier ℓ¹ space, the bare Koopman is bounded by one; more sharply
||T_0^j|| ≤ exp[-α(λ^{j/2}-λ^{-j/2})/√2], j≥1,                  (1)
because its single nonzero column ratio is exp[-α((λ^j−1)ν_u+(1−λ^-j)ν_s)] and apply AM-GM with the Pell product ≥1/8. In one step the same column ratio is also ≤exp(-.3α |n|_1). This uses the integer quadratic norm, not a finite-frequency cutoff.

For explicit smallness, the actual g has sum of absolute Fourier coefficients <2, support |k|_1≤10, hence on strip |Im z|∞≤.002 its sup<3 and its Hamiltonian vector field B_0 has sup≤30, derivative sup (induced infinity norm) <10^4. These follow directly from e^{2π·10·.002}<1.14 and multiplying Fourier coefficients by 2π|k|. On |Im y|∞≤.001, the very short analytic flow stays inside the larger strip and displacement is ≤100τ, by its integral equation (standard complex ODE existence on the larger domain, which the stated bound keeps inside). Thus ||ε||strip≤1000τ=:δ. Its periodicity follows from the periodic Hamiltonian vector field. Also ||B−B_0||strip≤10^6τ by integrating B_0 along the same short flow. The latter constants are deliberately coarse.

For a single Fourier mode, T e(n·y)=e(L^Tn·y) ξ_n(y), ξ_n=e(n·ε(y)). On the strip, |ξ_n−1|≤2π|n|_1 δ exp(2π|n|_1 δ). Contour shifts separately in both coordinates give Fourier coefficient bounds with the factor exp(-2π·.001 |k|_1). Thus the difference column sum in ℓ¹_w is bounded by
exp(-.3α|n|_1) · 2π|n|_1 δ exp(2πδ|n|_1) · Σ_k exp[-(2π·.001−α)|k|_1].
The lattice sum is <10^6; 2πδ≪.0001 and sup_{s≥1}s exp(-.0002 s)≤5000. Therefore
                       ||T−T_0|| ≤ 10^14 τ =:D=10^-66.                 (2)
Both maps preserve area, so both preserve the zero-mean subspace, as used in (2). Fourier polynomial calculations extend by the weighted ℓ¹ boundedness. Whenever applying powers to an actual analytic function as below, its actual Fourier coefficients agree with those of this bounded operator: initially true by contour estimates, and inductively approximate the actual smooth finite composition by Fourier truncations, converging uniformly (ordinary smoothness) and in weighted ℓ¹ (inductive membership); apply bounded T and uniform composition, and compare coefficients. This does not suppose a uniform analytic strip for growing iterates.

For j0=16, λ^8>10^6, so (1) gives ||T_0^16||<e^-700; telescoping (2) gives ||T^16||≤e^-700+16D(1+D)^15≤4·10^-65. Since λ^16<10^13, the weighted 16-block ratio λ^16||T^16|| is <4·10^-52. For the intervening j<16, ||T^j||≤(1+D)^15<2. Consequently
Σ_(i≥0) λ^i||T^i|| ≤10^14,            Σ_(i≥0) λ^i||T_0^i|| ≤10^14.    (3)
All operator norms here are on zero-mean ℓ¹_w. Summing the telescoping formula for T^i−T_0^i with those absolute weights yields
Σ_(i≥1) λ^i||T^i−T_0^i||
 ≤ λ D (Σ λ^i||T^i||)(Σ λ^i||T_0^i||) < 6·10^-38.                  (4)
This controls the **expanding weight λ^i** in late-clock stable projections. It is not forward orbit linearization up to arbitrary r.

## 2. Pairwise independent vector Fourier witnesses, uniformly for all r

B has zero spatial mean: integrate Φ_τ(y)-y=∫_0^τ B_0(Φ_t(y))dt and use preservation of area and ∫B_0=0. B_0 also has zero mean. Contour bounds on B−B_0 as in §1 give ||B−B_0||_(ℓ¹_w;∞)≤10^12τ (the same lattice sum <10^6), and finite Fourier support gives ||B_0||_(ℓ¹_w;∞)<100. Define the periodic lifted displacement
D_r(y)=[F^r(L^-1 y)−L^{r-1}y]/τ
      =Σ_(i=0)^(r-1) L^{r-1-i} B(G^i y),                           (5)
by iteration. Its two normalized scalar components are
H_r^u=λ^{1-r} ℓ_u·D_r =Σ_(i<r) λ^-i ℓ_u·T^i B,
H_r^s=λ^{r-1} ℓ_s·D_r =Σ_(i<r) λ^i ℓ_s·T^i B,
where ℓ_u=(1,-√2), ℓ_s=(1,√2) are left eigenvectors of L. These normalization factors are finite and invertible for every r. From (3)-(4), replacing B by B_0 and T by T_0 in either sum gives weighted norm error <10^-34 (including ||ℓ||_1<3):
≤3[10^14·10^12τ + (6·10^-38)·100] <10^-34.
The negative weights λ^-i in H_r^u are bounded by the positive weights just estimated. This bound is uniform over every finite r, not a bound on unnormalized derivatives of F^r.

Let k range over D={e_1,e_2,e_1+e_2}. In the bare polynomial B_0∘L^i, the coefficient at any k∈D is zero for i≥1: its preimage under (L^T)^i is (S^T)^i k, S=L^-1, with second integer coordinate ≥3 (S^T is positive), while g and B_0 have vertical Fourier degree one. Thus in both projected normalized sums the coefficient at k is within 2·10^-34 of the corresponding coefficient of ℓ_u B_0 or ℓ_s B_0, since w(k) is within a fixed factor of one (<2).

Exactly Bhat_0(k)=-i J k g_k, with g_(1,0)=1/20-i/200, g_(0,1)=e^(-iα_0)/200 and g_(1,1)=-e^(-iα_0)/400, directly expanding r(q+1/2) cos(2π p−α_0)/100. All moduli ≥1/400. For every distinct pair k,l in D, the two complex 2-vector coefficients (ℓ_u·Bhat_0, ℓ_s·Bhat_0) are linearly independent: determinant modulus =2√2 |g_k g_l det(k,l)| ≥ 2√2/(400²)>10^-5. Their component magnitudes are bounded by a fixed small constant; the preceding uniform tiny perturbation cannot make the determinant zero. As the normalization of the two components is an invertible real matrix for each r, we conclude:

**For every integer r≥1, any two of the three actual complex vector Fourier coefficients Dhat_r(k), k∈D, are linearly independent over C.**                         (6)

For a prescribed a≠0 mod Z², set b=L a mod Z². The periodic vector part of the lift F^r(x+a)−F^r(x) is τ[D_r(Lx+b)−D_r(Lx)]. At least two k∈D have e(k·b)−1 nonzero (if any two are zero, both coordinates of b are zero mod one). Their surviving Fourier vectors are independent by (6). Hence the image of this chord difference cannot lie in any affine real line; if it did, a nonzero real linear functional would annihilate every nonzero Fourier coefficient. The same conclusion holds for x↦DF^r(x)e with any nonzero real direction e: periodic part is τ D D_r(Lx) L e; at least two k∈D have k·Le≠0, and (6) applies again.

## 3. Exact symplectic rank-one obstruction and analytic cylinder lemma

We now upgrade non-affine-line image to a nonzero two-dimensional Jacobian somewhere. Suppose det D_x[F^r(x+a)−F^r(x)] is identically zero. Write C=F^r ◦ T_a ◦ F^-r with T_a translation; a coherent torus lift of C is z+d(z), where d is periodic (C is isotopic to identity). Its displacement composed with F^r is exactly F^r(x+a)−F^r(x), up to a constant integer lift choice. Because DF^r invertible the assumed vanishing gives det Dd≡0. Since C is symplectic, det(I+Dd)=1, and in dimension 2 this implies tr Dd=0. Thus d is a periodic divergencefree vector field. By the elementary Fourier/Hodge decomposition it is c+J∇H with constant vector c and real analytic periodic real H: at every nonzero integer Fourier mode n the divergencefree coefficient is perpendicular to n, so divide its scalar Jn coefficient by 2πi; exponential Fourier decay is preserved. Since J invertible, det Hess H≡0.

**Elementary analytic cylinder lemma.** For real analytic H on R² with det Hess H≡0, if Hess is not identically zero choose a patch of rank one. By the constant-rank theorem its gradient is locally a smooth function G(t) of one scalar local coordinate t, with G'(t)≠0 and ∇t≠0. The symmetry of Hess H=G'(t)⊗∇t implies ∇t is parallel to G'(t). Hence within each level t=t_0 the tangent is along the constant direction perpendicular to G'(t_0); every local level curve is a straight segment and ∇H is constant on it. Restriction of the analytic gradient to the full real straight line gives a real analytic one-variable function, constant on a segment and therefore on the entire line. Distinct nearby t values have distinct gradient vectors (shrink patch so G injective); their complete lines cannot meet, hence are parallel. All kernel directions on that patch are therefore one fixed line. Analytic continuation of Hess H applied to that fixed direction now shows it vanishes everywhere. Consequently the image of ∇H lies in one affine real line globally (derivative in that direction is zero and the component parallel to that direction has zero gradient). If H is periodic, its gradient has zero mean; the line can be taken through zero. If Hess identically zero the conclusion is even simpler. This argument proves the needed cylinder statement directly without a global smooth surface classification.

Applying the lemma to H shows d(z) takes values in one affine line, and hence so does d(F^r(x)), contradicting §2's independent Fourier coefficients. This proves the full-rank witness for each nonzero prescribed a.

For the directional limit e, define X(z)=DF^r(F^-r z)e, the pushforward of the constant vector field. It is divergencefree because F^r preserves area (equivalently its flow F^r T_{te} F^-r preserves area for every real t). If det D_x[DF^r(x)e] were identically zero, invertibility again implies det D_z X=0. The same divergencefree Fourier decomposition and analytic cylinder argument would force X, and hence DF^r(x)e, into an affine line, contradicting the derivative witness of §2.

Thus for every fixed r≥1, the Jacobian determinant of the normalized chord map
x↦ [F^r(x+a)−F^r(x)−L^r a]/|a|_2
is nontrivial for every centered nonzero a and for all limiting directions at zero. The family has compact analytic closure for each fixed r by smooth divided differences on a smaller analytic strip (r held fixed). In particular its degenerate-Jacobian set can be made uniformly small in x for all such a, by compactness and the analytic zero-set argument. This is the exact missing classical **every-shift, every-fixed-power** regularity input; it is not merely a generic statement for product measure. The argument for all r relies on anisotropic supercontraction of the bare Pell map and not on extrapolating the tiny coupling to arbitrary r.

**Next quantum step, not claimed here:** construct finite-iterate doubled torus FIO charts for Ad(U_N^r) and adapt the cohomological Gram cancellation to those local generating functions without a global short center graph. The input good/bad cutoff must be applied on the true incoming center coordinate, where its norm on sparse Weyl lattice is small. The leading stationary phase difference needs a cohomology argument in incoming/outgoing center coordinates; the global symplectic doubled lift may supply it. The result above removes the previous possible fixed-shift caustic obstruction, but alone does not prove split fixed-power quantum mixing, renewal, or BGS.
