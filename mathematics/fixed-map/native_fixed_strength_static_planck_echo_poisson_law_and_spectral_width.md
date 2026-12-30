# A fixed-strength quenched spectral law for the full native map: Poisson cross-overlap, not independent refreshed noise

**Result.** Keep the actual fixed kicked map \(U=U_N\), actual Gaussian coherent frame, and the real trace-free smooth Planck field \(H=H_N=\sum_x z_xE_x\) with covariance \(C(x,y)=|\langle g_x,g_y\rangle|^2-1/N\). Put \(V(s)=e^{isH}U\), for real \(s\) that need **not** go to zero. The *same single draw* \(H\) is used at every date and at all strengths. For eigenphases and orthonormal eigenvectors \((\theta_j(s),\phi_j(s))\) define the normalized positive overlap-weighted cross-spectrum
\[
 \eta_{s,t}={1\over N}\sum_{j,k}
       |\langle\phi_j(s),\phi_k(t)\rangle|^2\,
       \delta_{\theta_j(s)-\theta_k(t)} .
\]
This is a probability on the radian circle, independent of eigenbasis choices at multiplicities. It compares all eigenstates of the *full unpinched* perturbed matrices; there is no intermediate measurement, artificial block restriction, angular clock translation or independent noise between steps.

There is an explicitly determined real entire-on-complexification characteristic function \(c(u)\), \(c(0)=1,\ |c(u)|<1\) for every nonzero real \(u\). For every fixed \(s\ne t\), at the original fixed physical coupling and all large odd levels,
\[
 \eta_{s,t}\ \Longrightarrow\
 {1-c(s-t)^2\over 1-2c(s-t)\cos\theta+c(s-t)^2}\,{d\theta\over2\pi} .       \tag{1}
\]
Convergence is in probability for the quenched measures; on the \(41\)-power tower it is almost sure under *any* coupling of the Gaussian fields across dimensions. At \(s=t\) the exact measure is \(\delta_0\). Fixed deterministic finite time-dependent strengths in the two echoes have a stronger product law below. This is a global-angle, overlap-weighted two-spectrum law, **not** an unweighted point-process law for any single frozen spectrum.

For any bounded real sequence \(t_N\) and any \(0\ne h_N\to0\), a true simultaneous tangent readout also holds:
\[
 h_N^{-2}|1-e^{i\theta}|^2\,\eta_{t_N+h_N,t_N}
                  \ \Longrightarrow\ \tfrac12\,{d\theta\over2\pi}            \tag{2}
\]
in probability. In particular for every fixed arc \(I\) separated from zero, its actual outgoing overlap weight divided by \(h_N^2\) converges to \(\tfrac12\int_I|1-e^{i\theta}|^{-2}d\theta/(2\pi)\). This result does not divide a noneffective error in (1) by \(h_N^2\): the exact divided-difference matrix identity in §4 is necessary. For the physical microscopic perturbation \(h_N=\sqrt{\lambda/N}\) this describes an order \(1/N\) total mass at truly macroscopic angular separations. It does not interpret such tails as an order-one fraction of shifted eigenvalues.

## 1. The single truly quantized Gaussian field; a uniform spectral counting bound

Use the precise covariance and periodized Gaussian proved in 0dbb27fc: in trace-orthonormal Weyls \(W_d/\sqrt N\) the covariance of \(H\) has weights \(q_d=|\langle g,W_dg\rangle|^4\) for \(d\ne0,\ q_0=0\). Uniformly over centered nonzero representatives, \(q_d=e^{-2\pi|d|^2/N}+O(e^{-cN})\), \(0\le q_d\le1\); \(\sum_\alpha B_\alpha^2=\sigma_N^2 I,\ \sigma_N^2=N^{-1}\sum q_d\to1/2\), for the real Hermitian Gaussian directions \(B_\alpha\). Weyl conjugation preserves the law, so \({\bf E} f(H)\) is scalar whenever integrable. Write \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). Repeated finite Gaussian integration by parts on the trace powers gives \({\bf E}\operatorname{tr}_N H^{2p}\le (2p-1)!!\,\sigma_N^{2p}\), as established in 0e062f5b §3. These uniform sub-Gaussian moments determine a limiting probability measure once the moments converge.

