# A genuine unpinched Planck commutator diffusion: a soft logarithmic energy inequality for ALL native gap pairs

**Result.** In physical odd dimension N>=41 choose a fixed broad Planck heat kernel on the Weyl displacement lattice and the traceless Hermitian Gaussian difference field constructed below. Start its actual left-multiplicative Brownian motion at the ORIGINAL frozen unitary U, not a phase-averaged or block-modified matrix. Write G_V(d) for the number of ALL unordered distinct labels at circular angular separation <=d/N radians, including proper subclusters and pairs from any different initial regions. For 0<d<=1, T>0, define the finite, nonsingular source budget
  E_d(U)=sum_(m>=1) exp(−md/N) |Tr U^m|²/m.
Then, without initial simplicity, minimum-gap, or count assumptions,
  (NT)^(-1) integral_0^T E G_Vt(d) dt
       <= [d²/(1−4epsilon)] [ 1/2 + 2 E_d(U)/(N² T) ],                      (1)
where epsilon=N p_0<1/32. This is a true positive all-pair bound in the full evolving unitary, not a tangent. The expectation includes the Brownian trajectory; an equivalent interpretation takes one independent uniform time in [0,T]. It need not hold at the deterministic endpoint T. The result is not transferred at t=0.

**Literal evaluation.** At every initial actual U_N with fixed tau=10^(-80), N=41^n, 1<=n<=23, the complete original count at d=10^(-4) is 37(N−1)/10. Over genuine *microscopic Brownian time* T=1/N, the left side in (1) is <2.5/10^6. At n=24,25 the same normalized time-averaged upper is <2/10^5, without claiming their initial count at this d. Thus at each of these finite levels there is also a deterministic time 0<t_N<=1/N at which the expected complete count has the stated bound. With probability at least 1−4 exp(−cN) the full matrix stays within C sqrt(T)+T/2 of its initial matrix in OPERATOR NORM throughout that time. The kick is genuinely unpinched, no noise is reset at an eigenangle or a time-filtered block, and no eigenstates are assumed random. These finite conclusions and the source-budget theorem do not settle the unheated infinite tower.

## 1. Actual centered field and full instantaneous angle coefficients

Let uppercase W_s denote the physical Weyl translations, s in (Z/N)^2. Fix alpha=1/4096, K_alpha(s)=sum_(k in Z²) exp(−pi alpha |s+kN|²/N), and p_s=K_alpha(s)/(sum_t K_alpha(t)). This is the exact normalized broad fixed-temperature Planck law; alpha is not sent to zero. Its discrete symplectic characteristic b_d=sum_s p_s e(omega(s,d)/N) is K_(1/alpha)(d)/K_(1/alpha)(0) by Poisson, so 0<b_d<=1. Evenness gives a real symmetric self-adjoint superoperator B:X↦sum_s p_s W_s X W_s*. Define
  epsilon=N p_0 <= (sqrt(alpha)+1/sqrt N)^2 <1/32
for all N>=41: the one-dimensional Gaussian zero-image sum at width alpha N is at most 1+1/sqrt(alpha N) by an integral bound; divide by K_(1/alpha)(0)>=1. The maximum of K_alpha occurs at zero by its nonnegative Fourier coefficients. B fixes scalar matrices; no unidentified scalar covariance is retained.

For each s take a separate isotropic Gaussian Hermitian G_s with E|Tr(A*G_s)|²=||A||_HS²/N for every complex A (take a full real HS-orthonormal Hermitian basis and multiply its independent N(0,1) coefficients by 1/sqrt N). Define
  H=sum_s sqrt(p_s/2) (G_s−W_s G_s W_s*).
Its covariance on the real Hermitian HS space, then by complexification, is (I−B)/N: expand the square, using adjoint invariance and p_s=p_(-s). It is traceless and its covariance is bounded above by I/N, since B is positive as an HS superoperator by b_d>=0. Equivalently choose real Hermitian directions B_beta with H=sum xi_beta B_beta. Their quadratic variance sum=sum B_beta²=sigma² I with 0<=sigma²<=1: Weyl covariance forces scalarity, and the total covariance trace is <=N. Let
  dV=i sum_beta B_beta V dW_beta −(sigma²/2) V dt, V(0)=U,                   (2)
