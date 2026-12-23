# Microscopic equivalence of a one-site opening and a logarithmic Krylov opening

**BGS-TRACE-1062.**

Let W be the literal U_N, or the actual weak-rail cut unitary from the separate Poisson-square stability theorem, and e a unit coordinate vector (for the cut version, within a fixed weak-rail aperture). For k=floor(log N/(12 log 200)), the native short-entry bound and (for W cut only) telescoping give sup_{1≤j<k}|<e,W^j e>|≤ε_N=O(N^{-5/12}+k τ R²/N). For a fixed aperture R this is O(N^{-5/12}), and k²ε_N=o(1). The argument below works for any unitary with a normalized seed satisfying k²ε=o(1) and (C k ε)^{1/(k−1)}<ρ<1. No control of the closed spectrum is asserted.

Let E_j=span(e,We,...,W^{j−1}e), Q_j=I−P_{E_j}, A_j=Q_j W Q_j restricted to E_j^⊥. Write v for the normalized orthogonal residual of W^{k−1} e against E_{k−1}; v=p(W)e, p a normalized polynomial of degree k−1. For G the (k−1)x(k−1) Gram of the previous powers, ||G−I||_{1→1}≤(k−2)ε, and the column b of inner products with W^{k−1}e has ||b||_1≤(k−1)ε, ||b||∞≤ε. Hence c=G^{-1}b has ||c||_1=O(kε) and normalization residual norm²=1−b*G^{-1}b=1−O(k ε²). Thus ||p−λ^{k−1}||_{Wiener}=O(kε). The subspace E_k has exactly dimension k.

Define A_v=(I−vv*) W (I−vv*) on v^⊥. Decomposition v^⊥=E_{k−1}⊕E_k^⊥ makes A_v block upper triangular, since W E_{k−1}⊂E_k. Its blocks are D=P_{E_{k−1}} W restricted to E_{k−1}, and A_k. In power basis D is the companion matrix with shift columns and final coefficient vector c. Each eigenvalue λ of D satisfies λ^{k−1}=Σ_{j=0}^{k−2} c_j λ^j. Since D is a contraction, |λ|≤1 and |λ|^{k−1}≤||c||_1; hence its eigenvalues have |λ|≤ρ<1 for all sufficiently large N, with ρ=200^{-4} admissible for the literal short-entry rate and fixed R. D's normalized Poisson resonance density is O_a(k/N) uniformly.

For a unit vector u write g_u(z)=<u,(I−zW)^{-1}u>, |z|<1. Re g_u(z)≥1/2 by scalar spectral resolution. Set μ=μ_e, h(λ)=|p(λ)|² on |λ|=1, uniquely extended as a Laurent polynomial. Its coefficients obey ||h−1||_W=O(k ε), degree range [−(k−1),k−1]. Because μ_v=h μ, exact Laurent division gives

g_v(z)=h(1/z) g_e(z)+R(z),
R(z)=∫ [h(λ)−h(1/z)]/(1−zλ) dμ(λ).

For ℓ>0, (λ^ℓ−z^{-ℓ})/(1−zλ)=−Σ_{j=0}^{ℓ−1}λ^j z^{j−ℓ}; for ℓ=−p<0 the quotient equals Σ_{j=0}^{p−1} λ^{j−p} z^j. Thus on e^{-2a/N}≤|z|≤e^{-a/(2N)} each quotient costs ≤k e^{2ak/N}, and ||R||∞≤k e^{2ak/N}||h−1||_W=O_a(k²ε). Also h(1/z)−1=O_a(kε). Divide by g_e, whose real part is ≥1/2: g_v/g_e=1+O_a(k²ε) uniformly on that annulus. For large N its logarithm is single-valued by the disk around 1, with sup O_a(k²ε), and Cauchy on disks of radius c_a/N around |z|=e^{-a/N} gives N^{-1}|z(log(g_v/g_e))'|=O_a(k²ε).

