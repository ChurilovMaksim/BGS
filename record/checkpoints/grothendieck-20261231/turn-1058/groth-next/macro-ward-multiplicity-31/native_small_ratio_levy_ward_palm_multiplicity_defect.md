# The vanishing-height one-ratio Lévy Ward defect exactly detects multiple atoms, without second moment assumptions

**Actual scoped principle.** Use the exact gauge-free generator from `micro-heat-31/gauge_free_cot_level_rank_one_levy_generator.md` and the compact two-clock localization c8d8df16. For any stationary locally finite point law P on the unfolded real line, with repeated labels allowed and finite first intensity λ, let (R) be the multiplicity at the origin under its label-Palm distribution (each label contributes separately, thus this is a size-biased multiplicity law). For fixed (0<h<H), put (F_\epsilon=F_{\epsilon h,\epsilon H}). Then

\[
 \lim_{\epsilon\downarrow0}J(F_\epsilon;P)
   ={\lambda\over2}\mathbf E^0[I_R(h/H)],\qquad
 I_r(q)=-4(1-q^2)^2(r-1)\int_{\mathbb R}{u^2(q^2+u^2)^{r-2}\over(1+u^2)^{r+1}}\,du\quad(r\ge2),\quad I_1=0. \tag{1}
\]

Here (0<q<1). If λ=0, P is vacuum and the limit is zero. In particular every nonzero intensity law with any positive intensity of repeated labels has strictly negative limiting **signed** Ward defect; singleton labels contribute exactly zero independent of their other correlations. One-ratio stationarity alone therefore implies simplicity, without assuming ergodicity, retention of the original intensity, or any finite second moment. This is a local multiple-atom diagnostic, not a proof of native stationarity or of Sine₂. The original signed two-hole amplitudes are retained by the exact earlier generator and compact localization identities.

## Proof

Write y=2π times unfolded position relative to the origin. Attach independent mean-one exponential marks (E_i) to each label, including coincident labels. At scales εh, εH let

\[
 p_{i,\epsilon}={2\epsilon H\over (\epsilon H)^2+y_i^2},\quad
 d_{i,\epsilon}={2\over \epsilon h-iy_i}-{2\over\epsilon H-iy_i},\quad b=\sum_i E_i p_{i,\epsilon},\quad D=\sum_i E_i d_{i,\epsilon}.
\]

The gauge-free formula (10) of the cited source gives (J(F_\epsilon;P)=\pi\mathbf E F_\epsilon [2\Re D+|D|^2/b]), with the empty configuration contributing zero. The elementary identity (d_{i,\epsilon}=2\epsilon(H-h)/[(\epsilon h-iy_i)(\epsilon H-iy_i)]) gives (|d_{i,\epsilon}|\le C_{h,H}p_{i,\epsilon}), uniformly ε and y. Hence (|D|/b\le C_{h,H}) on nonempty configurations, and the absolutely summable decomposition

\[
 F_\epsilon[2\Re D+|D|^2/b]=\sum_i E_i F_\epsilon[2\Re d_{i,\epsilon}+\Re(d_{i,\epsilon}\overline D)/b] \tag{2}
\]

has per-label modulus at most (C E_i p_{i,\epsilon}) by (0<F_\epsilon\le1). The expected sum of this bound is finite uniformly ε: stationarity gives intensity λ in unfolded position x and (\int p_{\epsilon}(2\pi x)dx=1). Thus marked Campbell's formula applies to the signed sum, with no second moment. Translate each chosen label to zero and put its original displacement from the observation origin equal to (\epsilon t/(2\pi)). The Jacobian (\epsilon/(2\pi)) converts the prefactor (\pi\lambda) to (\lambda\epsilon/2). The integrand in this Palm integral is bounded by (C E_0\,2H/(H^2+t^2)), integrable in t and in the label's independent mark.

Under label Palm, the shifted marked process is locally finite and has finite (\sum_i(1+y_i^2)^{-1}(1+E_i)) almost surely. Indeed that weighted sum is finite almost surely under the original stationary law by first intensity and mean marks, the property is invariant under every finite spatial translation (the weights are comparable after each translation), and Campbell's identity transfers the exceptional null event to label Palm by counting labels in a fixed bounded interval. On a given Palm configuration the zero site has finite multiplicity r≥1; all other sites have positive distance from it. The sum of inverse squares over those other labels is finite, also with marks. For fixed real t, after shifting the observation origin so the chosen label has y=εt, the off-site contributions to εb and εD vanish by this summability and local isolation: each such summand is bounded by (C\epsilon^2E_i/y_i^2) for ε sufficiently small. The factor (F_\epsilon\) is the product over labels of (((\epsilon h)^2+y_i^2)/((\epsilon H)^2+y_i^2)). The off-site log-product tends to zero by the same inverse-square estimate without marks. Therefore, writing S for the sum of the r marks at the Palm zero site,

\[
 F_\epsilon\to Q(t)^r,\quad \epsilon b\to S p(t),\quad \epsilon D\to S d(t),\quad Q(t)={h^2+t^2\over H^2+t^2},\quad p(t)={2H\over H^2+t^2},\quad d(t)={2\over h-it}-{2\over H-it}.
\]