where the W_beta on this line are independent real Brownian motions (not Weyl matrices). Ito gives exact unitarity, and the Stratonovich directions iB_beta are traceless so the determinant is constant. This is not the smooth critical covariance a_d², not the iid Gabor field, and not an eigenbasis-dependent choice of noise.

In ANY orthonormal basis write w_s,ij for matrix entries of W_s and set
  B_ij=sum_s p_s w_s,ii conjugate(w_s,jj),    K_ij=sum_s p_s |w_s,ij|² .
B_ij,B_ji are real equal since p is even; every B_ij is nonnegative because it is exactly <|i><j|, B(|i><j|)>_HS and B has nonnegative Fourier spectrum on the full Weyl basis. Their row sums are N p_0=epsilon since Tr W_s=N 1_(s=0). Thus B_ij<=epsilon; note that mere Gram positive-semidefiniteness by itself would NOT ensure this sign. K is symmetric stochastic by evenness and unitarity, and K_ij<=p_0 sum_s |w_s,ij|²=N p_0=epsilon by Weyl trace orthogonality (all normalized W_s/sqrt N form a basis, also for composite N). In particular K_ii=B_ii. Do not interchange the two matrices. The true eigenangle velocity covariance in this basis is D_ij=(delta_ij−K_ij)/N. The off-diagonal transition coefficient is sum_beta |(B_beta)_ij|²=(1−B_ij)/N. These identities follow by testing covariance on |i><i|, |j><j| and on |i><j|, respectively. All hold irrespective of the evolving eigenvectors or proximity to U.

At a simple spectrum the angular Ito generator on smooth functions of the radian phases is
  Lf=(1/2) sum_ij D_ij partial_ij f
       +(1/(2N)) sum_i sum_(j!=i) (1−B_ij) cot((theta_i−theta_j)/2) partial_i f.     (3)
For example vary exp(i v A)V: differentiating the simple normal eigenvalue equation in its eigenbasis gives theta_i'=A_ii and theta_i''=sum_(j!=i)|A_ij|² cot((theta_i−theta_j)/2). This second identity follows by inserting the first-order eigenvector coefficients i A_ji exp(i theta_i)/(exp(i theta_i)−exp(i theta_j)); the real scalar −(A²)_ii from the exponential converts the resulting rational difference to the displayed cotangent. Applying half the sum of these second variations gives (3), the generator of (2). This is not independent Dyson eigenangle Brownian motion. We use (3) only for smooth class functions, extended later across nonsimple matrices without assuming noncollision.

## 2. Soft Vandermonde inequality with no collision singularity

For 1/2<=r<1 put f(x)=log|1−r exp(ix)| and F_r=sum_(i<j) f(theta_i−theta_j); g(x)=(1+r)²/|1−r exp(ix)|². These are functions of physical radian angles. For distinct phases set x_ij=cot((theta_i−theta_j)/2), a=((1−r)/(1+r))², v=1−a, y_ij=2 f'(theta_i−theta_j)=v x_ij/(1+a x_ij²). Then g=(1+x²)/(1+a x²), x y=g−1, and
  f''=−(v/4)(1+x²)(1−a x²)/(1+a x²)²,      |f''|<=g/4 .
The isotropic part of (3) means replacing K and the *entries* B_ij by zero. Its diagonal-pair contribution for each unordered pair is
  (xy/2+f'')/N >= (g−2)/(4N).
Indeed the numerator after removing v/4 and multiplying by (1+a x²)² is x²−1+a x²+3a x⁴ >= x²(1+a x²)−1. Use 0<v<=1.

For each unordered triple, take x,y,z the three cotangents along a cyclic orientation, so xy+yz+zx=1. The six remaining mixed products give its contribution X/(4N), where
 X=−v sum_cyclic x(y+z)/(1+a x²) >=−3.
To check the sign, rewrite x(y+z)=1−yz. If x,y,z have one opposite sign, that one has the smallest absolute value: writing the same-sign pair as x,y gives |z|=(|xy|−1)/(|x|+|y|)<min(|x|,|y|). The positive product xy is consequently multiplied by the largest of the three weights (1+a z²)^(-1), and the negative products by no larger weights. Hence sum_cyclic yz/(1+a x²)>=0 because the unweighted sum is 1. When all signs agree the conclusion is immediate; zero cases follow by continuity or inspection. This sign estimate works at ALL relative gap ratios and all softening parameters, and does not appeal to the unsoftened discriminant at a collision.

