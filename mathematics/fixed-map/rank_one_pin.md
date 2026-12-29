# Rank-one de-averaging for the full microscopic law, and exact Clark trace covariance

**Registry:** BGS-TRACE-1877. Independent scoped mathematical review and finite controls are separate. Mandatory integrated-head checks remain required.


**Conditional transfer and unconditional finite identities.**
Let U be an N-dimensional unitary, e a unit cyclic vector, P=ee*, A the compression of U to e-perp, and U_s=(I+(a-1)P)U, a=exp(2πis), s in R/Z. The port and U may change arbitrarily with N. At s=0 this is exactly U. For the actual tower of the fixed map the native sites e0,e1 are cyclic by TRACE-1115 as used in TRACE-1563/1564. The flat spectral seed is another admissible, but spectral-dependent, choice. The transfer uses the ONE-BODY circle and a single uniform **common** spatial origin, not adjoint eigenangles, independent origins, a varying Hamiltonian coupling, or Bloch boundary parameters.

## 1. Uniform rank-one pin theorem for the full process

Put the eigenangles of U_s on the unfolded circle of circumference N, with one full period containing exactly N points. Lift the configuration periodically and translate it by -T, where T is uniform on [0,N). Write μ_{N,s} for this stationary locally finite point-measure law (multiplicities allowed). Its intensity is exactly one, also when a test sees more than one period. Write μ̄_N=∫₀¹ μ_{N,s} ds; this auxiliary uniform Clark phase is in addition to the one spatial origin.

**Theorem.** If the annealed probability law μ̄_N converges weakly for the vague topology to a translation-ergodic stationary point-process law ν, then for every sequence s_N, μ_{N,s_N} converges to ν. Equivalently convergence holds uniformly in phase in any bounded metric for weak convergence. The conclusion applies to ν=Sine₂ (unit-intensity sine-kernel determinant process). Conversely uniform convergence implies annealed convergence. It is not claimed that convergence along one pinned phase implies annealed convergence.

**Motion and uniform Lipschitz bound.** By TRACE-1563/1564, or the determinant computation below, reciprocal eigenvalues are the N simple preimages B(z)=a^{-1} of a degree-N finite Blaschke B with B(0)=0. Its boundary argument β has positive derivative, so the physical unfolded angles admit monotone increasing lifts x_j(s) on any lifted parameter interval: explicitly F(x_j(s))=s+n_j in the orientation of §3. Since det U_s=a det U, differentiating the sum of their lifted angles gives ∑x'_j(s)=N, even when a lift crosses the chosen seam. Thus along any positive arc of length d all matched points move nonnegatively and their total displacement is Nd. Reverse orientation handles the other shortest arc.

For a nonnegative compactly supported C¹ function f, G_f(ξ)=exp(-∫f dξ), ℓ=||f'||₁, and d the shortest phase distance on R/Z,
\[
|\mu_{N,s}(G_f)-\mu_{N,t}(G_f)|\le \ell d.
\]
Indeed use the same origin T at both phases. The exponential is 1-Lipschitz on nonnegative arguments. The integral over T of the sum of differences of periodic copies is bounded by the sum of the matching distances |x_j(t)-x_j(s)| times ||f'||₁, after dividing by N: ∫_R |f(u+D)-f(u)|du≤|D| ||f'||₁. This also covers f whose support exceeds N. A jump discontinuity is not used in this Lipschitz proof.

**Ergodic extraction without moment assumptions.** Put c=ν(G_f), h(s)=μ_{N,s}(G_f)-c and M=sup_s |h(s)|≤1. On a phase arc about a maximizer of total length at least min(1,M/ℓ), |h|≥M/2; if ℓ=0 the bound is immediate. Therefore M³≤4 max(1,ℓ)∫h(s)² ds. For any L>0 set A_LG=L^{-1}∫₀ᴸ G(θ_t ξ)dt, with θ_t denoting translation. Stationarity and Jensen imply
\[
M^3 \le 4\max(1,\ell)\,\bar\mu_N[(A_LG_f-c)^2].\tag{1}
\]
The integrand is bounded continuous for the vague topology, by continuity of compact test integrals and dominated convergence over the finite t-interval. For fixed L its annealed integral converges to the ν integral. Translation ergodicity and the mean ergodic theorem give convergence of A_LG_f to c in L²(ν) as L→∞. Consequently all these Laplace tests converge uniformly. Standard uniqueness of the Laplace functional can also be seen by testing all finite sums of smooth nonnegative bumps (multivariate nonnegative Laplace transforms) and using a countable dense family of compact tests. Uniform tightness follows from unit intensity and Markov on an exhaustion by compact intervals; all subsequential limit point measures with multiplicities have the same Laplace functional. Thus for arbitrary moving phase s_N the full point-process law converges. Conversely averaging bounded continuous observables is immediate. For Sine₂ the following direct variance bound avoids invoking an ergodicity theorem.

