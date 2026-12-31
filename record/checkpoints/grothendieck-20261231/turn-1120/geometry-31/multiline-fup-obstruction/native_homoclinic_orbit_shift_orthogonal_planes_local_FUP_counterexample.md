# Actual all-distinct homoclinic orbit-shift quadruples yield orthogonal limiting cancellation planes and failure of the local scalar affine-band Fourier FUP

**Stronger but strictly local obstruction.** The actual four-endpoint mixed structural scalar bands in the true expanding/stable affine coordinates of SHA08c34eac and SHA7e4fc1f4 can fail not just Cohen's sufficient line-porosity hypothesis, but a power Fourier uncertainty bound itself for local scalar-band restrictions in these coordinates. We exhibit fixed all-distinct true homoclinic centers on the signed relation, with two pairs linked by **different nonzero actual clock shifts**. Their forward/stable leaf profiles synchronize to the same fixed profile at logarithmic scales; exact orbit-shift invariance of the combined expanding-product constants makes the corresponding two pair-cancellation planes exactly Fourier orthogonal in the physical canonical sign metric. An ordinary four-dimensional squeezed Gaussian simultaneously concentrates in the two scalar affine bands of width N^-11/20 at those centers. This is a true local Euclidean Fourier FUP counterexample for those bands. It is not a quantum counterexample to the actual full mixed monitor: the localized model vector has no flat one-leg marginals, and actual clock/profile-loss restrictions beyond the two scalar bands are not met or claimed. It does not show existence of a physical Floquet near-mode, signed half-clock failure or BGS failure. The known double-homoclinic class density trim SHAda09e224 can remove these fixed charts for near-mode mass at the specified scale, but no classification of all other cancellations follows.

## 1. Exact all-distinct structural construction using commuting arithmetic shifts

Use physical leg order (out1,in1,out2,in2). The actual mixed structural signs are ε=(+,-,-,+); the physical canonical conjugation signs are η=(+,-,+,-). They are **not identical**. In the actual structural torus take a fixed corner p_0 and a nonzero integer label m, and let z_c=Π_s c mod Z² be its additive homoclinic map, injective on the integer lattice and equivariant under L. Choose j=1,k=2 and
\[
        a=(I-L^2)m,\qquad b=(I-L)m.
\]
Set the four structural centers to p_0+z_a, p_0+z_{La}, p_0+z_b, p_0+z_{L²b}, respectively. The signed relation holds exactly because (I-L)a=(I-L²)b, so a−La−b+L²b=0 as integers. Since a=(I+L)b and b≠0, all four labels (I+L)b,(L+L²)b,b,L²b are distinct: using L²=6L−I, each potential difference is a nonzero polynomial in L invertible over the real eigenlines (eigenvalues λ and λ^-1, neither of which equals the rational root of the residual linear polynomial). Explicitly a−b=Lb, La−L²b=Lb, a−L²b=(2I−5L)b, La−b=(7L−2I)b, a−La and b−L²b nonzero since no positive power has eigenvalue one. Thus injectivity of z_c yields four distinct structural and actual physical centers. If desired choose z_m initially small, using homoclinic group density, so all four centers lie in a small fixed physical neighborhood of p=h_s^-1(p_0), still distinct with a fixed positive minimum pair distance for this choice. Each is physical homoclinic to the *same* p in both directions. Their actual relations are x_2=F x_1 and x_4=F² x_3 exactly by conjugacy. The same-sign physical/canonical and mixed structural order are maintained below; changing orientation consistently changes signs but not the statement.

## 2. Equal two-sided expansion product constants within the shifted pairs

