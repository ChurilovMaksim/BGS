# Uniform weak circular-resampling stability along the actual critical parameter flow

**Registry:** BGS-TRACE-1571 (general and native residual transport), BGS-TRACE-1572 (corrected primitive-orbit purification). **Status: unconditional transport estimate, not the native Gibbs conclusion.** On the same literal \(N=41^n\) operator, the full finite circular determinant-resampling residual of the native conditional DLR route is uniformly Hölder continuous on the actual critical coupling parameter scale. The estimate holds without a discriminant bound, spacing or pair-count cap. Its normalized-kernel mechanism uses an oriented **path measure of spectral displacements** and the exact beta=2 projection-determinantal variance of the conditional Gibbs reference. A rank-two off-diagonal multiplication commutator controls the response independently of the interior count, giving the square-root rate. An elementary oscillation-only argument also gives a one-third fallback. Additive constants cancel after normalization. A separate exact harmonic weak-tail bound also controls its unnormalized value without a logarithmic loss. No independently randomized phases, auxiliary matrices, or nonnative comparators are used in the actual application. It transfers (but does not evaluate) a bounded weak residual averaged on a shrinking critical corridor. The genuinely new work below is control of the full-circle moving exterior, not the already-known local-Laplace transport or the conditional DLR equivalence. Prior native kinetic input: TRACE-428, which applies at \(t_N(u)=\tau+u\sqrt{\lfloor c\log N\rfloor}/N^2\).

## 1. Statement

Let \(\mathbb T_N=\mathbb R/N\mathbb Z\), let \(X,Y\) be two deterministic \(N\)-label configurations on it, counted with multiplicities, and extend periodically to the line. Choose any matching of their labels by oriented shortest circular displacements \(\Delta_j\in[-N/2,N/2]\), so \(y_j=x_j+\Delta_j\bmod N\), and put
\[
d=\frac1N\sum_{j=1}^N|\Delta_j|.
\]
For a fixed bounded nondegenerate interval \(I=(a,b)\) (endpoint convention immaterial to a uniform origin) and nonnegative compactly supported Lipschitz \(\phi\), let \(F_\phi(\xi)=e^{-\langle\phi,\xi\rangle}\). Let \(K^{\rm circ}_{I,N}\) be the actual full circular Gibbs reference resampler, leaving the exterior and inside count fixed, sampling \(n\) replacement points in \(I^n\) with density proportional to
\[
\prod_{i<j}|2\sin(\pi(y_i-y_j)/N)|^2
  \prod_{i=1}^{n}\prod_{u\in \xi|_{\mathbb T_N\setminus I}}|2\sin(\pi(y_i-u)/N)|^2 .
\]
This is exactly the secular-determinant ratio resampler in the conditional native DLR theorem. For uniform common origin \(s\) on the circle, write \(P_X,P_Y\) for the corresponding uniform-origin laws. Define their residuals \(R_{I,\phi,N}(X)=P_X(F_\phi-K^{\rm circ}_{I,N}F_\phi)\) and likewise \(Y\).

