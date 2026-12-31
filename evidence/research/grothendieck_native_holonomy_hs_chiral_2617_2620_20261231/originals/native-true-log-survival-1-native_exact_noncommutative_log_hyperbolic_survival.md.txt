# Noncommutative real-logarithm hyperbolic escape for exact broad mixed-sign survivor holonomies

Use the actual native conventions, full genuine hard two-tape projector, true residual loss D and moving centers of `native_sharp_broad_nonlinear_difference_near_planck_survival.md`, but **no** growing-frequency symbol calculus is used in this companion. Input: fixed primitive mixed holonomies satisfy
\[
 \|[M_{e_1},M_{e_2}]\|\le\eta_N,\qquad
 \|M_{B^{-1}e_i}-M_{e_1}^{(B^{-1})_{1i}}M_{e_2}^{(B^{-1})_{2i}}\|\le\eta_N,\quad i=1,2. \tag{1}
\]
All exponents are fixed, absolute column sums at most 7. Exact holonomy covariance is used throughout. The improved relative fixed-winding multiplication proof in preparation by the geometry collaborator gives $\eta_N=O(N^{-b'}\log^2 N)$ with $b'>.99$; pending independent review of that imported estimate, the result is unconditional **as a formula in eta** under (1). In particular it does not pretend the older weak fixed-multiplicativity exponent is summably small if it is not. For each J, every actual broad surviving trajectory obeys
\[
 \boxed{\sum_{J\le t\le h-J}\sum_{i=1,2}\|(M_{e_i}-e(e_i\cdot y_t))X_t\|^2
 \le C\{D+h(\lambda^{-2J}+\eta_N^2+N^{-2b})\}.}\tag{2}
\]
Choosing $J=C\log N$ sufficiently large and $h\asymp N$ gives RHS $CD+o(1)$ if $\eta_N=o(N^{-1/2})$. The constant is independent of J,h and of the true track. This reaches the full summed Heisenberg scale without a symbolic floor, at fixed anchor phases, but does not itself give the complementary mixed-sign norm gap.

## 1. Small-tail spectral projections and real logarithms

Use the exact separation lemma (equation (3) of the near-Planck source) at *smaller* thresholds: $r_0=.001,r_1=.002,R=.005$, permitted since actual ordinary broad displacement and relative holonomy perturbation are $O(10^9\tau)$. Hence for normalized $M_{e_i}$ at every actual date, the spectral projection $Q_{bad}=1_{|M_{e_i}-e(e_i\cdot y_t)|\ge R}$ obeys $\|Q_{bad} P_t\|\le C N^{-b}$. This includes the literal $N^{-.999\ldots}$ commutator bound and does not rely on the larger .2 threshold used for the earlier classical first-exit proof.

Take a fixed smooth real function $\ell$ on the unit circle, equal to the real principal argument divided by $2\pi$ wherever $|z-1|\le .005$, and with $\|\ell\|_\infty\le .01$. Such a cutoff exists since the argument divided by $2\pi$ on the good arc is less than .001. Also choose a fixed smooth $\ell_{big}$ equal to the same argument wherever $|\operatorname{Arg} z/(2\pi)|\le .08$. For any unitary U, $U-e^{2\pi i\ell(U)}$ vanishes on its good spectral arc and has norm at most two on the complement. Likewise $\ell_{big}(U)-\ell(U)$ vanishes there. These are actual spectral calculus identities, including the endpoints.

## 2. Local approximate multiplication yields an additive log recurrence on the test vector

Let U,V,U' be arbitrary unitaries with $\|[U,V]\|\le\eta$ and $\|U'-U^aV^c\|\le\eta$, $|a|+|c|\le7$. Write A=$\ell(U)$, C=$\ell(V)$, A'=$\ell(U')$, $E=e^{2\pi i A}$, $F=e^{2\pi i C}$, $K=aA+cC$, $G=e^{2\pi iK}$. Let $d_U,d_V,d_{U'}$ be the respective bad-spectral projection norms on a test vector x, and assume $\|x\|\le1$. Then
\[
 \|(A'-aA-cC)x\|\le C_0(\eta+d_U+d_V+d_{U'}).\tag{3}
\]
Here C_0 is uniform for all indicated fixed exponent pairs. First, smooth Fourier calculus and unitary signed-power telescopes give $\|[A,C]\|+\|[U,C]\|+\|[V,A]\|\le C\eta$. Since E,F commute with U,V respectively, bounded signed powers satisfy
\[
 \|(U^aV^c-E^aF^c)x\|\le C(d_U+d_V+\eta).
\]
For example commute $V^c$ through $U^a-E^a$ with error O(eta), then use the exact good-arc identity on x for the first factor, and norm bounded by one for the left factor multiplying $(V^c-F^c)x$. The signed powers case is identical by scalar spectral calculus and commutator telescoping. Duhamel for bounded selfadjoints gives $\|e^{2\pi i(a A+c C)}-E^a F^c\|\le C\|[A,C]\|\le C\eta$: differentiate the usual product interpolation, where the residual is the time-integrated commutator, and all exponential factors are unitary. Thus $\|(U'-G)x\|\le C(d_U+d_V+\eta)$. Also $\|[U',K]\|\le C\eta$ from $U'\approx U^a V^c$ and the commutator bounds above, so $\|[U',G]\|\le C\eta$. For a positive integer n, telescope $U'^n-G^n$ around $(U'-G)$ and commute that difference past right G-powers; inserting x yields
\[
 \|(U'^n-G^n)x\|\le n\|(U'-G)x\|+C n^2\eta.
\]
For n negative the inverse identity $(U')^{-1}-G^{-1}=(U')^{-1}(G-U')G^{-1}$ and the same commutator bound give the identical estimate with |n| and adjusted C. The Fourier absolute first and second moments of $\ell_{big}$ are finite. Therefore $\|(\ell_{big}(U')-\ell_{big}(G))x\|\le C(d_U+d_V+\eta)$. Since $\|K\|\le7/100$, functional calculus gives $\ell_{big}(G)=K$ exactly on its entire spectrum, not just the selected vector. Replace $\ell_{big}(U')$ by $\ell(U')$ with defect at most $Cd_{U'}$, proving (3). No simultaneous diagonalization, branch wrap, or approximate-product comparison on an uncontrolled vector was used.

## 3. Exact covariance, hyperbolic Green bound, and summing the true losses

Fix interior t. On its original Hilbert space put
\[
 U_j=e(-e_1\cdot y_{t+j})(Q\otimes Q)^{-j}M_{e_1}(Q\otimes Q)^j,\quad
 V_j=e(-e_2\cdot y_{t+j})(Q\otimes Q)^{-j}M_{e_2}(Q\otimes Q)^j.
\]
Conjugating (1) at every j and using $y_{t+j+1}=L y_{t+j}$, $L=B^{-T}$, gives precisely the two recurrence products with exponents the columns of $B^{-1}$, with the displayed scalar normalizations exact. In particular approximate commutators and multiplication errors are bounded by the same eta **uniformly** over all signed j, not by a growing-winding semiclassical error. On the fixed vector $x=X_t$, write $F_j=(\ell(U_j)x,\ell(V_j)x)$ in the direct sum of two identical Hilbert spaces, with bounded norm. Applying (3) to the two products gives
\[
 F_{j+1}=LF_j+E_j,\qquad\|E_j\|\le C(\eta+d_{U_j}+d_{V_j}+d_{U_{j+1}}+d_{V_{j+1}}).
\]
The exact two-sided hyperbolic Green solution over [-J,J] (stable projection from the left endpoint, unstable from the right, with signed geometric propagation of the residuals) gives
\[
 \|F_0\|\le C\lambda^{-J}+C\sum_{-J\le j<J}\lambda^{-|j|}\|E_j\|,
 \quad \|F_0\|^2\le C\lambda^{-2J}+C\sum_{-J\le j<J}\lambda^{-|j|}\|E_j\|^2.
\]
Only the finite-dimensional real matrix L acts on the direct-sum index; the same stable/unstable decomposition acts with identity on the Hilbert factor. The squared bound is ordinary Cauchy with summable geometric weights. By the spectral tail lemma at the actual date t+j, exact covariance, and the original residual transport,
\[
 d_{U_j}^2+d_{V_j}^2\le C[N^{-2b}+|j|\sum_{s\text{ between }t,t+j}\|g_s\|^2].
\]
Sum over all interior t. For fixed lag j a residual enters at most |j| intervals, and $\sum_{j\in\mathbb Z}\lambda^{-|j|} j^2<\infty$. Hence summed central real-log defect squared is at most RHS(2). Finally $\|(U_0-I)x\|\le2\pi\|\ell(U_0)x\|+2d_{U_0}$ and similarly V, from the exact good-arc functional calculus. This proves (2). The bound is valid for h≥2J; otherwise its interior is empty. The small per-date eta errors are squared, allowing completion of the logarithmic window at J=C logN without a growing-symbol comparison.

**Quantitative consequence and limitation.** Taper the original trajectory by a real smooth function supported on central proportional h and take the time Fourier transform. Exact Parseval gives summed mixed holonomy defects squared O(D+o(1)) from (2) (unit phases moving in general, take zero track for static common modes). The common-clock tapered residual squared is O(D+1/h). Thus on any survivor of norm bounded below over h~N there is an actual all-traceless unit common near-eigenvector with squared combined fixed-anchor defect O((D+o(1))/N) (zero track). A native uniform gap >>N^{-1/2} in this mixed representation would rule it out; this companion does not claim that gap. The half-period tower center is genuinely zero by TRACE1974. No positivity of the sym/antisym signed trace is inferred from this quasimode criterion.