Jacobi's complementary-minor identity yields det(I−zA_u)=det(I−zW)g_u(z) for each rank-one opening u. For any contraction B of dimension d≤N, define the positive microscopic resonance density
ρ_{B,a}(θ)=d/N+(2/N) Re Σ_{m≥1} (e^{-a/N+iθ})^m Tr B^m = N^{-1}Σ_{λ∈spec B} (1−|zλ|²)/|1−zλ|²,
with algebraic multiplicities. It has mean d/N≤1 and remains valid for nonnormal B. Logarithmic differentiation of Jacobi, together with the triangular decomposition, proves the pointwise uniform comparison
||ρ_{A_k,a}−ρ_{A_1,a}||∞≤C_a(k²ε+k/N)=o(1).
The constant term in A_v vs A_1 cancels; subtracting D costs O(k/N). In particular all fixed-threshold square tails have the same uniform-integrability status, and the entire Poisson-square energies differ by o(1) without assuming bounded energies: integrate |ρ_k−ρ_1|(ρ_k+ρ_1) using their masses. For higher powers, bounded difference similarly transfers uniform integrability at every fixed p via tail inequalities, but absolute p-energy difference need not tend to zero without bounds.

Moreover this compares the complete physical weighted band energy E_w(B)=Σ_{m≥1} w(m/N)|Tr B^m/N|² for any fixed continuous compactly supported weight w on positive clocks with piecewise C¹ derivative of bounded variation (canonical squared tent included). In the even multiplier W_{N,a}(m)=e^{2a|m|/N}w(|m|/N) (set W(0)=0 for band away from zero), the discrete second differences sum to O_a(1/N), while ∑|W|=O_a(N). The trigonometric kernel has absolute bound min(CN,C/[N dist(θ,2πZ)²]) by twice summation by parts, so convolution on the circle has L¹ operator norm O_a(1) uniformly. Parseval and symmetry give E_w(B)=1/2 ∫ρ_B T_Wρ_B dθ/(2π). Thus absolute |E_w(A_k)−E_w(A_1)|≤1/2 ||ρ_k−ρ_1||∞·||T_W(ρ_k+ρ_1)||_1=o(1), even for unbounded native band energies.

This deflates Θ(log N) Krylov directions while preserving, to o(1), the entire weighted band energy of the original ONE-SITE OPEN map and microscopic Poisson-square energy. It is not a proof of the closed W energy/UI: the one-site Schur correction is only bounded, not small, and A_k's actual resonances remain uncontrolled. The companion determinant/triangular factorization is exact; no independence or asymptotic rotation averaging is used.

## Matrix-valued block extension: growing actual coordinate aperture

Let J:C^r→C^N be a coordinate-column isometry, P=JJ*, E_j=span_{0≤i<j} W^i ran J, A_{E_j}=Q_j W Q_j. Assume ||M_i||=||J*W^iJ||≤ε for 1≤|i|<k, where kε=o(1), r k²ε=o(1), rk/N=o(1), and (Ckε)^{1/(k−1)}≤ρ<1. Negative moments are adjoints. Native entry bound gives ε≤r 200^k/√N for original U; for weak-rail cut W add C k τ R²/N. For r≤C N^{1/6} and k=floor(logN/(12 log200)), ε=O(N^{-1/4}+kτN^{-2/3}) and all conditions hold, with ρ=200^{-2} admissible. More generally on original U, for fixed 0<δ<1/4 choose r≤N^{1/4−δ}, k=floor(δ logN/log200); then r k²ε=O(k²N^{-δ}), and (Ckε)^{1/(k−1)}≤ρ_δ<1. The growing-aperture result compares OPEN maps, not closed energy.

Use block Gram G_{ij}=J*(W^i)*W^jJ on (C^r)^{k−1}. In the induced norm based on sum of Euclidean norms and the associated block column norm, ||G−I||≤(k−2)ε. Solving G c=b for b_i=J*(W^i)*W^{k−1}J yields ∑||c_i||≤(k−1)ε/(1−(k−2)ε); e.g. apply the same bound on the Banach space of sequences of r×r matrices with sum of operator norms. Orthogonal residual Y=W^{k−1}J−Σ W^i J c_i has Y*Y=H=I−b*G^{-1}b, ||H−I||≤ε∑||c_i||=O(kε²). Thus V=Y H^{-1/2}=Σ W^i J C_i is an isometry, orthogonal to E_{k−1}. With L=k−1, ∑||C_i−δ_{iL}I||=O(kε), including leading normalization. Since the full Gram on k powers is invertible, dim E_k=rk.

Compression to V^⊥ has exact triangular block decomposition E_{k−1}⊕E_k^⊥, blocks D and A_{E_k}. In the block powers basis D has block companion shape, characteristic polynomial det(λ^L I−Σ λ^i c_i). This follows by eliminating the upper shifts, first for λ≠0 and then polynomially, or taking a left eigenvector. The compression is a contraction, hence for any eigenvalue |λ|≤1, and its pencil gives |λ|^L≤∑||c_i||. The D Poisson resonance density is uniformly O_a(rk/N).