**Theorem.** Uniformly in the configurations, the matching and all sufficiently large \(N\) relative to \(I,\operatorname{supp}\phi\),
\[
\boxed{\quad |R_{I,\phi,N}(X)-R_{I,\phi,N}(Y)|
                     \le C_{I,\phi}\min(1,d^{1/2}).\quad} \tag{1}
\]
Here the constant is independent of every microscopic gap and of local count moments. A separate elementary density-ratio argument gives the weaker rate d^{1/3} using only unit mean intensity, without the projection-determinantal variance. Consequently for the unchanged native family \(U_N(t)=e^{iNtA_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), on any fixed compact critical parameter interval with
\[
t_N(u)=\tau+u\sqrt{\lfloor c\log N\rfloor}/N^2 ,
\]
the full native circular residual obeys
\[
\boxed{\quad |R_{I,\phi,N}(U_N(t_N(u)))-R_{I,\phi,N}(U_N(t_N(u')))|
                  \le C_{I,\phi,U_*}|u-u'|^{1/2}.\quad} \tag{2}
\]
Use any fixed cutoff constant \(c>0\) allowed by TRACE-428. In particular for every \(0<\epsilon\le U_*\), the pin residual differs from its unweighted true coupling average over \([-\epsilon,\epsilon]\) by at most \(C\epsilon^{1/2}\). This is a genuine uniform estimate for the actual unmodified full-circle reference kernel even where a possible tiny gap makes the ordinary discriminant unstable.

## 2. Positive harmonic weak-tail bound for a path measure

For a finite positive measure \(\nu\) on \(\mathbb T_N\), mass \(A\), define the holomorphic Herglotz function
\[
H(z)=\int\frac{1+z e(-u/N)}{1-z e(-u/N)}\,d\nu(u),\qquad |z|<1 .
\]
Here \(e(x)=e^{2\pi ix}\). If \(A>0\), its real part is strictly positive and \(H(0)=A\). For any threshold \(T>0\), the principal argument \(\arg(H(z)-iT)\) is harmonic and in \((-\pi/2,\pi/2)\). Its shifted value by \(+\pi/2\) is nonnegative, has mean on every inner circle equal to \(\arctan(A/T)\le A/T\), and is at least \(\pi/2\) wherever \(\operatorname{Im}H\ge T\). The same argument for the lower tail gives on every radius \(r<1\)
\[
 \operatorname{Haar}\{|\operatorname{Im}H(r e(s/N))|>T\}
                      \le C A/T .
\]
If \(A=0\) the bound is trivial. On any set of \(s\) separated from the support of \(\nu\), the boundary value of its imaginary part is the ordinary finite integral of \(\cot(\pi(s-u)/N)\). Pass there to the limit with a slightly smaller strict threshold (Fatou). For a real signed measure \(\sigma\), apply the two bounds separately to its positive and negative parts and use the union bound. Hence, on any measurable set \(G\) where \(s+y_0\) is separated from the support of \(\sigma\),
\[
 \Pr_s\left(G\cap\left\{
 \left|\frac{\pi}{N}\int\cot\left(\frac{\pi(s+y_0-u)}N\right)d\sigma(u)\right|>t
                         \right\}\right)
              \le \frac{C|\sigma|(\mathbb T_N)}{Nt}.       \tag{3}
\]
The bound does not require the principal value on the rest of the circle. It is valid also for non-atomic signed measures, unlike an argument restricted to finite atomic spectral Clark transforms. For positive atomic \(\nu\) it can alternatively be read from the exact circular Cauchy law, since \((H-A)/(H+A)\) is inner and vanishes at zero.

## 3. Oriented angular transport and the exterior determinant potential

It suffices to prove (1) for \(0<d\) sufficiently small; \(d=0\) is equality, and for larger \(d\) boundedness adjusts the constant. Along each matched label use the circular path \(\gamma_j(v)=x_j+v\Delta_j\bmod N\), \(0\le v\le1\). Form the real signed path measure and its nonnegative dominating measure
\[
 \sigma=\sum_j\Delta_j\int_0^1\delta_{\gamma_j(v)}\,dv,\qquad
 \sigma_*=\sum_j|\Delta_j|\int_0^1\delta_{\gamma_j(v)}\,dv.
\]
Then \(|\sigma|\le\sigma_*\) and \(\sigma_*(\mathbb T_N)=Nd\). For a small \(\eta>0\), let \(G_\eta\) be the event that **none** of the translated paths \(\gamma_j(v)-s\) touches the circular closed \(\eta\)-neighborhood of either endpoint \(a,b\) of \(I\). For a given path and endpoint, the offending origins lie in an arc of length at most \(|\Delta_j|+2\eta\) (truncated by \(N\) if necessary). The union bound gives
\[
 \Pr(G_\eta^c)\le 2d+4\eta.                                  \tag{4}
\]
This requires neither a minimum gap nor a bound on the number of nearby labels. On \(G_\eta\) every matched path remains entirely inside or entirely outside \(I\) in circular coordinates; the inside count \(n\) is unchanged, and each exterior path is separated from the whole interval by at least \(\eta\).

For those origins let \(D_s(y)\) be the logarithm of the ratio of the two single-particle exterior chord products (not their squares) for \(Y\) versus \(X\) at \(y\in I\). The matched paths lying outside \(I\) determine a restricted path measure \(\sigma^{\mathrm{out}}_s\). The ordinary path fundamental theorem of calculus, with no passage through a chord zero, gives the exact identity
\[
 D_s(y)=-\frac{\pi}{N}\int
                   \cot\left(\frac{\pi(y+s-u)}N\right)
                    d\sigma^{\mathrm{out}}_s(u).             \tag{5}
\]
The choice of oriented shortest circular lifts makes this valid also for paths that cross the coordinate seam. Importantly the unrestricted \(\sigma\) is fixed independently of \(s\), whereas its exterior restriction is not.

The normalized kernel depends only on the potential modulo a constant; no control of its value at a single point is needed. Differentiate the kernel in (5). Its derivative in absolute value is
\((\pi/N)^2\csc^2(\pi(y+s-u)/N)\le C/\operatorname{dist}_N(u-s,I)^2\)
for exterior paths, where \(\operatorname{dist}_N\) is shortest circular distance to the interval. Use the dominated measure and note that
\[
 \frac1N\int_{\mathbb T_N}
   \frac{{\bf1}_{\{\operatorname{dist}_N(z,I)\ge\eta\}}}
   {\operatorname{dist}_N(z,I)^2}\,dz\le \frac C{N\eta}.
\]
It follows by Fubini, directly for the derivative supremum, that
\[
 \mathbb E_s[ {\bf1}_{G_\eta}\operatorname{Lip}_I D_s]
 \le \int \frac{d\sigma_*(u)}N\int_{\mathbb T_N}
   \frac{C{\bf1}_{\{\operatorname{dist}_N(z,I)\ge\eta\}}}
   {\operatorname{dist}_N(z,I)^2}\,dz
 \le C d/\eta.                                             \tag{6}
\]
Here the Lipschitz seminorm is at most the derivative supremum; the oscillation estimate follows with the additional factor |I|.
This does not require the signed harmonic weak-tail argument in §2. For the unnormalized potential that separate argument is useful: additionally buffer a fixed \(y_0\in I\), giving a smaller event \(G'_\eta\) with excluded probability at most \(3d+6\eta\). Then subtract the interior paths from the unrestricted cotangent transform (3) at \(s+y_0\). The absolute interior subtraction on \(G'_\eta\) is at most \((C/\eta)\int{\bf1}_{u-s\in I}\,d\sigma_*(u)\), with expectation at most \(C_I d/\eta\) because the path mass is \(Nd\). Combining (3), (6), and Markov gives the independent unnormalized estimate
\[
 \Pr\bigl((G'_\eta)^c\cup(G'_\eta\cap\{\sup_I|D_s|>t\})\bigr)
 \le C_I(d+\eta+d/t+d/(\eta t)).
\]
It avoids the logarithmic loss of summing absolute distant log changes label by label. The normalized estimate below is simpler and stronger because its additive potential constant cancels exactly.

## 4. Normalized resampling and bounded residual: elementary one-third fallback

On \(G_\eta\) the two reference circular kernels have the same interior count \(n\), and their interior Vandermonde factors are identical as functions of the replacement coordinates. Their unnormalized squared exterior densities differ by \(\exp(2\sum_{i=1}^n D_s(y_i))\). Factoring out \(\exp(2n\inf_I D_s)\) leaves a multiplier between \(1\) and \(e^{2n\omega_s}\), where \(\omega_s=\operatorname{osc}_I D_s\). Thus the ratio of normalized densities is between \(e^{-2n\omega_s}\) and \(e^{2n\omega_s}\). The interior TV discrepancy is at most
\[
 \min(1,e^{2n\omega_s}-1)\le C\min(1,n\omega_s)\le C\sqrt{n\omega_s}.
\]
The bound applies for \(n=0\) as well, and for all replacement fibers, ordered or unordered. Coincidence loci have Lebesgue measure zero and identical vanishing Vandermonde. The exact mean count is \(\mathbb E_s n=|I|\) for the original uniform-origin law even when repeated labels are present. By Cauchy--Schwarz and (6),
\[
 \mathbb E_s[ {\bf1}_{G_\eta} \operatorname{TV}_{\rm int}]
 \le C (\mathbb E_s n)^{1/2}
          (\mathbb E_s[ {\bf1}_{G_\eta}\omega_s])^{1/2}
 \le C_I\sqrt{d/\eta}.
\]
The error from excluded origins is at most \(2d+4\eta\). Choose \(\eta=d^{1/3}\) (for small \(d\) within the geometric margins) to obtain the uniform rate
\[
 \mathbb E_s[ {\bf1}_{G_\eta}\operatorname{TV}_{\rm int}]
       +\Pr(G_\eta^c)\le C_I d^{1/3}.                         \tag{7}
\]
This TV concerns the two **reference resamplers**, not a comparison of the actual finite conditional law with Gibbs. Those actual finite conditional laws are singular. The proof uses the mean count, not a count tail cutoff or any higher count moment.

For the bounded compact \(\phi\), the original Laplace observables under the matched periodic configurations differ in uniform-origin mean by at most \(d\|\phi'\|_1\). In fact use the path fundamental theorem for the periodization of \(\phi\), average over \(s\) before summing labels, and use that the exponential on the nonnegative axis is 1-Lipschitz. On \(G_\eta\) the matched exterior contribution to the Laplace factor after resampling admits the same bound: restrict the sum to exterior paths, take absolute values and bound by the sum over all paths. For sufficiently large \(N\) no other periodic copy of the replacement interval intersects the fixed support of \(\phi\); equivalently one may periodize the mark consistently. The difference between the two resampled inside factors is at most the bounded total variation discrepancy (7). Combining proves the elementary fallback rate d^{1/3}. Compact continuous nonnegative tests can also be approximated uniformly on a fixed compact support by Lipschitz ones once the marked counts are controlled; the displayed theorem only needs the Lipschitz determining class.

## 4a. Beta=2 projection commutator: the stronger square-root transport rate

Fix a count \(n\ge1\), an interval \(I\) with \(|I|<N/2\), and any finite one-particle measure \(\mu(dy)=w(y)dy\) on \(I\) with positive density almost everywhere. Write \(\zeta(y)=e(y/N)\) and let \(P\) be the orthogonal projection in \(L^2(\mu)\) onto \(\operatorname{span}\{1,\zeta,\ldots,\zeta^{n-1}\}\). The powers are linearly independent because a nonzero polynomial has finitely many zeros and the weight is positive almost everywhere. The circular squared Vandermonde law with product weight \(\prod_i w(y_i)\) is the rank-\(n\) projection determinantal law. Indeed the squared determinant of the powers is the squared circular Vandermonde. Orthogonalizing these powers in \(L^2(\mu)\) rescales the determinant by a nonzero constant. If \(p_0,\ldots,p_{n-1}\) are the resulting orthonormal vectors, its projection kernel is \(K(y,y')=\sum_{k=0}^{n-1}p_k(y)\overline{p_k(y')}\), and the ordered density relative to \(\mu^{\otimes n}\) is \(\det[K(y_i,y_j)]/n!\). This identity and its one- and two-coordinate marginals follow by expanding the two determinants and integrating orthonormal vectors; in particular the first and distinct ordered second correlation densities are \(K(y,y)\) and \(K(y,y)K(y',y')-|K(y,y')|^2\), respectively.

For every real Lipschitz function \(f\) on \(I\), the resulting exact variance identity is
\[
 \operatorname{Var}_{\mu,n}\!\left(\sum_{j=1}^n f(y_j)\right)
 =\frac12\int_{I^2}|f(y)-f(y')|^2|K(y,y')|^2
                   d\mu(y)d\mu(y').                         \tag{7a}
\]
To check the last equality directly, subtract the square of the first correlation integral from the expected square and use the projection identity \(\int_I|K(y,y')|^2d\mu(y')=K(y,y)\). This needs no uniform bound on the weight, the kernel, the count, or any inverse Gram matrix.

On the arc \(I\), \(|\zeta(y)-\zeta(y')|=2|\sin(\pi(y-y')/N)|\ge4|y-y'|/N\). Thus the right side of (7a) is at most \(N^2\operatorname{Lip}_I(f)^2\|[M_\zeta,P]\|_{\rm HS}^2/32\), where \(M_\zeta\) is multiplication by \(\zeta\). The Hilbert--Schmidt norm appears exactly because the commutator kernel is \((\zeta(y)-\zeta(y'))K(y,y')\). Relative to the projection subspace and its orthogonal complement the commutator has just two off-diagonal blocks, \((I-P)M_\zeta P\) and \(-P M_\zeta(I-P)\). The first has rank at most one, since multiplication takes every power except the highest to another power inside the subspace. The second is the adjoint, up to sign, of \((I-P)M_{\zeta^{-1}}P\), which also has rank at most one because only the lowest power can exit the subspace. For any fixed \(y_0\in I\), subtracting scalar multiplication by \(\zeta(y_0)\) in the first block and by \(\zeta(y_0)^{-1}\) in the latter gives, in each case, operator norm at most \(2\pi |I|/N\). Each is rank at most one, so this is also a Hilbert--Schmidt norm bound. Orthogonality of the block positions now yields
\[
 \|[M_\zeta,P]\|_{\rm HS}^2\le 2(2\pi|I|/N)^2,
 \qquad
 \boxed{\operatorname{Var}_{\mu,n}\!\left(\sum_j f(y_j)\right)
       \le (\pi^2|I|^2/4)\operatorname{Lip}_I(f)^2.}        \tag{7b}
\]
The count-uniform estimate holds for every positive weight (no density bound), including all the interpolated conditional exterior weights. At count zero the variance is zero.

Let two such conditional laws have the same count and a multiplicative single-particle density ratio \(\exp(2D(y))\), where \(D\) is real Lipschitz. Interpolate by \(\mu_t(dy)=e^{2tD(y)}\mu(dy)\), \(0\le t\le1\). The normalized ordered joint density \(q_t\) satisfies
\[
 \partial_t q_t=2\left(\sum_jD(y_j)-\mathbb E_t\sum_jD(y_j)\right)q_t.
\]
For every fixed finite count this follows by differentiation under the integral, because \(D\) is bounded on the finite interval (its additive constant is irrelevant). Apply (7b) at each \(t\) and integrate the density derivative in total variation, with TV defined as half of the L^1 distance. The ordered and unordered laws consequently satisfy
\[
 \operatorname{TV}_{\rm int}(q_0,q_1)
 \le\int_0^1\sqrt{\operatorname{Var}_t(\sum_jD(y_j))}\,dt
 \le (\pi |I|/2)\operatorname{Lip}_I D.                   \tag{7c}
\]
There is no count factor in this bound. This is a response estimate for actual conditional **reference** Gibbs kernels, not a determinantal assumption on the actual native root law.

For the path transport on \(G_\eta\), the exterior weights are positive on the whole interval closure and their ratio is precisely \(e^{2D_s(y)}\). Apply (7c), then (6) and (4). It follows that
\[
 \mathbb E_s[ {\bf1}_{G_\eta}\operatorname{TV}_{\rm int}]
       +\Pr(G_\eta^c)\le C_I(d/\eta+d+\eta).
\]
Choosing \(\eta=\sqrt d\) gives \(O_I(\sqrt d)\) for small d. The marked exterior and original Laplace contributions are still at most \(d\|\phi'\|_1\), as in §4, so (1) follows. This argument uses the exact beta=2 Vandermonde structure; the elementary one-third argument in §4 remains valid if that structure is unavailable but the equal-interior-count Gibbs density ratio is the same. In neither case is a finite actual conditional density claimed.

## 5. Genuine application to the actual coupling flow

TRACE-428 and its native antecedent kinetic estimates give a uniform bound on the normalized first absolute moment of the unfolded velocities \(v_j(u)=N\,d\theta_j(t_N(u))/du\), with phase \(\theta_j\) in turns, on every fixed critical parameter interval:
\[
 N^{-1}\sum_j |v_j(u)|\le C_{U_*}.
\]
This follows already from their uniform Gaussian velocity pressure over the full circle. Track the physical angle labels using their absolutely continuous local lifts, including possible isolated crossings. The total shortest unfolded matching displacement between two parameters is bounded by the traveled path lengths, hence
\[
 d\le\int_{\min(u,u')}^{\max(u,u')}
                  N^{-1}\sum_j|v_j(w)|\,dw
     \le C_{U_*}|u-u'|.
\]
The resulting (2) and the true coupling-average assertion follow from (1), with the actual fixed \(A_N,M_N\) and parameter. In particular the remaining bounded DLR test can be deaveraged uniformly on the critical scale: a proof that its signed true coupling average tends to zero as the averaging interval shrinks about the pin would transfer to that pin. Neither that averaged Gibbs identity nor the needed native discriminant bound has been obtained.

For clarity, a literal finite conditional Gibbs identity cannot be inferred merely by adding the true physical coupling parameter to the uniform origin. This has an additional native arithmetic reason (TRACE-1056). At every nonzero algebraic parameter \(t\) for \(U(t)=e^{itA_N}M_N\), the simple eigenphase velocities of distinct labels are different. Therefore the map from (coupling, common origin) to two fixed exterior unfolded coordinates has nonzero Jacobian at the algebraic pin; it admits no nonconstant local path preserving those two coordinates. More globally the same source's gap resultant
\(\prod_{a,b}(\zeta\lambda_a(t)-\lambda_b(t))\)
is an analytic function not identically zero for any \(\zeta\ne1\) (the actual imaginary-time scale witness). On a compact coupling interval, conditioning on two distinct exactly observed exterior coordinates modulo \(N\) forces \(t\) into the finite zero set for their prescribed gap. For each of these parameters the first exterior coordinate allows at most \(N\) common origins. Thus conditional on such a finite exact exterior window, even an arbitrary joint law of true coupling and origin has finite-support interior conditional law, singular against a genuine continuous Gibbs kernel on a positive-dimensional interior fiber. The support assertion follows by conditioning the Borel observation map on its actual fibers. This fixed-\(N\) arithmetic fact is consistent with (1)--(2): bounded integrated residuals can vanish weakly without exact finite conditional identities. No analogous assertion is assumed for an unphysical independent kick-phase torus or a continuous one-step Bloch twist not closing its characteristic.

**Boundary:** the new analytic cancellation controls transportation of the reference exterior log-potential and its bounded response. It does not show that the actual spectrum satisfies DLR at any parameter, and no implication of a Sine limit, full factorial convergence or the signed canonical value follows without a dynamical argument establishing the averaged Gibbs test and energy hypothesis. The unresolved step is a truly native equilibrium identity, not continuity of the full finite polynomial resampler under the physical critical flow.

## 6. Application to the actual corrected periodic-orbit determinant

TRACE-1128 proves an all-clock signed representation with the original first-corrected lift of TRACE-765. In its notation, \(Z_N(z)=D_{B_N}(z)e^{L_N(z)}\), where \(D_{B_N}=\det(I-zB_N)\), \(\|B_N-U_N\|=\epsilon_N=O(N^{-2})\), the zero-free analytic factor has \(N^{-1}|zL_N'(z)|=O(N^{-\delta})\) in a fixed disk \(R>1\), and the reflected arguments of all \(N\) outer-band zeros match the physical unfolded angles with maximum error \(O(1/\log N)\). Write \(\lambda_j(B_N)=\rho_j e(x_j/N)\), so \(|\rho_j-1|\le\epsilon_N\). Treat \(Y_N=(x_j)\) as a counting configuration, reflecting the reciprocal-zero arguments as prescribed there. By (1),
\[
 R_{I,\phi,N}(U_N)=R_{I,\phi,N}(Y_N)+O_{I,\phi}((\log N)^{-1/2}). \tag{8}
\]
This transfers the full finite circular-resampling residual, not merely a fixed-cutoff local test.

There is also a direct corrected primitive-orbit kernel, whose weights use a convergent Abel sum. Choose \(a_N\downarrow0\) with \(Na_N\to\infty\), put \(r=e^{-a_N/N}\), \(z=r e(-(s+y)/N)\). At origin \(s\) let \(J_s\) be the labels of \(Y_N\) inside \(I\). Replace the exterior circular factor for a candidate particle \(y\in I\) by
\[
 {\cal P}_{s,N}(y)=
 \left|\frac{Z_N(z)}
 {\prod_{j\in J_s}(1-z\lambda_j(B_N))}\right|^2 .           \tag{9}
\]
The inside factorial Vandermonde is still the usual squared circular one on the replacement positions; (9) changes only the exterior single-particle potential. All denominator factors are nonzero since \(r(1+\epsilon_N)<1\) eventually. The numerator is computed from its signed, ordinarily convergent orbit series, by TRACE-1128 (1) and the analytic identity (2). This uses the actual orbit coefficients, not absolute orbit convergence near the unit circle.

The reference (9) gives an asymptotically identical bounded resampler to the angular \(Y_N\) one, without an energy cap. Indeed each exterior factor satisfies exactly
\[
 |1-r\rho_j e((x_j-s-y)/N)|^2
   =r\rho_j |1-e((x_j-s-y)/N)|^2+(1-r\rho_j)^2 .
\]
The product of \(r\rho_j\) is independent of \(y\), hence irrelevant after normalization. On the good origins where no angular point is within \(\eta\) of either boundary of \(I\), the remaining logarithmic exterior ratio is nonnegative and its supremum over \(y\in I\) at most
\[
 C(a_N+N\epsilon_N)^2
    \sum_{j\notin J_s}\operatorname{dist}_N(x_j-s,I)^{-2}.
\]
The bad origins have probability at most \(4\eta\) by intensity, and the good-set expectation of this upper bound is at most \(C(a_N+N\epsilon_N)^2/\eta\) by the same reciprocal-square integral as §3. The zero-free factor gives a logarithmic variation \(O_I(N^{-\delta})\) across \(I\) by the derivative bound on \(L_N\). Its value at one reference point is again a harmless constant. Put \(a_* = a_N+N\epsilon_N\). Split the oscillation into the radial and zero-free parts and use \(\min(1,x+y)\le\min(1,x)+\min(1,y)\). By Cauchy--Schwarz exactly as in §4 for the radial part, and the deterministic derivative bound times mean count \(|I|\) for the zero-free part, the expected TV discrepancy on the good origins is at most \(C_I(a_* /\sqrt{\eta}+N^{-\delta})\). Choose \(\eta=a_*^{2/3}\) to give total expected error \(O_I(a_*^{2/3}+N^{-\delta})\), accounting also for the excluded origins. The same radial exponent follows directly from (7c): differentiating each radial correction log(1+c/h(y)^2), where c=(1-rρ_j)^2/(rρ_j) and h(y)=2sin(π(y+s-x_j)/N), bounds its derivative by C a_*^2/dist_N(x_j-s,I)^3 on the good origins. The expected sum of these derivative bounds is O_I(a_*^2/η²), because the unit-intensity circular distance integral of t^{-3} outside the collar is O(η^{-2}). The analytic zero-free factor has Lipschitz seminorm O_I(N^{-δ}) already. Thus (7c) plus the excluded-origin probability O(η) and η=a_*^{2/3} recovers O_I(a_*^{2/3}+N^{-δ}) without any count argument. Equivalently a looser one-third rate \(O_I(b_N^{1/3})\) holds for \(b_N=a_*^2+N^{-\delta}\). Thus (8) holds also for the full orbit reference kernel with an additional \(o(1)\). Formula (9) is a direct, deterministic orbit-series reference Gibbs kernel in the actual corrected zero configuration.

**Higher correction boundary (#508).** At inspection PR #508 (head 79490327f8314b3eb9a7bea78bb1030dbd0504b2) is open and unmerged. Its TRACE-1539 higher real lift and degree-five identity are conditional on their independent verification; they are not presumed part of main. If these inputs pass, the original zero-fibre TRACE-765 §F Riesz proof extends from degree-three to degree-five: with \(A_5(\zeta)=\sum_{j=0}^5\zeta^j E_j\), its exact vacuum coefficients of \(C A_5(\zeta)^m J\) through degree five vanish except the physical \(U_N^m\) at degree zero. The same resolvent coefficient argument on the fixed \(|w|=1/2,2\) contours, with real remainder \(O(\epsilon^6)\), gives \(C\Pi J=I+O(\epsilon^6)\), \(CE^\sharp\Pi J=U+O(\epsilon^6)\), hence the conditioned outer matrix satisfies \(B^\sharp-U=O(N^{-3})\). The source's fixed radius inclusion and real contraction margin justify the corresponding rank-N and inner trace estimates. The bounded order-four feedback accumulates at most \(e^{Cm/N^2}\); multiplying the absolute half-density mass by the vertical determinant omission \(O(.2^m)\) still decays geometrically in \(m\) with rate strictly below one at sufficiently large \(N\). Thus the original TRACE-1128 analytic zero-free factor and matching proof extend conditionally, giving a matching error \(O(1/(N\log N))\) in unfolded units. The new residual transport then has the faster \(O((N\log N)^{-1/2})\) term. No higher-jet or #508 hypothesis has been added to the unconditional first-corrected result.

## 7. Genuine primitive-orbit purification of the local Gibbs weight

The local resampler (9) can discard all repetitions and the stable denominator tail of each primitive amplitude, retaining only the leading corrected once-primitive half-density coefficients. This reduces the actual nonlinear reference density to an explicit class of genuine geometric primitive orbits, not just a comparison of spectral zeros.

Use TRACE-1134 §1 Eq. (1): for a primitive orbit \(O\) of least period \(d\), expanding multiplier \(\Lambda_O\ge5^d\) and actual corrected unit phase \(\zeta_O\), its contribution at \(m=kd\) is
\[
 b_m(O)=d\,\frac{\Lambda_O^{-k/2}}{1-\Lambda_O^{-k}}\,\zeta_O^k .
\]
The phase and feedback are cyclic products on the unique lifted orbit, so this is a genuine iteration identity. Let
\[
 b_m^{\rm lead}(O)=m\Lambda_O^{-1/2}\zeta_O
        \quad\text{for }d_O=m,\qquad
 p^{\rm lead}_m=\sum_{O:d_O=m}b_m^{\rm lead}(O).
\]
The exact inverse-determinant periodic mass \(S_d=\sum_{F^d x=x}|\det(I-DF^d(x))|^{-1}=1+O(\theta^d)\) from TRACE-1134 (2) (and TRACE-1496) gives \(\sum_{O:d_O=d}d\Lambda_O^{-1}\le C\) at every \(d\). There are at most \(C\lambda^d/d\) primitive orbits of least period \(d\), \(\lambda=3+2\sqrt2\).

For repetitions \(k\ge3\), the total over all \(d,k\) of absolute amplitude bounds is finite: the geometric factor is \(\lambda/5^{3/2}<1\), and summing the additional \(5^{-(k-3)d/2}\) is harmless. The stable denominator tail \(b_m(O)-b_m^{\rm lead}(O)\) for \(d_O=m\) has the same absolute summability, since it is at most \(C m\Lambda_O^{-3/2}\). For \(k=2\), the absolute sum at each \(m=2d\) is at most \(C\) by the mass bound. More is true for the original first correction: TRACE-1496 Eq. translated-root-action-moments at charge 2 supplies \(CN e^{-cd}\) for the full inverse determinant action sum with the true doubled corrected phase. Replacing the inverse determinant at period \(d\), \(\Lambda_O^{-1}(1-\Lambda_O^{-1})^{-2}\), by the required double-turn amplitude \(\Lambda_O^{-1}(1-\Lambda_O^{-2})^{-1}\) costs \(O(5^{-d})\) in total. Removing imprimitive period-\(d\) roots costs exponentially little too: at most \(C d\lambda^{d/2}\) such roots with weight \(O(5^{-d})\). Thus the signed double-turn coefficient is at most \(\min(C,CN e^{-cd}+Ce^{-c'd})\), and its absolute sum over all \(d\) is \(O(\log N)\). We have proved for the original corrected coefficients, uniformly in \(N\),
\[
 \sum_{m\ge1}|p_N(m)-p^{\rm lead}_m|=O(\log N).
\]
In the unfolded log-density difference between any two \(y,y_0\in I\), the factor \(1/m\) in the secular exponent cancels the Fourier phase derivative \(O_I(m/N)\). Removing the above difference consequently costs \(O_I(\log N/N)\) uniformly in origin, replacement coordinate and all radii \(r\le1\) where the orbit series itself converges. The constants independent of \(y\) cancel in the normalized conditional density.

For the conditional higher feedback, the corresponding amplitudes may acquire an extra factor of modulus at most \(e^{Cm/N^2}\). The original charge-2 dephasing estimate does not by itself establish the same uniform signed double-turn bound for those new amplitudes. Use instead the unconditional-in-form absolute estimate \(|p^\sharp_N(m)-p^{\sharp,\rm lead}_m|\le Ce^{Cm/N^2}\). With \(a_N N\to\infty\), the derivative of their difference log series, in uniform-origin \(L^2\), is at most
\[
 \frac C N \left(\sum_{m\ge1}e^{-2a_N m/N+2Cm/N^2}\right)^{1/2}
          =O((Na_N)^{-1/2}) .
\]
Parseval here uses no spectral count bound. The supremum of its local log variation about \(y_0\) is bounded by the integrated absolute derivative over \(I\), hence is \(o(1)\) in uniform-origin mean. The same Cauchy--Schwarz and density-ratio argument applies, with expected error \(O_I((Na_N)^{-1/4})\); the original unconditional version has the sharper uniform log variation and can be averaged directly at rate \(O_I(\log N/N)\) using the mean count.

One can also discard the entire native pressure prefix \(q=\lfloor(1/P+a)\log N\rfloor\) from this local reference log weight, with the constants in TRACE-651. Indeed \(\sum_{m\le q}|p_N(m)|/N=o(1)\): split at a sufficiently small \(J=c_1\log N\), bound the early orbit weights by the absolute \(C\kappa^m\) of TRACE-1128 and for \(J<m\le q\) use the signed comparison to \(B_N^m\), trace telescope to \(U_N^m\) and the raw trace power saving TRACE-651 (L1), plus the summable \(\beta^m\) tail. The repeat/denominator removal does not change this conclusion. The local log variation of the deleted prefix is at most \(C_I N^{-1}\sum_{m\le q}|p^{\rm lead}_m|=o(1)\), uniformly. This also applies conditionally to the improved outer-band approximation of §6.

As a result, (9) can be replaced, in the bounded integrated residual, by the following direct primitive-only kernel:
\[
 \frac{\exp\!\left[-2\operatorname{Re}\sum_{m>q}
                (r e(-(s+y)/N))^m p^{\rm lead}_m/m\right]}
      {\prod_{j\in J_s}|1-r e(-(s+y)/N)\lambda_j(B_N)|^2}.
                                                               \tag{10}
\]
The numerator series converges ordinarily: subtract the bounded repeated sector from the signed convergent corrected coefficient series and use the exact all-clock band trace bound. For the conditional higher lift use its corresponding \(e^{Cm/N^2}\) correction and \(a_N N\to\infty\) again. The local resampler is normalized with the same true finite circular interior Vandermonde. This is a new bounded-resampler reduction past TRACE-1128's ordinary window count formula: it explicitly removes from the Gibbs reference log potential every orbit repetition, every subordinate stable denominator term, and all short pressure-prefix clocks.

## 8. Exact primitive factorial product in the remaining reference kernel

There is a useful exact same-orbit analysis of the nonlinear kernel (10), exploiting TRACE-1134 rather than treating primitive phases as independent. Fix a count cutoff \(n\le K\), replacement tuple \(\mathbf y\in I^n\), and reference point \(y_0\in I\). Put
\[
 A_m(\mathbf y)=\frac{r^m}{m}
   \left(\sum_{i=1}^n e(-m y_i/N)-n e(-m y_0/N)\right),\qquad (m>q).
\]
The sum of local primitive logarithmic differences in the squared numerator of (10) is \(\sum_O v_O(\mathbf y,s)\), where
\[
 v_O=-2\operatorname{Re}\left[
 A_{d_O}(\mathbf y)e(-d_O s/N)b^{\rm lead}_{d_O}(O)\right]
\]
for primitive periods \(d_O>q\) and zero otherwise. Here \(A_m=O_K(N^{-1}r^m)\) uniformly (and also \(O_K(m^{-1}r^m)\)). As in TRACE-1134, the signed linear sum converges in increasing primitive period, \(\max_O|v_O|\le C_K/N\), and \(\sum_O |v_O|^3=O_K(N^{-3})\) by the positive inverse determinant periodic mass and \(5^{-d/2}\) summability. The quadratic sum is finite at fixed radius. The equal opposite-sign leading primitive contraction is \(m+O(m\theta_1^m)\), by that same positive mass after deleting imprimitive periods and the stable denominator. Its wrong-sign squared contraction is at most \(C m\min(1,N\rho^m)\) for fixed \(\rho<1\), by the same exact charge-2 input just used. Different leading primitive periods involve no common orbit. Expanding \(v_O^2\) therefore gives
\[
 \sum_O v_O^2=2\sum_{m\ge1} m|A_m(\mathbf y)|^2
       +O_K((\log N)^2/N^2),                             \tag{11}
\]
where on the right \(A_m\) has its defining expression for all \(m\), including the omitted prefix: its short contribution is \(O_K(q^2/N^2)\). The error bound is uniform in \(s,\mathbf y\) and in allowed radii. For the conditional higher lift, the extra relative quadratic coefficient error is \(O(m/N^2)e^{Cm/N^2}\) in each of the mass or charge-2 sums. With \(|A_m|\le C_K\min(N^{-1},m^{-1})r^m\), its total contribution is at most \(C_K(1/N+1/(Na_N))=o(1)\), splitting at \(m=N\). Cubic estimates remain valid there by the exponential gap in the primitive cube mass.

Since every \(v_O\) is real and uniformly small, expansion of \(\log(1+v_O)\) and the normally convergent regularized product give the relative identity
\[
 \exp\left(\sum_O v_O\right)=
 \left(\prod_O(1+v_O)\right)
 \exp\left(\sum_{m\ge1}m|A_m(\mathbf y)|^2+o(1)\right),     \tag{12}
\]
uniformly for \(n\le K\), with the product ordered by increasing primitive period as in TRACE-1134. The \(o(1)\) is deterministic and uniform, so it perturbs normalized Gibbs densities by \(o(1)\) in TV even though their individual unnormalized products may be large or small. This is why the relative, rather than absolute, factorial product expansion is suited to bounded resampling.

The entire evaluated same-orbit multiplier on the right of (12) is explicit. Write \(t=r^2\). Expanding the charge vector with \(+1\) at every \(y_i\) and \(-n\) at \(y_0\), and using \(\sum_{m\ge1} t^m\cos(2\pi m u/N)/m=-\log|1-t e(u/N)|\), gives
\[
 \exp\!\left(\sum_m m|A_m|^2\right)=
 (1-t)^{-n-n^2}\,
 \prod_{i<j}|1-t e((y_i-y_j)/N)|^{-2}
 \prod_i|1-t e((y_i-y_0)/N)|^{2n}.                      \tag{13}
\]
Thus in the actual reference density the explicit same-orbit factor converts the circular Vandermonde to
\(\prod_{i<j}|1-e((y_i-y_j)/N)|^2/|1-r^2e((y_i-y_j)/N)|^2\),
along with the reference-point powers and an overall constant. Keep these exact finite factors near collisions; there is no assertion of uniformly approximating the ratio at a coincident argument. The divided-out actual inside zero factors in (10) must also be retained. Equations (10)--(13) account for all same-primitive-orbit contractions in this bounded local determinant resampler before integrating over replacement points; what still has to be proved is the actual signed identity involving **fully distinct** primitive product ratios and the local zero environment. TRACE-1134's renormalized all-distinct limit at a different logarithmic fluctuation scale is not this conditional identity.

**Conclusion of the actual route so far:** unconditional full-circle resampling stability in mean displacement, transfer to genuine corrected orbit zeros, primitive-only local potential, and explicit nonperturbative evaluation of its same-orbit multiplier. None of these replaces the missing coherent all-distinct orbit contribution, and no finite primitive equality or Wick multiplier is used as a substitute for the Gibbs invariance of the actual root law.

## 9. Independent finite controls

Synthetic checks, not a native spectral calculation: a positive atomic cotangent transform on \(N=41\) with 17 arbitrary positive masses and 100000 equally spaced origins agreed with its exact Cauchy law to \(3.1\cdot10^{-5}\) absolute tail-probability error across thresholds .3, 1, 2 and 5. For path measures two labels were displaced by \(5\) and \(-2.5\) unfolded units, others fixed, so the *maximum* displacement was deliberately not small. On \(N=41,123,369\) nearly clock arrays the mean displacement decreased as \(7.5/N\). Direct Gauss integration of the path cotangent identity in (5) against differences of exterior log products gave maximum errors \(3.6\cdot10^{-15},2.5\cdot10^{-15},4.0\cdot10^{-14}\), respectively. On the selected fixed-buffer origins the directly computed mean interior TV errors were .02304, .00846, .00291. A synthetic bounded repeated Fourier series gave exact numerical agreement of its unfolded derivative mean square with the Parseval sum (.7596433713608298 on both sides). These guards test signs, scales and finite reference-kernel normalization, not native asymptotic Gibbs behavior.

An additional numerical control of the stronger endpoint-only estimate used nearly clock configurations of sizes 41, 123, 369, 1107, with the first quarter of the labels concentrated in a width-10^{-4} cluster, two displacements of +5 and -2.5, 9000 common origins and a 129-point grid in the test interval of length 1.7. For eta=d^{1/3}, the ratios of the measured good-origin mean exterior oscillation to d/eta were .0341, .1355, .1539, .1517; the excluded-origin proportions .9716, .8218, .6576, .5173 respected (4). The sampled mean counts were 1.7000, 1.6987, 1.6953, 1.7054 despite the cluster. These are numerical scale controls, not proofs of uniform bounds.