The actual diffusion coefficient changes the Hessian contribution by at most epsilon sum_(i<j)g_ij/(4N), since the individual pair variance changes by <=2epsilon/N. The change to cotangent drift is
  −(1/(4N)) sum_(i<j) B_ij x_ij (sum_(k!=i)y_ik−sum_(k!=j)y_jk).
The self terms have absolute total <=2epsilon sum g, before 1/(4N), since x_ij y_ij=g_ij−1. For distinct i,j,k use the complex denominator identity:
  |x_ij(y_ik−y_jk)| <= 4r /(|1−r exp(i Delta_ik)| |1−r exp(i Delta_jk)|)
                       <=(g_ik+g_jk)/2 .
Indeed y(u) is (up to sign) the imaginary part of (1+r exp(iu))/(1−r exp(iu)); its difference is bounded by 2r |exp(iu)−exp(iv)| over the product denominators, while |cot((u−v)/2)|<=2/|exp(iu)−exp(iv)|. The arithmetic-geometric bound uses 2r/(1+r)²<=1/2. Summing with NONNEGATIVE B_ij and its row bound epsilon costs at most epsilon sum_(i<k)g_ik. Hence the real anisotropy in total costs <=4epsilon sum g/(4N), with no factor of N, number of local neighbors, or inverse min gap in the relative error. Combining contributions and 2 binom(N,2)+3 binom(N,3)=N²(N−1)/2 proves
  L F_r >= (1−4epsilon)/(4N) sum_(i<j) g(theta_i−theta_j) −N(N−1)/8 .        (4)
Both sides are continuous on the unitary group: F_r=−(1/2)sum_(m>=1) r^m(|Tr V^m|²−N)/m, which at fixed N and r<1 can be differentiated on the group to any fixed order by absolute convergence. The real positive sum g is continuous too. The generator is a finite sum of squares smooth in matrix entries of V. Thus (4) extends to all matrices by density of simple unitary spectra. There is no assumption of a positive initial distance from collisions, a stopped process ignoring bad paths, or any inverse-square integrability.

Integrate (4) by Ito. The displayed Fourier expansion gives E F_r(V_T)−F_r(U)<=E_d(U)/2 when r=e^(−d/N); the final Fourier energy is nonnegative and may be retained for a sharper signed endpoint formula. At a gap of absolute circular length <=d/N the squared denominator is <=(1−r)²+4r sin²(d/(2N))<=2(d/N)². With r>=1/2 this gives g>=N²/d². This proves (1).

## 3. Evaluation of the literal initial energy, rather than a trivial N² bound

Use the genuine bare split geometry of TRACE807/1458 and the actual perturbation norm ||A_N||<8/5 (pell_microscopic_window §1). At N=41^n the common-phase bare map M has eight copies of every regular clock of length T_j=5·41^(j−1), 1<=j<=n, and a singleton. Its total longest clock is T_*=5N/41. Thus its absolute squared traces, INCLUDING the singleton at clocks not divisible by five, are exactly
  |Tr M^m|²=1+sum_(j=1)^n(41^(2j)−41^(2j−2)) 1_(T_j|m).
If T_j is the deepest dividing clock, the trace modulus is 1+8 sum_(i<=j) T_i=41^j; if none divide it is one. Geometric power series give the exact positive formula
  E_d(M)=−log(1−exp(−d/N))
     +336 sum_(j=1)^n 41^(j−1) [−log(1−exp(−d T_j/N))].
The K-th term of the reversed sum j=n−l, divided by N, is <=(336/41)41^(−l)[l log 41+log(10/d)], using −log(1−e^(−x))<=log(1+1/x) and d<=1. Geometric summation gives
 E_d(M)/N <= log(1+N)/N+log(1/d)/N + (336/40)log(10/d)+(336/1600)log41
           <22+8.5 log(1/d) .
The constant at d=1 is in fact <21.2 (log(1+N)/N<=1).