Define G_J(z)=J*(I−zW)^{-1}J and G_V analogously. The Hermitian parts are ≥I/2, in particular ||G_J^{-1}||≤2. Let P(λ)=Σ λ^i C_i, P^sharp(λ)=Σ λ^{−i} C_i*. Matrix spectral measure and the same exact Laurent quotients as scalar case give
G_V = P^sharp(1/z) G_J P(1/z)+R, with ||R||≤ C_a k² ε
on the microscopic annulus: the pair (L,L) has zero quotient, and the sum of operator norm products over all other pairs is O(kε). Here noncommutation is retained explicitly. In particular P(1/z)=z^{-L}(I+E_+) and P^sharp(1/z)=z^L(I+E_−), with ||E_±||=O(kε). Factoring G_V=P^sharp(1/z)(G_J+E)P(1/z), E=(P^sharp)^{-1} R P^{-1}, gives ||E||=O_a(k²ε). Thus
det G_V/det G_J = det(I+E_−) det(I+G_J^{-1}E) det(I+E_+).
Each factor possesses an analytic matrix-log trace near I, giving one analytic scalar logarithm of the ratio bounded by C_a r k² ε. This avoids treating G_J and the polynomial matrices as commuting, and uses no upper bound on ||G_J||. Cauchy at radius e^{-a/N} gives normalized derivative O_a(r k² ε).

The block Jacobi identity for rank r, det(I−zA_{ran J})=det(I−zW) det G_J, and likewise V, followed by triangular decomposition, proves
||ρ_{A_{E_k},a}−ρ_{A_{ran J},a}||∞≤ C_a(r k² ε+rk/N)=o(1).
The same mass and uniformly integrable band-multiplier argument proves absolute o(1) difference in the full canonical energy (no preassumed bound) and square Poisson energy, and transfer of all fixed-p uniform-integrability conditions, even when r grows as indicated. In particular the native map can delete N^{1/4−δ} logN block Krylov directions without extra microscopic energy loss beyond its initial N^{1/4−δ}-coordinate opening. This is a true physical-map comparison for an explicit coordinate aperture with arbitrary seed coordinates (and for weak-rail cut within its allowed range); it does not bound the high-energy difference between the large opening and the original closed map. For fixed r, especially r=1, the rank-r all-order Schur correction is only O_a(r), yielding equivalence of closed/open square UI but not closed-energy equality.

## Arc masses at the unsmoothed Abel boundary

The log determinant ratio proof is uniform on the larger annulus e^{-2a/N}≤|z|<1; no lower distance from the unit circle is used until Cauchy differentiation. Integrate the angular derivative without Cauchy. The unnormalized positive harmonic resonance arc mass of A is N times the integral of ρ_{A,a} on that arc (normalized angle); radial Abel limit gives the positive Poisson kernels of its strictly interior poles plus actual point masses at its unit-circle eigenvalues. The difference between the rank-r openings ran V and ran J has equal dimension; its unnormalized arc integral is minus 1/π times the difference of the endpoint imaginary parts of the chosen log ratio, hence O(r k² ε) uniformly in radius close to 1 and in the endpoints. Subtract the D block's mass O(r k |I|) (angular length in radians), uniformly due to the fixed radius ρ<1. The unit-circle eigenvalues of a compression of a unitary are genuine eigenvectors of the unitary orthogonal to the aperture: equality in the contraction norm forces zero deleted component. The dark spaces for ran J and E_k coincide, since for an eigenvector orthogonality to J implies orthogonality to each W^j J and conversely. Therefore common point masses cancel in the difference, including at the arc endpoints, and Abel limit yields the same bound for any fixed half-open arc:
|count_harm(A_{E_k},I)−count_harm(A_{ran J},I)|≤C(r k² ε+rk |I|).
At microscopic arcs |I|=O(1/N) this is o(1) even for the growing coordinate aperture. This is stronger than the positive-energy comparison in the sense of spatial arc counts, not a sharp frequency band comparison.

## Full-order closed/open bound

### Universal all-order Schur correction

