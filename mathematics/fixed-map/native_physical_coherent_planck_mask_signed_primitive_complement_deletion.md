# Actual coherent phase-space masks in the signed distinct-primitive complement: Planck-neighbor degree deletion

**Result and scope.** Use the literal fixed map at every odd N, zero characteristic, and the original traced Weyl-insertion amplitudes and exact once-counted distinct-primitive complement of TRACE696 (G1), on the canonical adjacent clock k=m+1, 5N/4≤m≤7N/4, with fixed allowed cutoff H_k∼k. Replace the former arithmetic basis masks (such as TRACE748) by the true positive periodized-Gaussian coherent frame on the physical position/momentum torus. All inserted operators still act on the original U_N; none is a changed map, random phase, or extra measured trajectory. Allow an arbitrary complex signed mask in the two coherent-frame label sets, with absolute entries ≤1, both row and column degree at most D_N, independently selected for each outer m. If

D_N=o(N log N),

the total normalized signed contraction of the actual distinct-primitive complement with these masks is o(1). In particular all masks supported on physical phase-space pairs of radius o(sqrt(log N/N)) are eliminated, including any fixed multiple of the Planck radius N^−1/2. Masks may have degree growing almost N log N (there are N² coherent frame labels). This is a true selected native signed deletion, not a geometric assertion about the unmarked pairs' roots, not a statement with a different mask at each inner lag, and not an evaluation of the dense complement or J₂.

## 1. Critical same-level Gaussian state and actual short-time estimate

On normalized Hilbert--Schmidt space H_N of matrices, with scalar product tr_N(A*B), let Q=Ad(U_N). The ordinary W_v for centered v∈(Z/N)² are an orthonormal basis, with the usual signed aliases. Define diagonal F_N in this basis by the exact positive weights

w(v)=sum_(a∈Z²) exp(−π |v+Na|²/N).

The unnormalized discrete symplectic Fourier transform is exactly self-dual:
sum_(v mod N) w(v) e(omega(v,d)/N)=N w(d),
by Gaussian Poisson summation in two dimensions and the integral orthogonal symplectic coordinate relabeling. Thus Tr F_N=N w(0)~N. F_N is the equal-level Gaussian relative mark from the prior exact positive Gaussian source at gamma=π/N, up to its scalar normalization; it is positive as an operator on H_N. We will use the actual probability spectral measure mu_F of Q weighted by F_N/Tr F_N.

We record the short-clock estimate with precise norm rather than infer a linear-time norm approximation. Let h be the appropriate actual Egorov orientation of the fixed Anosov map. For a smooth classical symbol a on the torus, ordinary Weyl quantization satisfies
||Op_N(a)||_(2,N) ≤ ||a||_(L²) + C_r N^−r ||a||_(H^r), r>1.
Indeed centered residue coefficients form an isometric Fourier vector; the other coefficients in each residue are signed aliases. Their absolute sum squared is bounded by the product of sum_(ell≠0)|v+N ell|^−2r≤C_r N^−2r and sum_(ell≠0)|v+N ell|^(2r)|a_hat(v+N ell)|². Sum over the disjoint residue classes. The identical argument bounds the error of one centered Weyl scalar product by the second term.

For the literal finite Fourier Hamiltonian g, the exact generator of Weyl conjugation has coefficients 2N sin(π omega/N), up to the fixed orientation sign. The scalar difference from its classical term 2π omega is O(|omega|³/N²). Keeping the finitely many g shifts, the H^r norm of the resulting residual symbol is at most C N^−2 ||a||_(H^(r+3)), for every fixed r≥0. Duhamel during the exact fixed kick, exact bare cat Egorov and unitary telescoping give, for a single mode e_v of |v|≤J, J≥1,
||Q^j W_v−Op_N(e_v∘h^j)||_(2,N)
 ≤ C_r exp(C_r |j|) N^−2 J³(1+(J/N)^r).
This is the usual smooth classical flow chain rule, since ||e_v∘h^t||_(H^s)≤C_s exp(C_s|t|) J^s for fixed s (including the fixed-time kick interpolations). It only uses the inequality on sine residual and finite ordinary aliases; no approximation at linear clocks will be made.