**Quantitative positive Sine₂ test.** Let R bound the diameter of supp f, L≥R, c=ℒ_S(f). Write Δ_N(g)=|ℒ_{μ̄_N}(g)-ℒ_S(g)| and f_r(x)=f(x-r). Then
\[
\sup_s |\mathcal{L}_{\mu_{N,s}}(f)-c|^3 \le
4\max(1,\|f'\|_1)\left[\frac{2R}{L}+2\Delta_N(f)
+\frac{2}{L^2}\int_0^L(L-r)\Delta_N(f+f_r)\,dr\right].\tag{2}
\]
In fact the two translates of G_f have nonpositive Sine₂ covariance when r>R. In the Fredholm Laplace determinant for Sine₂, K(x,y)=sin π(x-y)/(π(x-y)), the positive contraction I-Q on the union of the two supports, Q=√(1-e^{-f-f_r}) K √(1-e^{-f-f_r}), has diagonal blocks I-Q_f and I-Q_{f_r}. The supports are disjoint, and the finite-dimensional Hadamard–Fischer inequality gives det(I-Q)≤det(I-Q_f)det(I-Q_{f_r}); approximate by increasing finite block projections in trace norm on the trace-class Q. Covariance is ≤1 otherwise, so stationarity and the triangular averaging kernel give Var_S(A_LG_f)≤2R/L. Expand the RHS of (1). Its difference from the Sine₂ variance is at most 2cΔ_N(f)+(2/L²)∫₀ᴸ(L-r)Δ_N(f+f_r)dr; c≤1. This proves (2). All observables are bounded; neither a factorial-moment UI estimate nor an unproved continuity of a singular trace test has been used. Standard background: Soshnikov, “Determinantal random point fields”, Russian Math. Surveys 55 (2000), §1, Theorem 2 (Fredholm generating functional), §3 (translation-invariant mixing), arXiv:math/0002099. No literature priority is asserted.

## 2. Analytic trace correction and uniform canonical finite-reflection approximation

Put p_a(z)=det(I-zU_s), q(z)=det(I-zA), and g(z)=⟨e,(I-zU)^{-1}e⟩=q(z)/p_1(z) (Jacobi complementary minor). The matrix determinant lemma gives p_a=p_1[a+(1-a)g]=q(1-aB), B=1-1/g. Cyclicity makes every eigenvalue ζ of A strictly interior: otherwise equality in the compression norm would give a U-eigenvector orthogonal to e. On |z|=1 away from the poles of g, Re g=1/2, whence |B|=1; cancellation cannot occur in the boundary residues because every weight is positive. Equivalently B(z)=η z ∏_{j=1}^{N-1}(z-ζ̄_j)/(1-zζ_j), |η|=1, with algebraic multiplicities and possible zeros retained (TRACE-1563). The map has degree N and B(0)=0. Consequently its positive powers B^k are orthonormal in H²: for k>j their boundary inner product reduces to ∫B^{k-j}=B(0)^{k-j}=0.

Take the analytic logarithm normalized at zero. With b_{m,k}=[z^m]B(z)^k (zero when k>m), and d_m(a)=Tr U_s^m−Tr A^m, we have
\[
\frac{d_m(a)}{m}=\sum_{1\le k\le m}\frac{a^k b_{m,k}}{k},\qquad
\sum_{m\ge1}\frac{d_m(a)\overline{d_m(b)}}{m^2}=\sum_{k\ge1}\frac{(a\bar b)^k}{k^2}.\tag{3}
\]
Indeed finite partial sums in k converge in H² by orthogonality and ∑k^{-2}<∞, while the power series on each compact subdisk is -log(1-aB). Formula (3) follows by Parseval. The diagonal is exactly π²/6 for the full coefficient sum at every pin; for δ=arg(a/b) in [0,2π], subtracting the two pins gives ∑_{m≥1}|Tr U_s^m−Tr U_t^m|²/m²=δ(2π−δ)/2, by the elementary Fourier series for the periodic quadratic. No finite band is replaced by this full sum.