For any unitary \(W\) in dimension \(N\) and orthogonal projection \(P\) of rank \(r\), put \(Q=I-P,\ A=QWQ|_Q,\ D=PWP|_P,\ B=QWP,\ C=PWQ\). Schur complementation gives
\[
 \det(I-zW)=\det(I_Q-zA)\det(I_P-\mathscr F(z)),\qquad
 \mathscr F(z)=zD+z^2C(I_Q-zA)^{-1}B .
\]
For \(|z|<1\), \(\|\mathscr F(z)\|\le |z|\): if \(y=z(I-zA)^{-1}Bx\), then \((\mathscr F(z)x,y)=zW(x,y)\) and compare squares of norms. Thus
\[
R(z)=-\log\det(I_P-\mathscr F(z))
 =\sum_{\ell\ge1}{\operatorname{Tr}\mathscr F(z)^\ell\over\ell},
 \qquad |\Im R(z)|\le \pi r/2 .
\]
Use the branch from \(R(0)=0\); every eigenvalue of \(I_P-\mathscr F(z)\) is in the open right half-plane and the analytic trace logarithm has imaginary part equal to the sum of its principal arguments. The series converges locally uniformly. Exactly
\[
 \operatorname{Tr}W^m-\operatorname{Tr}A^m=m[z^m]R .
\]
For a contraction \(X\) (all its eigenvalues counted algebraically), define its positive microscopic angular density with original denominator \(N\) by
\[
 \nu_{X,a}(\theta)={1\over N}\sum_{\lambda\in\operatorname{spec}X}
 P_{e^{-a/N}|\lambda|}(\theta+\arg\lambda)
 ={\dim X\over N}+{2\over N}\Re\sum_{m\ge1}\operatorname{Tr}(X^m)
 e^{-am/N+im\theta},\quad a>0 .
\]
Here \(P_s(t)=(1-s^2)/(1-2s\cos t+s^2)\), with \(P_0=1\). Writing \(\zeta=e^{-a/N}\),
\[
 \nu_{W,a}-\nu_{A,a}={r\over N}+{2\over N}\partial_\theta\Im R(\zeta e^{i\theta}).
\]
Since \(\Im R(\zeta\,\cdot)=P_{\sqrt\zeta}*\Im R(\sqrt\zeta\,\cdot)\) and
\(\|P_s'\|_{L^1(d\theta/2\pi)}=(P_s(0)-P_s(\pi))/\pi\ll(1-s)^{-1}\),
\[
 \|\nu_{W,a}-\nu_{A,a}\|_\infty\le r/N+C_ar.
\]
No summation of separate restart bounds and no lower resonance-width bound is needed. The bound also controls the high-band square-root energy difference by \(C_{a,w}r\) on any fixed compact physical clock interval, by Parseval. It is not an \(o(1)\) return or energy statement.

In angular measure at Abel radius \(1\), count a unit-modulus eigenvalue as a point mass and an interior eigenvalue as its Poisson harmonic measure; overall denominator is still \(N\). Integrating the previous exact derivative identity on an arc \(I\) at radii tending to 1 gives
\[
 |N(\mu_W(I)-\mu_A(I))-r|I|/(2\pi)|\le r .
\]
First take endpoints with no boundary atoms, then approach either convention of endpoint by monotone approximation. Thus for fixed coordinate aperture \(r=O(1)\), original all-order Schur return is pointwise bounded at scale \(1/N\), and angular counts differ from the positive open harmonic measure by at most \(O(1)\) unnormalized. By bounded additive perturbation, microscopic Poisson-square asymptotic uniform integrability is equivalent for \(W\) and \(A\). The previous weak-cut \(L^2=o(1)\) bound transfers this equivalence to the original \(U\).

The same positive-mass and smooth-multiplier argument of the Krylov comparison applies to the bounded whole Schur correction itself: for every fixed smooth compact positive-clock band w as above,
\[
 |E_w(W)-E_w(A_{\operatorname{ran}J})|\le C_{a,w}r.
\]
Indeed the density difference is bounded in supremum norm by (C_a r+r/N), and the sum of the two density masses is at most 2. Thus the closed/open absolute energy discrepancy is bounded without assuming bounded energy. For a fixed aperture this transfers divergence (or boundedness) of the physical energy, even though it does not transfer an order-one limit. Combining with the block Krylov comparison gives the same (O(r)+o(1)) bound for its larger exterior. For the actual rank-one opening this is (O(1)), not (o(1)); the canonical target (8/3) is itself order one.