For a pairing \(\pi\) of \(2p\) positions orient each chord from its first to its second appearance and number by first appearance. Let \(D_\pi\) be the real skew matrix whose upper triangular entry is 1 if those two chords strictly cross and 0 otherwise. One obtains
\[
 m_{2p}:=\lim{\bf E}\operatorname{tr}_N H^{2p}
       =2^{-p}\!\!\sum_{\pi\in{\cal P}_2(2p)}{1\over\det(I+D_\pi/2)},
 \qquad m_{2p+1}=0,\quad
 c(u)=\sum_{p\ge0}{(-1)^p m_{2p}u^{2p}\over(2p)!}.                        \tag{3}
\]
Indeed express \(H=N^{-1/2}\sum_d\gamma_dW_d\) in symmetric representatives with \(W_{-d}=W_d^*\). Then \({\bf E}\gamma_d\gamma_e=q_d{\bf1}_{e=-d}\) by (1) of 0dbb27fc and Hermitian reality. In each Wick pairing every chord assigns displacement \(d\) at its opening and \(-d\) at closing. Commuting the closing operator to its partner cancels nested and disjoint chords while leaving one Weyl symplectic commutation phase for each strict crossing, with the same sign in order of openings (reversing Weyl convention flips them all harmlessly). The normalized trace of the final identity is one. The \(p\) sums of \(q_d/N\) converge as ordinary Riemann sums over \(d/\sqrt N\) to \(e^{-2\pi|x|^2}d^2x\), of mass \(1/2\); missing zero costs \(O(1/N)\) at each fixed \(p\), Gaussian tails justify the oscillatory integrand. After normalization the two coordinate vectors \(X,Y\in\mathbb R^p\) are independent centered normals with covariance \(I/(4\pi)\). The expectation of \(\exp(2\pi i X^TD_\pi Y)\) is \(\det(I+D_\pi D_\pi^T/4)^{-1/2}=\det(I+D_\pi/2)^{-1}\), by two ordinary Gaussian integrations and skew symmetry. This proves (3). In particular \(m_2=1/2,\ m_4=7/10\): the single actual field is not a scalar Gaussian or semicircular replacement. The uniform moment bound justifies the entire series, tightness, and a unique limiting mean spectral law \(\rho\) with characteristic function \(c\).