For every j≠0, Dh^j−I is invertible *at every point*. Indeed the actual near-linear map, in its fixed adapted eigenbasis, has the strict constant unstable cone, positive dominant component expansion >2, and determinant one; use the corresponding stable cone for the inverse map. Each linear product Dh^j(x) sends the compact interval of cone slopes into itself and expands the dominant component on it; a fixed projective slope gives a positive eigenvalue ≥2^|j|, and the other is its reciprocal. In particular det(Dh^j−I) has magnitude λ_j+λ_j^-1−2 bounded below by a positive constant. The derivative norms of h^j and the inverse of Dh^j−I, including every fixed number of derivatives, are at most exp(C_r |j|) by chain rule and the explicit two-dimensional adjugate formula. The literal fixed perturbation satisfies these cone estimates by the maintained actual hyperbolicity bounds. Therefore for v≠0 integration by parts on the torus with the normalized phase-gradient vector field of v·(h^j(x)−x) gives
|∫ e(v·(h^j(x)−x)) dx| ≤ C_r exp(C_r |j|) |v|^−r.
The exponential itself is periodic and its differential global, so the integration by parts has no seam boundary. The inverse derivative lower gradient bound and fixed derivative estimates give the stated repeated integration bounds.

Choose fixed 0<β<1/2 and 0<δ<1/6, J=N^(1/2+δ). Under the normalized weights w(v), the mass |v|≤N^β is O(N^(2β−1)), and the mass |v|>J is superpolynomially small: use the centered lattice Gaussian and its exponentially small distant aliases. On the intermediate labels, the two displayed estimates plus the normalized HS alias scalar-product bound imply
|<W_v,Q^j W_v>| ≤ C N^−eta
for 1≤|j|≤h_N=floor(c log N), with a fixed sufficiently small c>0 and eta>0. In fact N^−2 J³=N^(−1/2+3δ), and the oscillatory phase bound pays a fixed power of N^β; take c small in all fixed exponent constants. By the trivial unitary bound 1 on all other labels,
(Tr F_N)^−1 sum_v w(v) |<W_v,Q^j W_v>| ≤ C N^−eta'           (1)
on those nonzero short clocks, for some eta'>0. In particular sum_(|j|≤h_N)|mu_F_hat(j)|≤C. The positive Fejer kernel F_h(theta)=h^−1|sum_(a=0)^(h−1) exp(i a theta)|² is ≥c h on the arc of radius 1/h and has Fourier weights in [0,1] supported |j|<h. Thus for h≤h_N every such arc has mu_F mass ≤C/h. Equivalently
sup_theta mu_F(arc radius 1/T centered theta)≤C/min(T,log N)    (2)
for any positive integer T and N sufficiently large. No full linear-time trace is estimated by Egorov; only the positive spectral transfer is used.

## 2. Exact original coherent frame, its Gaussian domination and long positive first moment

Let χ∈C^N be the normalized periodized real Gaussian
χ(j)=Z_N^−1/2 sum_(a∈Z) exp(−π(j+Na)^2/N),
with Z_N the squared norm of the numerator, Z_N comparable to sqrt(N) by elementary Gaussian sum bounds. For each physical phase-space label x∈(Z/N)² put χ_x=W_x χ and P_x=|χ_x><χ_x|. Their exact resolution sum_x P_x=N I follows from finite Weyl character orthogonality. Each physical coordinate of their center is x/N after the fixed Weyl convention relabeling. The Gaussian is a deterministic seed and not a perturbation or ensemble of maps.

In H_N define E_coh=sum_x |P_x><P_x| (using normalized HS vector notation), so Tr E_coh=N. It is diagonal in the W_v basis with eigenvalue |c_v|², c_v=<χ,W_v χ>: conjugating P_x by Weyl translations gives the Fourier characters and the two character sums cancel distinct residues; the coefficient tr_N(W_v*P_x) is 1/N times the seed Weyl expectation. The N² labels supply the exact eigenvalue with no factor N left.