Label the true eigenphases by their original bare teeth as in the actual finite angle matching. Along exp(i t N tau A_N)M every eigenphase has angular speed <=(8/5)N tau, also through multiplicities, by the local Hermitian minmax in an angle chart or real-analytic eigenvalue branches. The displacement of any *difference* from its original difference is at most w/N with w=(16/5)N² tau, hence w<14 for n<=25 and w<10^(-5) for n<=23. Within the very same bare tooth f(delta_actual)>=f(0), so internal indices do not worsen E=constant−2 F. Between teeth of cyclic index distance k>=1 the original angular distance is (82pi/5)k/N>50k/N. Along the shortest change to the actual difference it stays >=(50k−w)/N. Since |f'(u)|<=1/dist_T(u,0) (use |2f'|<=|cot(u/2)|), this costs at most w/[(50−w)k] downward in F per unordered pair. For every cyclic shift of the T_* teeth with ranks r_j, sum r_j r_(j+k)<=sum r_j² <8.4 N by the exact arithmetic of TRACE1013 (sum r_j(r_j−1)=37(N−1)/5). Counting shifts of positive cyclic distance through floor(T_*/2) includes all unordered pairs, with harmless duplication at the half-circle. Consequently
  [E_d(U)−E_d(M)]/N <= 16.8 [w/(50−w)] (1+log T_*).
For n<=25, log T_*<95, w/(50−w)<.39, hence the correction is <630. For n<=23 it is <.001. Without any substitute for the original coupling we have the convenient bounds
  E_d(U)/N <22+9 log(1/d)   (1<=n<=23),
  E_d(U)/N <750+9 log(1/d)  (1<=n<=25).
In the first inequality use the stated margin in the bare constant (also when log(1/d)=0). For n<=23 the within-tooth width is <10^(-5)/N and all cross teeth are separated by >35/N, hence G_U(10^(-4))=37(N−1)/10 exactly. Substitution of epsilon<1/32, d=10^(-4), T=1/N and log(10000)<9.211 gives the two bounds in the introduction. Fubini/averaging yields the deterministic-time existence statement (indeed a positive fraction of times at any strictly relaxed threshold). No numerical spectral diagonalization of a 10^(-80) near-degeneracy is used.

For perspective, if a general source has E_d(U)/N²<=A_d, (1) gives O(d²[1+A_d/T]); at true microscopic T=lambda/N one needs E_d(U)/N bounded or otherwise controlled to get a uniform microscopic all-pair bound at fixed d. No such input for the entire fixed-coupling tower is assumed. The literal finite result uses a separate exact source estimate, not the false bound E_d=O(N) for all spectra.

## 4. Whole-trajectory operator distance, with no log-N loss

Write M_s=i sum_beta integral_0^s B_beta V_u U* dW_beta. For every fixed unit vectors v,w, the complex scalar martingale v* M_s w has quadratic variation in each real component at most T/N up to time T: condition on V_u, test the covariance on the rank-one matrix v(V_u U*w)* (or its adjoint), with HS norm one. The standard scalar exponential martingale, applied to either sign, bounds Pr(sup |v*M_s w|>x)<=4 exp(−N x²/(4T)). A real Euclidean 1/4-net of the complex unit sphere has <=9^(2N) points by disjoint balls; using it for both sides gives ||M_s||<=2 max_(v,w in net)|v*M_s w|. Take x=8 sqrt T; the union costs only 9^(4N). Equation (2) has drift norm integral <=T/2. Therefore
  Pr{sup_(0<=s<=T)||V_s−U||op>16 sqrt T+T/2} <= 4exp(−(16−4 log 9)N).
This estimate controls the actual coupled full operator. Its size at T=1/N is O(N^(-1/2)), not O(N^(-1)) in operator norm; no relative microscopic resolvent invariance of this strong smoothing follows. At n<=23 the contrast with the original unmarked count is affirmative evidence against such an unchanged microscopic claim for this process.

**Dependencies/scope.** Native Weyl frame and matrix conventions TRACE556/FM013 and the elementary Weyl basis identities; TRACE807/1458 and TRACE1013 with the native fixed-generator norm in pell_microscopic_window for the literal numerical application. The finite SDE angular variation is also checked in 0dbb27fc; the present covariance and generator inequality are different. The hyperbolic phase-band theorem 1199cc10 motivates a separate local ellipticity application but is NOT needed for (1)–(4): sufficiently broad positive Planck heat and its actual row sums give the needed signed-error control at ALL evolving matrices. Ordinary Ito calculus and scalar exponential martingale are used, not a native Dyson-independence or heat-kernel universality assumption. No original limit follows from a perturbed limit.