For any finite K≥1, define P_{m,K}(a)=Tr A^m +m∑_{k≤min(m,K)} a^k b_{m,k}/k. The literal weight is w(t)=16(1−4|t−3/2|)_+². Put V_N(a)=∑_{m≥1}w(m/N)|Tr U_s^m|²/N², and V_{N,K}(a) the same sum using P_{m,K}. Then uniformly over U,N,s,
\[
\left|\sqrt{V_N(a)}-\sqrt{V_{N,K}(a)}\right|
 \le 6\left(\sum_{k>K}k^{-2}\right)^{1/2}\le\frac{6}{\sqrt K}.\tag{4}
\]
Indeed sup t√w(t)=6 (linear branches of √w; product increasing up to 3/2 and decreasing thereafter) and the reverse triangle inequality followed by (3) proves (4). The index k counts returns, NOT Fourier time m: the retained b_{m,k} are still required at m~N, and the entire native exterior trace is still present. Neither (3) nor (4) evaluates the pinned number 8/3.

## 3. Exact exterior floor formula for positive annealed tests

Let β be a continuous lift of arg B(e^{iθ}) and F_N(x)=−β(−2πx/N)/(2π), so F_N(x+N)=F_N(x)+N and F_N'(x)=N^{-1}[1+∑_j P_{ζ̄_j}(−2πx/N)]>0, where P_c(θ)=(1−|c|²)/|e^{iθ}−c|². The reciprocal polynomial and the minus sign match the PHYSICAL eigenvalue convention: x_j solves F_N(x_j)≡s mod 1. Thus the exact count in any lifted (u,v] after common origin T is floor(F_N(T+v)−s)−floor(F_N(T+u)−s). This statement remains valid across periods, and the right-continuous convention counts boundary points correctly.

Set H_T(x)=F_N(T+x)−F_N(T), common across all windows. Upon annealing s independently and uniformly on [0,1), U={F_N(T)−s} is uniform on [0,1) conditional on T, hence independent of T. For g=∑ c_j 1_{(u_j,v_j]}, c_j≥0 (overlap is harmless), its exact annealed Laplace readout is
\[
\bar{\mathcal L}_N(g)
=\mathbb E_T\int_0^1\exp\!\left\{-\sum_j c_j\left[
\lfloor H_T(v_j)+u\rfloor-\lfloor H_T(u_j)+u\rfloor\right]\right\}\,du.\tag{5}
\]
There is one shared uniform u for ALL endpoints, not independent rounding. The integral is a finite sum split at {-H_T(endpoint)} modulo 1. Single-interval void probability equals E_T(1−[F_N(T+v)−F_N(T+u)])_+. The increments are obtained by integrating the explicit positive Poisson density; no eigenbasis at the perturbed pin is needed once the exterior zeros are known. Floor counts are nonnegative; negative x/endpoints are allowed. Unit intensity and the 1-Lipschitz exponential give |ℒ(f)−ℒ(g)|≤||f−g||₁ both for the finite systems and Sine₂, so bounded smooth Laplace tests can be replaced by positive step tests. Checking (5) for every finite step f against the appropriate Sine₂ determinants, then applying §1, suffices for ALL pins. The task to prove these exterior increment laws on the actual map remains open. This neither samples a new physical common origin per point nor asserts independence of exterior zeros. A mere first moment of F'_N or individual-window expectations is not the full family.

**Sharper input: exterior union coverage alone suffices.** In fact all positive step tests can be replaced by a single type of geometric test, indexed by finite unions J of bounded intervals (u_j,v_j] with rational endpoints. Write π for projection to the unit circle R/Z, and |·| for its normalized length. A single uniform phase level s−F_N(T) must avoid the union of the image intervals. Exactly, even with overlaps or windings,
\[
 \bar\mu_N\{\xi(J)=0\}
 =\mathbb E_T\left[1-\left|\bigcup_j\pi((H_T(u_j),H_T(v_j)])\right|\right]. \tag{6}
\]
An image of length at least one covers the entire circle, and endpoints of the arcs have zero Haar measure. If (6) tends to the Sine₂ gap determinant det(I−1_J K 1_J) on L²(J) for all these J, the annealed full law tends to Sine₂ and hence every pin tends to Sine₂.