S is positive almost surely, so (D/b\to d(t)/p(t)), independent of every mark. The chosen label's own (\epsilon d_{0,\epsilon}=d(t)) exactly. Dominated convergence using the Campbell bound proves

\[
 \lim J(F_\epsilon;P)={\lambda\over2}\mathbf E^0\int_{\mathbb R}Q(t)^R[2\Re d(t)+|d(t)|^2/p(t)]dt. \tag{3}
\]

The selected label's independent exponential mark integrates to one even though r is size-biased. No assumption of a finite Palm mean r is made. Direct algebra gives (2\Re d+|d|^2/p=(2/H)(H^2-h^2)(H^2-t^2)/[(h^2+t^2)(H^2+t^2)]). Thus setting (u=t/H), the integrand in (3) becomes \(2(1-q^2)[(q^2+u^2)/(1+u^2)]^{r-1}(1-u^2)/(1+u^2)^2\,du\). The last rational factor is the derivative of (u/(1+u^2)). For r=1 its integral is zero at both infinities. For r≥2, integrate by parts; the derivative of the positive ratio power is (2(r-1)(1-q^2)u(q^2+u^2)^{r-2}/(1+u^2)^r), yielding exactly (1). The bound by the Cauchy kernel inherited from (2) is uniform in r, so (1) is finite even when the Palm multiplicity has infinite mean. For each finite r≥2 the integral is strictly positive before its minus sign. This proves the claimed diagnostic.

## Native adverse control on the exact bare 41-adic tower

The established literal bare arithmetic decomposition in `native_bare_super_planck_canonical_stability.md` gives N=41^n, T=5N/41 and 8 cycles of each length (5\cdot41^{s-1},1\le s\le n), plus one fixed position, up to a common scalar. Its rooted weak limit is the equally spaced grid of spacing (N/T=41/5) in unfolded x, with uniform cell offset and stationary 41-adic multiplicities (r_j=8(1+v_{41}(j+K))), where K is Haar in the 41-adics. The exceptional extra fixed position vanishes in root probability and intensity. Indeed the uniform grid index mod (41^{n-1}) converges in all finite residue coordinates to K; local multiplicities up to any fixed valuation depend only on finitely many residues; the large valuation tail has probability at most (41^{-k}) per finitely many local sites. The label mean multiplicity (8\sum_{k\ge0}41^{-k}=41/5) agrees with the spacing, so the weak intensity is one. The label-Palm probability that R=8(k+1) is the site probability \((40/41)41^{-k}\) times (8(k+1)/(41/5)), hence sums to one. In particular R≥8 almost surely and (1) is strictly negative. This is for the exact bare pin; it does not assert the N→∞ result at the fixed literal nonzero τ=10^-80. The finite adverse calibrated kick test is separately identified, because literal finite-N perturbations in accessible arithmetic sizes lie well below numerical eigenphase precision.

**Scope.** This does not evaluate the original native compact clock residual at any fixed positive h,H, nor does simplicity imply Sine₂. It gives an exact nonzero signed Ward defect in a true comparison spectrum and pinpoints the multiple-atom component of any putative native Ward failure. The point-process ingredient is only the ordinary label Campbell identity, proved by stationarity/disintegration; no extra novel claim is made for Palm theory itself.

## Finite exact counterpart and sub-resolution perturbation stability

For each fixed N, the same limit (1) holds for the finite-circle (J_N(F_{\epsilon h,\epsilon H};U)), replacing λ by one and the Palm distribution by the empirical *label* multiplicity distribution of the N eigenangles. Proof: use the same sum (2), now with Haar simplex marks (N|v_i|^2) of mean one and finite Herglotz kernels (N^{-1}(1+z\lambda_i)/(1-z\lambda_i)). Translate the common origin by the chosen label and rescale the shortest signed angular difference as (\epsilon t/N), so normalized angular measure is (\epsilon\,dt/(2\pi N)). For fixed t the scaled kernels tend to p(t),d(t) above, by the explicit (1-\exp[-\epsilon(h-it)/N]) expansion. All other eigenangles except the chosen repeated site contribute vanishing scaled fields. The finite Poisson estimate (\epsilon p_{i,\epsilon}(\epsilon t/N)\le C_H/(1+t^2)) for | t |≤πN/ε follows from the sinh/(cosh−cos) formula, for all sufficiently small ε; zero-extend outside this interval. The ratio tends to Q(t)^r because all other finite factors go to one and its normalization goes to one. Dominated convergence now uses the same per-label bound and the simplex mean; positivity of the coincident-group sum holds almost surely, and no independence of labels' marks is needed in this limit. Sum the N identical label Jacobians, proving the statement. Notice the order-of-limits issue: a fixed simple perturbed matrix gives zero as ε↓0 even when it is arbitrarily close to an exactly degenerate matrix, whereas a fixed ε unable to resolve the splitting can have negative defect.

There is a quantitative finite stability estimate for all N. Fix the scale ratio 0<h/H<1 and take (0<\epsilon H\le1). If two matched eigenangle lists can be joined label by label by arcs of length at most δ radians, then

