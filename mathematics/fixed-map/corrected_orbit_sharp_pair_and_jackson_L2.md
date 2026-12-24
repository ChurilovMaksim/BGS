# Corrected orbit determinant: sharp zero matching, pair statistics, and finite Jackson count polynomials

**Claim:** BGS-TRACE-1130.

Scope. Literal \(U_N\), zero character, \(\tau=10^{-80}\), \(N=41^n\). Write \(B_N\) for the TRACE-765 outer-band matrix with \(\|B_N-U_N\|_{\rm op}\le \epsilon_N=O(N^{-2})\); \(p_N(m)\) is its corrected analytic orbit sum, with \(|p_N(m)-{\rm Tr}\,B_N^m|\le C N\beta^m\), \(\beta<1\). TRACE-1128 identifies the zeros in a fixed disk around the closed unit disk as the reciprocals of the eigenvalues of \(B_N\), counted algebraically. Below every eigenangle is reflected (angles of those reciprocal zeros), matching the Fourier convention of TRACE-1128. The only spectral crowding input is the actual short-trace arc cap \(\#\{\theta_j(U_N)\in I\}\le C N(|I|+1/\log N)\) (angular units, all arcs); it follows from the TRACE-113 Fejér argument. No pair moment bound, uniform integrability, minimum gap, or evaluation of the zero-count law is assumed. The proof does not give a new pinned native form-factor limit.

## 1. Two simultaneous kinds of stability (they need not use the same matching)

Schur triangularize \(B\) by a unitary change of basis as \(T\). The singular values of \(T\) and the eigenvalue moduli \(r_j=|\lambda_j(B)|\) both belong to \([1-\epsilon,1+\epsilon]\), by comparison to \(U\) and its inverse. Thus \(\|T-(T^{-1})^*\|=\|(T^*)^{-1}(T^*T-I)\|\le C\epsilon\). Because \((T^{-1})^*\) is lower triangular, the strict upper part \(R\) of \(T\) is the upper triangular truncation of \(T-(T^{-1})^*\). That truncation has operator norm \(O(\log(2N))\) as a map on \(N\)-dimensional matrices: conjugate by \(D(t)=\operatorname{diag}(e^{ijt})\), multiply by the one-sided Fourier polynomial of modes \(1,\ldots,N-1\) with the sign selecting negative index differences, and integrate \(dt/(2\pi)\). Its \(L^1\) norm is \(O(\log(2N))\) by \(\min(N,\,C/|t|)\). The unitary obtained by replacing \(T\) by \(\operatorname{diag}(\lambda_j/r_j)\), and conjugating back, is therefore within \(C\epsilon\log(2N)\) of \(U\) in operator norm. A unitary geodesic between these unitaries has Hermitian generator with norm \(O(\epsilon\log(2N))\); analytic eigenphase branches along it have derivative bounded by this norm (differentiate at simple points or apply the derivative on each crossing eigenspace). Following these branches gives an angular matching with maximal displacement \(O(\epsilon\log(2N))\). Radial error of reciprocal zeros is \(O(\epsilon)\). This improves TRACE-1128's uniform unfolded collar from \(O(1/\log N)\) to \(O(\log N/N)\).

For rooted distribution estimates we instead use the elementary Schur RMS argument already used in TRACE-847. The determinant product identity gives \(\sum\log \sigma_j^2=\sum\log r_j^2\) for singular values \(\sigma_j\). Hence \(\|R\|_F^2=\sum(\sigma_j^2-r_j^2)=O(N\epsilon^2)\) by the Taylor expansion of log at one. Thus the same phase-normalized Schur diagonal, in the physical basis, is within \(C\sqrt N\epsilon\) of \(U\) in Frobenius norm. Hoffman–Wielandt applies to the two unitaries, giving angular RMS \(O(\epsilon)\) (circular distance is at most \(\pi/2\) times chord distance). On unfolding to circle length \(N\), this matching has average absolute displacement \(O(N\epsilon)=O(1/N)\). No Hoffman–Wielandt invocation for two nonnormal matrices is made.

Write \(M_N=N/\log N\). For any fixed window diameter the actual cap and the maximum-displacement matching give \(O(M_N)\) points in **every** such unfolded window, for the physical and zero-angle processes alike.

## 2. Additive transfer for actual sharp pair tests without a bounded variance assumption

Use the RMS matching and a common uniform root \(x\) on the unfolded circle. Let \(X_f(x)=\sum_j f(y_j-x)\) for physical reflected points and \(Y_f(x)\) for radial projections of the matched zeros, with each test periodically extended. All tests are fixed, bounded, and compactly supported. For a test of bounded variation,
\[
 {\mathbb E}_x |X_f-Y_f|
 \le {\operatorname{Var}(f)\over N}\sum_j d_j
 \le C_f/N,
\]
because each translated periodic test has integrated translation error at most its circular shift length \(d_j\) times its variation. Both statistics have modulus at most \(C_f M_N\) by the true and transferred caps. Consequently
\[
 {\mathbb E}|X_f-Y_f|^2\le C_f/\log N,\qquad
 {\mathbb E}|X_f X_g-Y_f Y_g|\le C_{f,g}/\log N .
 \tag{1}
\]
This covers sharp interval counts, their factorial second moments (subtract the intersection count from the product), and mixed products, whether or not either second moment is bounded uniformly in \(N\). Total variation of a finite count vector is \(O(k/N)\) for \(k\) windows by coupling and the first bound, for supports and variations uniformly bounded.

More generally, for a globally Lipschitz \(F(u,v)\) with compact support, its rooted ordered distinct-index statistic differs in \(L^1(dx/N)\) by \(C_F/\log N\). Telescope one matched coordinate at a time. For a displacement \(d_j\le1\), the difference is bounded by the Lipschitz constant times \(d_j\), and occurs only when an old or new first coordinate is in the projection of the compact support. There are \(O(M_N)\) candidate second coordinates at each root there. Its permitted root set has unfolded length \(O_F(1)\). For \(d_j>1\) use twice the supremum of \(F\), which is at most \(C_F d_j\), with the same union of root sets. Integrating and summing gives \(C_F M_N N^{-1}\sum d_j\). If the two labeled points coincide in angle, they are still separately indexed; telescoping preserves the exclusion of equal indices. The same argument without a root transfers the normalized pair-spacing statistic \(N^{-1}\sum_{i\ne j}F_0(y_i-y_j)\) for compact Lipschitz \(F_0\): fix the displaced label and use the same fixed-width neighbor cap. This is additive *transfer* to the actual determinant zeros, not convergence or tightness of the second moments.

## 3. A finite, explicit, corrected-orbit approximation in \(L^2\)

Choose \(K=\lfloor N^2\rfloor\). For integer \(m\), let \(t_m=(1-|m|/(K+1))_+\) be the Fourier coefficients of the usual degree-\(K\) Fejér kernel \(F_K\). Define the positive mean-one Jackson kernel \(J_K=F_K^2/\int F_K^2\,d\theta/(2\pi)\), and let \(c_m=(t*t)_m/\sum_j t_j^2\). Thus \(c_0=1\), \(c_m=c_{-m}\), \(|c_m|\le1\), and \(c_m=0\) for \(|m|>2K\). For compact BV \(f\), put \(\widehat f_+(s)=\int_{\mathbb R}f(u)e^{2\pi i s u}\,du\). For real \(f\) define the real finite polynomial
\[
 {\cal J}_{N,f}(x)=\int f+
 2\Re \sum_{m=1}^{2K} c_m {p_N(m)\over N}\,
                 \widehat f_+(m/N)e^{2\pi i m x/N}.
 \tag{2}
\]
In (2) \({\rm Tr}\,U^m/N\) is exactly the reflected-point Fourier coefficient paired with \(\widehat f_+(m/N)\). Sign conventions are uniform.

**Claim:**
\[
 \big\|X_f-{\cal J}_{N,f}\big\|_{L^2(dx/N)}
       \le {C_f\over\sqrt{\log N}}+O_f(N^{-\delta}) .
 \tag{3}
\]
In particular squared uniform integrability for the finite polynomial and for the actual sharp window count are equivalent, with no occupancy hypothesis besides the established arc cap. If either sequence has bounded second moments then the other does, and their second moments differ by \(o(1)\). In the absence of boundedness, do not infer an absolute \(o(1)\) difference of the raw polynomial's square moments from (3) alone; (1) is the separate additive statement for sharp zeros.

**Angular Jackson smoothing.** \(\int F_K^2\,d\theta/(2\pi)\asymp K\), and \(J_K(\theta)\ll K (1+K|\theta|)^{-4}\), using the explicit Fejér sine quotient on \(-\pi\le\theta\le\pi\). Its unfolded displacement has mean absolute value \(O(N/K)\). Let \(J*Y_f\) denote angle-only Jackson smoothing of the sharp zero process. The root-integrated BV translation estimate gives \(L^1\) smoothing error \(O_f(N/K)\); since the kernel is positive mean-one, \(\|J*Y_f\|_\infty+\|Y_f\|_\infty\le C_f M_N\). Therefore its squared \(L^2(dx/N)\) smoothing error is \(O_f(M_NN/K)=O_f(1/\log N)\). Equation (1) covers \(X_f-Y_f\).

**Radial adjustment of the finite Jackson polynomial.** Let \(a_j=-N\log r_j=O(N\epsilon)=O(N^{-1})\); signs may vary. For a real \(a\) in that range put
\[
 k_{K,a}(u)=N^{-1}\sum_{m\in\mathbb Z}c_m e^{-a|m|/N}e^{2\pi i m u/N}.
\]
It is a finite polynomial (thus no interior-convergence condition, even for \(a<0\)). Acting by it on each shifted test instead of the \(a=0\) kernel puts exactly the factor \(r_j^m\) into the \(m\)-th eigenvalue contribution. The resulting root polynomial is precisely (2) with \(p_N(m)\) replaced by \({\rm Tr}\,B^m\).

To estimate the radial adjustment, \(\sup|\Delta c_m|\le C/K\), \(\sup|\Delta^2 c_m|\le C/K^2\) follow by distributing differences to the tent coefficients in \(t*t\): \(\|t\|_1\asymp K\), \(\|\Delta t\|_\infty\le 1/(K+1)\), and \(\|\Delta t\|_1=2\). For \(g_m=|m|e^{-a|m|/N}\) on \(|m|\le 2K+2\), the assumption \(|a|K/N=O(1)\) gives \(|g_m|\le CK\), \(|\Delta g_m|\le C\), and \(|\Delta^2 g_m|\le C/K\) away from the single cusp at \(m=0\), where it is bounded by a constant. The discrete product rule yields \(\sum_m|\Delta^2(c_mg_m)|\le C\) (the stated sizes apply also at the support boundaries), uniformly throughout the radial paths. Two summations by parts then give
\[
 |\partial_a k_{K,a}(u)|\le C/d(u,N\mathbb Z)^2\quad(d>0),
 \tag{4}
\]
because \(N^{-2}|1-e^{2\pi i u/N}|^{-2}\ll d^{-2}\). This is only used outside a fixed enlarged support. For one compact BV test, \(|\widehat f_+(m/N)|\le C_f\min(1,N/|m|)\) gives by Parseval in ordinary unfolded Lebesgue measure \(du\)
\[
 \|\partial_a(k_{K,a}* f)\|_{L^2(du)}^2
  =N^{-3}\sum_m |m|^2 c_m^2 e^{-2a|m|/N}|\widehat f_+(m/N)|^2
  \le C_f K/N.
 \tag{5}
\]
Reflection of \(f\) for the root sign does not change either bound.

For each point its radial correction is the integral of this derivative over a path of length \(\le C N\epsilon\). Split the translated correction into a fixed enlarged support interval centered at its zero angle and its complement. At every root at most \(C_f M_N\) such local intervals overlap. Pointwise Cauchy and (5) lift one-point bounds to squared \(L^2(dx/N)\) error at most \(C_f M_N(N\epsilon)^2 K/N=O_f(1/\log N)\). Outside the interval, convolution of (4) with the compact test gives \(C_f(1+d)^{-2}\) on the distance to the shifted support. Summing over unfolded distance shells of width one, each of actual multiplicity \(O(M_N)\), bounds the remaining pointwise radial error by \(C_f M_N N\epsilon=O_f(1/\log N)\). This establishes the required radial estimate without applying the uniform trace-error bound separately at \(O(N^2)\) clocks.

**Orbit error.** Replace \({\rm Tr} B^m\) by \(p_N(m)\) in this finite sum. Split at \(H=\lfloor c\log N\rfloor\). For \(m>H\) use \(N^{-1}|{\rm Tr}B^m-p_N(m)|\le C\beta^m\). For \(m\le H\), the absolute orbit weights give \(|p_N(m)|\le C\kappa^m\), and the TRACE-113 short prefix plus norm telescoping gives \(|{\rm Tr}\,B^m|\le C\kappa^m+N m\epsilon(1+\epsilon)^{m-1}\), increasing fixed \(\kappa\) if necessary. A sufficiently small fixed \(c\) makes the normalized short error sum \(O(N^{-\delta})\) for some \(\delta>0\). Since \(|c_m|\le1\) and \(|\widehat f_+|\le\|f\|_1\), the orbit replacement has uniform error \(O_f(N^{-\delta})\). Summing the angular, radial and orbit estimates proves (3). For \(f=1_I\), nearest-nonnegative-integer rounding of \({\cal J}_{N,f}\) still has total variation error \(o(1)\) in its rooted count law; the RMS sharp-zero coupling in Section 2 gives the stronger direct \(O(1/N)\) TV statement if one does use the zeros.

## 4. What this does not evaluate

The finite polynomial uses corrected orbit clocks up to \(2N^2\), not merely up to \(O(\log N)\) or one fixed Heisenberg band. The positive angular part is a smoothing tool; \(p_N(m)\) remains the complete signed sum of actual orbit phases. The proof neither evaluates the distribution of (2) nor replaces that action interference with independent phases. In particular it gives no Sine2 law or full unmarked Heisenberg-band value. The transfer of second-moment tails in (3) is a feasible enough target for an orbit-series approach, not a proof of such tails.

The simpler finite cutoff \(K=\lfloor N^2/\sqrt{\log N}\rfloor\) also works without the radial kernel proof: squared angular smoothing error is \(O(M_N N/K)\); normalized trace telescoping gives \(m\epsilon(1+\epsilon)^{m-1}\), and Parseval after multiplication by \(\widehat f_+(m/N)c_m\) gives squared radial-plus-angular comparison \(O_f(N^2\epsilon^2K)\). This proves the weaker rate \(O((\log N)^{-1/4})\) in \(L^2\).