Here |c_v|²≤C w(v) uniformly. To see the ordinary half-phase explicitly, for v=(u,l) expand the two periodized Gaussian factors in the overlap c_v over integer lifts x and x+l+N b. Put r=l+N b. The modulation phase e(u(x+l/2)/N) differs from e(u(x+r/2)/N) by the unit sign e(−ub/2). The Gaussian product equals exp(−π r²/(2N)) exp(−2π(x+r/2)²/N). Poisson summation in x then bounds the sum with its modulation by sqrt(N/2) sum_(a∈Z) exp(−π(u+Na)²/(2N)), ignoring the remaining unit phases. Summing b and dividing by Z_N gives
|c_v|≤C sum_(a∈Z²) exp(−π|v+Na|²/(2N)).
For centered residues the last Gaussian sum is bounded by a fixed constant times its centered term (even at seams); squaring gives ≤C sum_(a∈Z²) exp(−π|v+Na|²/N). This proves the claimed diagonal operator domination E_coh≤C F_N, including the ordinary signs.

Let mu_coh be the positive probability spectral measure of Q weighted by E_coh/N. Positive trace comparison on spectral projections and (2) give the same arc bound for mu_coh. Crucially its Fourier coefficients are nonnegative for EVERY integer j:
c_j=mu_coh_hat(j)=N^−2 sum_x |q_x(j)|², q_x(j)=<χ_x,U_N^j χ_x>.
This follows directly from Tr(E_coh Q^j)=sum_x tr_N(P_x U^j P_x U^−j)=N^−1 sum_x |q_x(j)|². The same computation for one short clock, actually using diagonal domination and the sum of absolute mode matrix elements in (1), gives c_(−1)=O(N^−eta'), not an unjustified Fourier comparison of two dominated measures.

For arbitrary integer A and T≥1, by positivity of all c_j,
sum_(j=1)^T c_(A+j) ≤2∫ exp(iA theta) F_(2T)(theta) dmu_coh(theta)
                      ≤2∫ F_(2T) dmu_coh.
The first integral is real nonnegative by the exact coefficient sum. Partitioning into arcs of width 1/T around zero and using the Fejer envelope min(2T,C/(T theta²)) with the arc bound proves
sup_A (1/T) sum_(j=A+1)^(A+T) N^−2 sum_x |q_x(j)|²
                           ≤ C/min(T,log N).                (3)
This is a true positive *first*-moment statement for the physical coherent return intensities, not a pointwise long-time estimate. For linear bands it gives O(1/log N), as required below to pay the growing mask degree.

## 3. Exact G1 marked signed complement, including normalization and scalar terms

For each outer m, k=m+1, let the original full G1 traceless insertion space carry its actual signed distinct-primitive complementary pair operator M(C_k). No new trajectory pairs are being defined: C_k is exactly TRACE696's complement of same-orbit pairs and once-counted translated strips. Use the actual traceless insertion operators
a_x=tr_N(P_x U*),  A_x=N^−1(P_x U*−a_x I).
They satisfy
sum_x A_x=U*−tr_N(U*) I, and sum_x ||A_x||_(2,N)^2 ≤1/N.
In particular they give an exact linear decomposition of the same original adjacent amplitude in TRACE695, using its same spectral readout. The test vectors A_x need not commute with U.

Let K_m(x,y) be any complex signed mask with entries bounded in modulus by 1, degree in each row and column ≤D_N. For each m define its actual normalized signed complementary contraction
R_m= N^−2 sum_(x,y) K_m(x,y) <A_x, M(C_k) A_y>.
Recall from exact G1:
M(C_k)=N²|Y_k><Y_k|−sum_(|j|≤H_k) Q^j + O_op(exp(−c k)) on traceless space,
where Y_k=U^−k−conjugate(z_k)I and z_k=tr_N U^k. This is the original actual finite-map pair operator, not an operator norm estimate of the full residual. We now bound separately its contribution for these sparse masks; the resulting bound is o(1) even with arbitrary complex signs.

**Rank-one term.** Precisely
z_x(m)=<Y_k,A_x>=tr_N(U^k A_x)
     =N^−2(q_x(m)−q_x(−1)z_k).
Using (3) on the outer linear band, the one-clock bound c_(−1)=O(N^−eta'), and |z_k|≤1 gives
sum_(outer m) sum_x |z_x(m)|²
 ≤C N^−4[sum_(m,x)|q_x(m)|²+sum_x|q_x(−1)|² sum_m|z_k|²]
 ≤C/(N log N).
The mask Schur bound sum_support |z_x||z_y|≤D_N sum_x|z_x|² follows by 2ab≤a²+b² and both degree bounds. Since the N² in the rank-one term exactly cancels the outside N^−2 in R_m, its complete absolute band sum is at most C D_N/(N log N).

**Dirichlet term.** Direct cyclic trace with U* gives
<A_x,Q^j A_y>=N^−2[tr_N(P_x U^j P_y U^−j)−conjugate(a_x)a_y]
 =N^−3 |<χ_x,U^j χ_y>|²−N^−2 conjugate(a_x)a_y.
We require the unnormalized transition-intensity sum on a fixed support mask for every j in the inner lag window, not a pointwise off-diagonal estimate. Let Q_b^spec be the distinct actual spectral projections of U at angles theta_b. Define the complex measure
mu_xy=sum_(a,b) Tr(P_x Q_a^spec P_y Q_b^spec) delta_(theta_a−theta_b).
Its jth Fourier coefficient is exactly |<χ_x,U^jχ_y>|²≥0. By HS Cauchy--Schwarz,
|Tr(P_x Q_a^spec P_y Q_b^spec)| ≤ sqrt(c_x(a,b)c_y(a,b)) ≤[c_x(a,b)+c_y(a,b)]/2,
where c_x(a,b)=||Q_a^spec P_x Q_b^spec||_HS²≥0. Therefore |mu_xy| as a measure is dominated by (mu_xx+mu_yy)/2. For each FIXED outer support graph its sum of transition measures is dominated in variation by D_N sum_x mu_xx. Notice that (1/N²) sum_x mu_xx=mu_coh exactly, including degenerate eigenspaces.

For H=H_k∼N, positive Fejer coefficients at width 2H+2 are at least 1/2 for |j|≤H, and its quadratic envelope with (2) for mu_coh gives
sum_(|j|≤H) sum_support |<χ_x,U^jχ_y>|²
 ≤2D_N ∫ F_(2H+2) d(sum_x mu_xx)
 ≤ C D_N N³/log N.
This uses a mask fixed for that outer m, but is entirely uniform over all such supports; the complex mask weights only decrease the absolute triangle upper bound from the support. Multiplying by N^−3 in the inner normalized trace, then the outside N^−2 in R_m and summing O(N) outer clocks, again gives C D_N/(N log N). There is no assumption that each individual transition or its one-lag masked sum is small.

For the subtracted scalar term, sum_x |a_x|²=N^−2 sum_x|q_x(−1)|²=O(N^−eta'). Its whole inner j sum absolute is O(N^−2·N·D_N·N^−eta'), and after the outside N^−2 and O(N) clocks it is O(D_N N^−2−eta'), smaller than needed. Finally the G1 uniform norm error costs
C exp(−c k) sum_support ||A_x||||A_y|| ≤ C exp(−c k) D_N/N;
with the same outside normalization and all outer clocks this is exponentially negligible.

Thus for any bounded fixed canonical weight w_*(m/N) (in particular the original squared tent),
|sum_m w_*(m/N) R_m| ≤ C D_N/(N log N)+o(1)=o(1).
The more precise bound is valid for D_N up to N² as well, but does not imply a small result for dense masks. This proof retains all W6 corrected trajectory amplitudes through exact G1 and finite physical insertions. It is a selected signed sector in a coherent-frame decomposition, NOT a direct classical-root phase-space partition. In particular if one could take the full complete mask (all N² neighbors for each x), the contraction would be the original signed residual, but the stated bound would then cost N/log N and cannot settle J₂. No summation across a dense matching decomposition or transfer of a center-gauge scalar to the unmarked band is asserted.

**Dependencies and boundaries.** TRACE696 exact G1 with original adjacent amplitudes, TRACE695 original adjacent readout, actual fixed-map hyperbolic/Egorov orientation and ordinary Weyl signs. Prior exact positive Gaussian relative source SHA751d94876f99a5f2d421701659cd1f9fad9c39b139d8d371370693b869764274, and same-level unnumbered short-clock note SHA4f47355478011e5c323c7eb8cb1bcc1b03ae3033437d12ae76f334052c4ded62 (the needed argument is repeated above). The positive measure domination is the same general finite Cauchy/Fejer principle as TRACE748, now for an overcomplete N² physical coherent frame, all odd N, with growing degree approaching N log N. No novelty claim for Gaussian Poisson sums, Weyl frames, Fejer measure inequalities or matrix trace Cauchy--Schwarz individually.