\[
 \big|J_N(F_{\epsilon h,\epsilon H};U)-J_N(F_{\epsilon h,\epsilon H};V)\big|
 \le C_{h/H}\min(1,N\delta/(\epsilon H)). \tag{4}
\]

To see this, interpolate angles along their chosen short arcs. At each intermediate spectrum use the same Haar simplex marks. For the height H'=εH the individual positive Herglotz kernel p satisfies |∂θ p|≤CN/H' p, by differentiating its denominator and using |1−A e^{iθ}|≥1−A with A=e^−H'/N. For the difference d of the height h'=εh and H' kernels, the exact difference formula (d=2(C-A)e^{i\theta}/[N(1-Ce^{i\theta})(1-Ae^{i\theta})]\), C=e^−h'/N, gives |d|≤C_q p and |∂θ d|≤C_q N/H' p. Here the first inequality follows from |1-Ae^{iθ}|/|1-Ce^{iθ}|≤C_q and (2|C-A|/(1-A^2)\le C_q); differentiating the two denominators gives the second. Consequently |b'|+|D'|≤C_q η b, η=Nδ/H', along the unit interval interpolation, and the quotient derivative of (G=2\Re D+|D|^2/b) satisfies |G'|≤C_q η b. The normalized ratio is (F=\exp[-\int_{h'}^{H'}R(s)ds]\), where R is the sum of unmarked positive Herglotz kernels at height s, and the same log-derivative bound gives |F'|≤C_q η F(−\log F)≤C_q η. Hence |(FG)'|≤C_q η b. At every interpolation parameter the origin and Haar mark average of b is exactly one. Integrating gives (4) with η, and the uniform bound |J_N|≤C_q from (2) also gives the minimum with one. All differentiation is at fixed positive radial margins and finite N, so there is no interchange issue. Along the actual path (e^{iNtA_N}M_N), standard continuous eigenangle lifting and the Hermitian generator bound give δ≤N|t|‖A_N‖; alternatively integrate the same derivative estimate on each differentiability interval of eigenangles, which have a uniform Lipschitz bound by the min-max principle on local unitary logarithm charts. The symbol has fixed finite support, so |J_{U(t)}−J_M|≤C_q min(1,N²|t|/H'). This is only a sub-resolution preasymptotic estimate, not the fixed-t large-N limit.

The finite replay uses exact Dirichlet homogeneity: if E_i are independent mean-one exponentials, E_i/ΣE is Haar simplex and independent of ΣE, of mean N. The integrand G is homogeneous of degree one, so its Haar-simplex expectation with marks Nw is exactly the expectation with independent E_i. Thus the marked reciprocal integral evaluated numerically is an exact deterministic one-dimensional Laplace quadrature as in the one-ratio wave source, with finite kernels, not Monte Carlo. The actual N=41 map at bare and literal τ (numerically unresolved) has Ward value around −0.47411 for h'=0.05,H'=0.1, near the finite small-height limit −0.47422. The calibrated fixed τ=.002 and .02 values there are −0.10980 and −0.00495 respectively; these are finite resolution tests, not evidence for the literal fixed-coupling asymptotic. The predicted exact bare tower weak-law limit followed by vanishing height is approximately −0.47291 at h/H=1/2.

## Exact multiplicity tomography by an Abel transform

The complete small-height signed Ward profile as q varies determines the entire label-Palm multiplicity law when λ is known, not merely whether it has nonsingletons. Put s=1−q²∈(0,1), (H_0(z)=\mathbf E^0 z^{R-1}\), 0<z<1. The derivative exists there even with unbounded Palm mean, and (H_0'\ge0\), (\int_0^1H_0'(z)dz=1-\Pr^0(R=1)\) by monotone convergence term by term. The substitution v=(1+u²)^−1 in (1), including both signs of u, gives

\[
 I(s):=\mathbf E^0 I_R(\sqrt{1-s})=-4s^2\int_0^1\sqrt{v(1-v)}H_0'(1-sv)dv
 =-4\int_0^s(s-x)^{1/2} f(x)dx,
 \quad f(x)=x^{1/2}H_0'(1-x). \tag{5}
\]

The nonnegative f is integrable on (0,1). The beta integral (\int_x^s(s-t)^{-1/2}(t-x)^{1/2}dt=(\pi/2)(s-x)\) then gives the exact inverse in locally integrable/distributional form,

\[
 f(s)=-{1\over2\pi}{d^2\over ds^2}\int_0^s{I(t)\over\sqrt{s-t}}dt . \tag{6}
\]

All exchanges follow by Tonelli for f≥0 (or absolute integrability for differences of two such laws). Thus the signed Ward profile determines (H_0'(z)) on (0,1); the analytic power series gives (\Pr^0(R=r)) for every r≥2, and normalization gives the singleton probability. Without knowing λ the analogous inference identifies the intensity of each multiplicity r≥2. The inversion is not a uniform lower bound for arbitrarily large multiplicity at a single q. It is an exact characterization of the multiple-site part of the limiting signed Ward defect, not of correlations among different sites.