This law has no atoms. In fact for the actual unnormalized Gaussian matrix, all sufficiently large odd \(N\) and every real interval \(I\),
\[
        {\bf E}\,[\operatorname{tr}_N{\bf1}_I(H)]^2\le C|I| .               \tag{4}
\]
Here the expectation is of the *square of the rank fraction*. For every fixed projector \(P\) of rank \(r\ge2\), 0e062f5b (2), its self-contained thermal inequality independent of the Liu input, gives \(\sum_\alpha\|P B_\alpha P\|_{\rm HS}^2\ge cr^2/N\), even after scalar removal within \(P\). At \(r=1\) the full compression instead uses the pure-state variance floor of ecaddfeff, \(\sum_\alpha|\langle\phi,B_\alpha\phi\rangle|^2\ge c/N\). These deterministic bounds hold also at the realized spectral projection of \(H\). Take a smooth increasing bounded real \(g\) with \(g'=1\) on \(I\), \(0\le g'\le1\), supported derivative in an arbitrarily small enlargement, \(\|g\|_\infty\le |I|+\epsilon\). In an eigenbasis of \(H\), finite Gaussian integration by parts and matrix differentiation give
\[
 {\bf E}\operatorname{Tr}H g(H)=
  {\bf E}\sum_{\alpha,j,k}|(B_\alpha)_{jk}|^2\,g^{[1]}(\lambda_j,\lambda_k).
\]
Here the scalar divided difference equals \(g'\) on the diagonal, including ties. The derivative formula follows by differentiating powers and approximating \(g,g'\) on compact intervals (or Fourier functional calculus for its compactly supported smooth derivative); the divided differences are bounded, so Gaussian integration is legitimate. Every term is nonnegative, and every pair in \(I\) has divided difference one. The right side dominates \(c{\bf E}[\operatorname{rank}{\bf1}_I(H)]^2/N\), where the expectation means the mean squared rank. The left side is at most \((|I|+\epsilon){\bf E}\operatorname{Tr}|H|\le CN(|I|+\epsilon)\). Let \(\epsilon\downarrow0\). Thus \(\rho(I)\le C\sqrt{|I|}\) by a slightly enlarged interval and weak convergence. For \(u\ne0\), \(|c(u)|=1\) would confine the measure to one countable phase lattice, contradicting non-atomicity. This is not a claim of a bounded density, level repulsion of consecutive random-potential eigenvalues, or a full density-of-states formula for other physical models. Work on Gaussian-broadened planar Landau levels and their moment diagrams is legitimate prior context (e.g. [arXiv:cond-mat/9508146](https://arxiv.org/abs/cond-mat/9508146)); neither its physical identification nor its DOS approximation is used.

## 2. Why the same frozen random field separates at distinct physical dates

Put \(H_j=U^jHU^{-j}\) at each fixed integer date. For any fixed noncommutative word of powers at a finite list of dates, compare its **expected normalized trace** with the word in which independent copies of the Gabor field are assigned to different dates, but *every repetition of the same date uses the same copy*. The difference tends to zero as \(N\to\infty\). This only concerns this trace comparison; it does not assert independent matrix entries, freeness, or operator-norm independence.

To prove it expand the finite word into its \(p\) linear occurrences, each with a genuine frame label \(x_i\in\Gamma_N=(N^{-1}\mathbb Z/\mathbb Z)^2\), and apply Wick to the real \(z_x\). If \(p\) is odd both means vanish. Pairings entirely within equal dates agree identically in the two models. We bound every pairing containing an edge \((i,k)\) with \(j_i\ne j_k\). The trace amplitude in absolute value is
\[
 N^{-p-1}\prod_{i=1}^{p}
  |\langle g_{x_i},U^{j_{i+1}-j_i}g_{x_{i+1}}\rangle|,\qquad
 (j_{p+1},x_{p+1})=(j_1,x_1).
\]
The remaining scalar factor is the product of true covariances \(C(x_i,x_k)\). These have uniformly bounded absolute values and for the selected edge
\(|C(x,y)|\le |\langle g_x,g_y\rangle|^2+1/N\).

We spell out the uniform summability needed for this normalized trace. For any fixed elapsed date \(a\), FM013 §§3--4, equations (6),(7), give for *arbitrary two centers*
\[
 |\langle g_y,U^a g_x\rangle|
 \le C_a\exp[-c_a N\,\mathrm{dist}(y,F^a x)^2]+C_a N^{-3},                \tag{5}
\]
with a harmless decrease of \(c_a\) for torus images. The finite-order polynomial-Gaussian packet has center \(F^a x\), uniformly bounded fixed-degree Schwartz coefficients and widths, and the *norm* residual is \(O_a(N^{-3})\). Pairing with \(g_y\), not necessarily the original center, uses the same Poisson overlap and norm bound. At zero date (5) is direct; negative dates follow by adjoints and the bi-Lipschitz fixed inverse map. The \(N^{-1}\)-weighted absolute row or column sum is \(O_a(1)\), since a radius \(O(N^{-1/2})\) disk has \(O(N)\) labels and the residual costs \(O(N^{-2})\) per row. Outside a radius \(\delta_N=N^{-1/2+1/16}\) tube that row or column sum is \(O_a(N^{-2})+O_a(e^{-c N^{1/8}/2})\). Every individual overlap is at most one.

Dropping any one cyclic kernel of modulus at most one leaves a chain: assign the first point weight \(N^{-2}\), the other \(p-1\) independent sums weight \(N^{-1}\) each. Its total absolute mass is \(O_{\mathrm{word}}(1)\). Hence the \(1/N\) piece of the selected covariance is negligible. For the remaining product we may restrict all cyclic graph increments to their \(\delta_N\)-tubes with total error \(o(1)\): for a bad specified edge drop a *different* edge and apply its tail row bound on the chain. For \(p=2\) these are two separate cyclic kernels; a cross-date pairing needs \(p\ge2\). We may also assume the selected two labels are within \(\delta_N\), since their Gaussian overlap is exponentially small otherwise. The chained graph constraints then give
\(\mathrm{dist}(x_i,F^{j_k-j_i}x_i)\le C_{\mathrm{word}}\delta_N\), reversing the integer difference if the convention for ordering the chain is reversed. The classical iterate at this nonzero fixed date has only finitely many fixed points, all nondegenerate by the actual hyperbolicity of FM001/FM013. Compactness away from the zeros and the inverse function theorem near them place all permitted base points in finitely many \(O(\delta_N)\) disks. The uniform-grid fraction is \(O_{\mathrm{word}}((\delta_N+N^{-1})^2)=o(1)\). Start the dropped-edge chain at that restricted base to obtain \(o(1)\) total absolute contribution. All counts here are at **fixed word length and elapsed dates**; this step makes no Heisenberg-time path assertion.

## 3. Fixed-strength nested echo and its true probability limit

For any finite fixed schedules of real strengths \(s_0,\dots,s_{m-1}\), \(t_0,\dots,t_{m-1}\), consider the interaction-picture echo trace
\[
 \operatorname{tr}_N\!\left[
    \prod_{j=0}^{m-1}e^{is_j H_j}
    \prod_{j=m-1}^{0}e^{-it_jH_j}\right].
\]
The order of each displayed product is left to right in its displayed indices. Its mean converges to \(\prod_{j=0}^{m-1}c(s_j-t_j)\), uniformly on compact sets of schedules of this fixed length. To see the polynomial comparison of §2 applies also to exponentials, Taylor approximate any factor through degree \(L\). The pointwise unitary remainder is bounded in absolute value on each eigenvalue \(x\) by \(|s x|^{L+1}/(L+1)!\). Its expected normalized Schatten \(p\)-moment to the \(1/p\) power is at most \((C_{p,s}/\sqrt{L+1})^{L+1}\) using the preceding Gaussian moments (bound a non-even moment by the next even one). The polynomial approximants themselves have bounded normalized Schatten \(p\)-moments for fixed \(p,s\). Noncommutative trace Hölder, ordinary probabilistic Hölder and finite telescoping therefore make the error tend uniformly to zero as \(L\to\infty\) after the dimension limit. The same proof allows any fixed polynomial factor such as \(H_j\). With independent fields at distinct dates, the central adjacent factors combine exactly to \(e^{i(s_{m-1}-t_{m-1})H_{m-1}}\); integrating this date gives the scalar \({\bf E}\operatorname{tr}_N e^{i(s_{m-1}-t_{m-1})H}\). Peel one date at a time. This is a proved annealed trace replacement, not a change of the actual dynamics.

The true echo trace concentrates in mean square around its mean. As a function of the underlying independent real Gaussian vector, each real or imaginary component is Lipschitz with constant at most \((\sum|s_j|+\sum|t_j|)/\sqrt N\): Duhamel in the trace, unitarity, normalized trace Cauchy and \(\|\Delta H\|_{\rm HS}\le\|\Delta\xi\|_2\) by the true covariance norm \(\max q_d\le1\). Gaussian Poincaré bounds variance by the squared constant; one direct proof differentiates \({\bf E}f(X)f(rX+\sqrt{1-r^2}Y)\) from \(r=0\) to 1 with independent ordinary Gaussians and integrates by parts to bound the derivative by \({\bf E}\|\nabla f\|^2\). Thus convergence also holds almost surely on \(N=41^n\) by summability; the arrays may be coupled arbitrarily across dimensions.

For constant schedules \(\widehat\eta_{s,t}(m)=\operatorname{tr}_N[V(s)^m V(t)^{-m}]\) is precisely this echo for positive integer \(m\); negative moments are conjugates, and the zeroth moment is one exactly. The limiting Fourier coefficients are \(c(s-t)^{|m|}\). The geometric series gives (1) since \(c\) is real and strictly inside the disk for nonzero difference. Trigonometric approximation identifies probability measures on the compact circle. In particular this true cross-spectrum depends in the limit only on the *difference* of fixed strengths, even though its underlying frozen operator is not refreshed and its matrices need not commute.

## 4. Infinitesimal separation about even a fixed nonlinearly perturbed baseline

Let \(t=t_N,\ h=h_N,\ D_h=(e^{ihH}-I)/(ih)\). Since \(V(t+h)=e^{ihH}V(t)\), the \(m\)-th Fourier coefficient of the *positive* measure on the left of (2) is exactly
\[
     \operatorname{tr}_N\{D_h^* V(t+h)^m D_h V(t)^{-m}\}.                 \tag{6}
\]
For example apply \(V(t+h)-e^{i\theta_j(t)}\) to each original state of \(V(t)\); the result equals \(ih e^{i\theta_j(t)} D_h\phi_j(t)\). This proves the chord-square normalization and removes cancellation even for arbitrarily tiny \(h\). For fixed \(m\) the difference from \(\operatorname{tr}_N[H V(t)^m H V(t)^{-m}]\) tends to zero in \(L^1\). Indeed normalized Schatten norms obey \(\|D_h-H\|_2\le |h|\|H\|_4^2/2,\ \|D_h\|_p\le\|H\|_p\); the baseline power difference is at most \(|m h|\|H\|_2\) in normalized Hilbert--Schmidt norm. Bound the other two factors by their normalized Schatten four norms and use the fixed Gaussian moments of §1.

For \(m>0\) the new trace, written in the interaction picture, is a single word with \(H_0\) at the left, \(H_m=U^mHU^{-m}\) in the center and the two reversed lists of \(\exp(\pm it H_j)\) for \(0\le j<m\). In the independent-date comparison the *only* factor at date \(m\) is linear and centered, so its mean is zero, uniformly in bounded \(t_N\) by the preceding fixed-word Taylor argument. For \(m=0\) the mean is \(\operatorname{tr}_N {\bf E}H^2=\sigma_N^2\to1/2\).

These traces with \(H\)-insertions still concentrate for bounded \(t,m\). For completeness differentiate the normalized trace against a Gaussian direction of Euclidean length one, whose induced matrix \(B\) has \(\|B\|_{\rm HS}\le1\). A derivative hitting a polynomial \(H\) factor costs at most \(N^{-1/2}\|H\|_{2,\mathrm{norm}}\); a derivative hitting any unitary exponential is an integral with one conjugated \(B\), and costs at most \(C_{m,t}N^{-1/2}\|H\|_{4,\mathrm{norm}}^2\), by trace Cauchy and Schatten Hölder on the remaining unitary-interleaved factors. The squared bounds have bounded expectation by §1, so Gaussian Poincaré gives \(C_{m,t}/N\) variance. Negative coefficients are conjugates. Since the measures are nonnegative with convergent total mass, trigonometric approximation now proves (2). For an arc away from zero its indicator divided by the chord square is bounded, with discontinuity set of limiting measure zero. Neither (1) nor (2) gives the microscopic width or profile of the unweighted near-diagonal core in a simultaneous \(h_N\to0\) limit, and neither claims the literal unperturbed BGS limit.

**Direct sources.** TRACE556/FM013 §§3--4 and FM001 for true normalized Gaussian frame, fixed-time two-center propagation and nondegenerate fixed loci; 0dbb27fc for the true full symbol; 0e062f5b §1 and ecaddfeff for the uniform compression floors used in (4), without the Liu compression theorem. The Gaussian integration, chord crossing enumeration, trace comparison and Poisson readout are proved above. No new external scientific contract. We do not claim independent dated noncommutative laws for arbitrary untraced matrices; only the indicated traced words with their inherited chronology have been compared.