Use at every physical base the canonical leaf tangents e_u of unit length and e_s scaled by ω(e_u,e_s)=1, and the same exact affine chart κ_x(u,s) preserving both axes from SHA08c34eac. Then forward expansion on unstable at x is a(x), and backward expansion on the scaled stable axis at x is a(F^-1 x) exactly (reciprocal symplectic scaling). In conjugacy coordinates f=log a∘h_s^-1, let μ_p=a(p)>1. For each homoclinic center x_i define
\[
 C_i^+=\lim_{n\to\infty} {\prod_{j=0}^{n-1}a(F^j x_i)\over \mu_p^n},\qquad
 C_i^-=\lim_{n\to\infty} {\prod_{j=-n}^{-1}a(F^j x_i)\over \mu_p^n}.\tag{1}
\]
They exist in (0,∞) with relative tail errors O(μ_p^-n) because the physical orbit in each signed direction approaches p exponentially along its actual contracting affine leaf, and log a is Lipschitz (uniform direction graph contraction, SHA f32095aa). Their product is
\[
 C_i^+ C_i^-=\exp\left(\sum_{j\in\mathbb Z}[\log a(F^j x_i)-\log \mu_p]\right).\tag{2}
\]
The sum converges absolutely and is invariant under any integer clock shift of x_i. Hence the chosen relations give the exact equalities C_1^+ C_1^-=C_2^+ C_2^- and C_3^+ C_3^-=C_4^+ C_4^-. It is important to use scaled stable tangents from the same symplectic chart here; an independently unit-normalized stable chart would introduce a metric endpoint factor. Equation (2) already uses the compatible exact canonical normalizations and no such factor remains.

Define the actual affine position cancellation plane in R^4 by
\[
 P=\{u:C_1^+u_1=C_2^+u_2,\ C_3^+u_3=C_4^+u_4\} .\tag{3}
\]
For ordinary Schrödinger Fourier dual coordinate ξ in the four product chart realization, the physical stable parameter is s_i=η_i ξ_i (reflect the momentum on the incoming conjugate copy, as in TRACE1264 and SHA08c34eac). The actual momentum cancellation plane in these ordinary Fourier coordinates is
\[
 Q=\{\xi:C_1^-\eta_1\xi_1=C_2^-\eta_2\xi_2,\ C_3^-\eta_3\xi_3=C_4^-\eta_4\xi_4\} .\tag{4}
\]
Exactly Q=P^⊥ for the ordinary Euclidean inner product. Indeed both have dimension two. In each disjoint matched-pair coordinate block, a spanning vector for P has components (1/C_i^+,1/C_j^+), and one for Q has (η_i/C_i^-,η_j/C_j^-). Their dot is zero by (2) and η_j=−η_i (the chosen pairs 12 and 34 are opposite physical signs as well as opposite structural signs). Cross blocks have disjoint support. This would not automatically hold for a different matching of opposite structural signs but equal physical signs, which is why the sign distinction matters.

## 3. Actual leaf bands contain thin tubes about these fixed orthogonal planes

Let b_i^+(u) be the structural unstable real increment of the exact affine leaf point κ_{x_i}(u,0), and b_i^-(s) the stable counterpart κ_{x_i}(0,s), each in identically oriented bare eigenline coordinates. Define the actual local scalar directional bands
\[
 X_N=\{u:|\sum_i\epsilon_i b_i^+(u_i)|≤\delta_N\},\qquad
 Y_N=\{\xi:|\sum_i\epsilon_i b_i^-(\eta_i\xi_i)|≤\delta_N\},\quad\delta_N=N^{-11/20},\tag{5}
\]
intersected with the fixed small physical chart-coordinate boxes. At the middle centers the full signed structural chord is zero by §1, so no constant offset is missing from (5). These are the scalar restrictions in the actual affine normal local variables; the full finite-frame theorem gives different anisotropic positive outcome measures and is **not** identified with these Euclidean multiplication projections.

The quantitative base Hölder proof of SHA89754718 applies with any fixed exponent below κ b and actual ratios as there, and yields normalized-profile error O(r^{q_*}) after multiplication by the scaled λ^-n, for any fixed q_*<logλ/log μ_p+κ b. Its conservative verified margin permits q_*=1.28. This also applies uniformly to all points of P with |u|∞≤r, not only to its single line: choose n so μ_p^n r is between two fixed sufficiently small constants. For each matched pair, the rescaled arguments A_n^+(x_i) u_i and A_n^+(x_j) u_j differ by O(μ_p^-n) by the exact equality of their C^+ weighted coordinates and the relative tails in (1). Both stay in the uniform local macro interval. Their b profile difference at the coalescing bases is therefore O(μ_p^-κ b n) by the same base/argument Hölder bounds (the profile at p is common). Multiplication by λ^-n and summing the two opposite-sign pair differences proves
\[
 \sup_{u\in P,\ |u|∞≤r}|\sum_i ε_i b_i^+(u_i)|\le C r^{1.28}.\tag{6}
\]
The backward argument gives the identical estimate on Q for the reflected stable profiles in (5). Each fixed local leaf profile is uniformly b-Hölder in its affine parameter with b>.99, by the true structural conjugacy and its bounded physical chart derivative. Hence if u is within distance t of P and |u|≤r in the chart, the residual in (5) is bounded by C(r+t)^1.28+C t^b. The same for ξ relative to Q.