For completeness, tightness follows from unit intensity. Every subsequential law η is stationary with expected counting measure bounded by Lebesgue measure (apply lower semicontinuity to nonnegative compact continuous tests and truncate the random variable). In particular there are almost surely no atoms on a prescribed rational endpoint. All the indicated void probabilities therefore pass to this subsequential limit (integer counts, boundary null). On any finite dyadic partition of a bounded window, avoidance of all subunions, by finite inclusion-exclusion, determines the joint law of occupied cells. Place a single atom at each occupied cell's midpoint. Finer dyadic approximations converge locally to the **simple support** of every locally finite point measure, not necessarily to its original multiplicities; this follows from separation of the finitely many distinct atoms on each compact window. The simple-support law of η thus equals that of Sine₂, which is simple and already has expected measure equal to Lebesgue measure. The excess multiplicity is a nonnegative measure of zero expected mass on each bounded window, hence vanishes almost surely. Therefore η is Sine₂. The unit-intensity comparison is essential: avoidance in isolation is blind to multiplicities. This criterion does not reduce to single-interval gap probabilities.

## 4. Falsification: matching the annealed 8/3 can coexist with pinned 0

For each M≥1 let N=2M and U_0 be the regular N-clock. In its eigenbasis choose a cyclic e of squared weights (1−r)/(2M) on λ^M=+1 and (1+r)/(2M) on λ^M=−1, 0<r<1; thus g=(1−rz^M)/(1−z^{2M}). Here p_a(z)=1+r(a−1)z^M−a z^{2M}. Traces vanish unless m=jM; when m=jM their value is M times the jth power sum of the two roots in λ of λ²−r(1−a)λ−a=0. Only j=3 has positive canonical weight, so V_{2M}(a)=4|s_3(a)|²,
\[
s_3(a)=r^3(1-a)^3+3ar(1-a).
\]
In particular V_{2M}(1)=0. By elementary Fourier orthogonality its Haar mean is 8r⁶+72r²(1−r²)², continuous in r, with endpoint values 0 and 8. There is a fixed 0<r<1 at which the annealed canonical value equals 8/3 exactly for every M. For r=1/2, a=−1, a=1, the unfolded gaps in one period 2 are respectively (2/3,4/3), (1,1); length-one void probabilities are 1/6 and 0. The rank-one phase family is not universally self-averaging for nonergodic mixture limits.

Odd dimensions N=41^n can also carry this *nonnative* negative control. Put 2M=N−1, append a single eigenphase distinct from the 2M-clock and initially use e⊕0. The spectator trace contributes O(N^{-1/2}) in the normalized weighted l² norm, uniformly in phase; among m=jM still only j=3 contributes for large N, and its coefficient tends to the even-dimensional one. To make the port cyclic set e'=(√(1−ε²)e, ε), ε=N^{-3}. The projections differ in trace norm by 2ε. Thus ||U'_s−U_s||_1≤4ε, |Tr((U'_s)^m−U_s^m)|≤4mε by telescoping, so its canonical l² norm discrepancy is O(√Nε). This preserves exactly the pinned matrix, gives simple cyclic data, and preserves both the annealed limit 8/3 and pinned limit 0. The toy is an obstruction to an implication from **one annealed scalar**; it is NOT a counterexample to the literal map or to the full-law theorem.

## Scope, dependencies, and what remains

TRACE-1115 (native cyclic sites; tower only); TRACE-1563/1564 (rank-one determinant, strict exterior, Blaschke); TRACE-1599 (native first return); Grothendieck third-wave checkpoint native_regularized_clark_mean_transfer (earlier regularized scalar prefix only). TRACE-1827 concerns a different adjoint operator and higher-dimensional carrier. This lemma transfers any genuinely established annealed Sine₂ law to the physical zero phase without a separate pin estimate or moment-UI assumption, and gives concrete nonnegative exterior tests. It asserts neither native annealed convergence, the pinned V→8/3, nor all-odd BGS. Even convergence of full point-process laws does NOT imply convergence of unbounded pair statistics without appropriate uniform integrability.