Take r=N^-.44 log N and t=N^-.56 log N. Then 1.28*.44=.5632>.55 and b*.56>.5544>.55, so for all large N these residual bounds are o(δ_N). Consequently the actual X_N contains the entire tube { |P u|≤r, |(I-P)u|≤t } after a harmless fixed multiplicative shrink in r,t if desired (in this formula P denotes its orthogonal projection); likewise Y_N contains the analogous tube with Q=P^⊥ as broad plane. These tubes lie within the fixed coordinate boxes for sufficiently large N. This is a quantitative local statement at each N, not just pointwise existence of lines or a limit at one fixed scale.

## 4. Explicit Gaussian counterexample to local scalar affine-band FUP

Let h=(2πN)^−1, r_∥=N^-.44 and r_⊥=h/r_∥=(2π)^−1 N^-.56. In ordinary L²(R^4) choose the normalized centered Gaussian
\[
 f_h(u)=(\pi^2 r_\parallel^2 r_\perp^2)^{-1/2}
 \exp\left[-{|P u|^2\over2r_\parallel^2}-{|(I-P)u|^2\over2r_\perp^2}\right].\tag{7}
\]
Here dimensions of both orthogonal planes are two, so the scalar normalization is exact by factorized Gaussian integration. Under the semiclassical ordinary Fourier transform (2πh)^−2∫e^{-iu·ξ/h} f_h(u)du, its widths on P and P^⊥ become h/r_∥=r_⊥ and h/r_⊥=r_∥. Since Q=P^⊥, the broad Fourier plane is exactly Q and narrow transverse plane exactly Q^⊥. By Gaussian tail probabilities almost all squared mass in each representation lies within log N multiples of the respective widths. The true band inclusions §3 therefore give
\[
 ||1_{X_N} f_h||_2\longrightarrow1,\qquad
 ||1_{Y_N}\mathcal F_h f_h||_2\longrightarrow1 .\tag{8}
\]
In particular ||1_{X_N}\mathcal F_h^{-1}1_{Y_N}||_{2→2}→1 by triangle inequality using this test, while the norm is always ≤1. Thus even a constant local Fourier contraction fails for these two actual scalar affine bands at the fixed all-distinct homoclinic orbit-shift centers. This is not a mere failure of the line-porosity sufficient hypothesis: it is an explicit normalized Gaussian with simultaneous concentration in the actual two scalar model bands, with exact physical canonical dual signs. It also explains why an unqualified local FUP based solely on individual non-affinity of the b_i cannot close the mixed quantum problem.

**Strict boundary and possible repair.** This local L² packet is confined to tiny neighborhoods of four fixed centers, so it plainly does not have the nearly flat one-leg density matrices required of the true high-rank near-mode. It tests only the two scalar directional bands in affine coordinate charts, not the full mixed holonomy/clock library, exact hard P evolution over linear times, or local selected signed-flux gate at other dates. The known actual density trim SHAda09e224 makes mass in the double all-four synchronization class negligible for arbitrary actual normalized product Husimi measurements at the stated logarithmic scale, so the counterexample does not rule out a suitably trimmed quantitative FUP. Its construction also shows why the new Li–Zhang no-orthogonality criterion for fixed discrete digit Cantors cannot be invoked naively on the untrimmed actual bands: even the actual local continuous limit can contain these exact complementary orthogonal cancellation planes. A classification of all near-orthogonal cancellation structures and a global quantum capture estimate are still absent. No signed W6 comparison or asymptotic BGS disproof is inferred.
