# A positive, pathwise cold certificate from one measured passive spectrum: all compatible phases, with polynomial noise tolerance

Use a **single realization** of a true codimension-one compression spectrum \(Q\) of an arbitrary prescribed unitary, in one common angular coordinate. The port need not be random or nondegenerate. A genuine finite compatible closed spectrum belongs to the explicit one-parameter family \(P_b=zQ+bQ^*\), \(|b|=1\). This paper gives a *nonnegative upper certificate valid for every such compatible source*, rather than an estimator which becomes nonnegative only after averaging over unknown probe orientations.

Take \(D_N\), a nonnegative determining distance based on finitely many rooted compact smooth Laplace tests of the exact native unheated points, and take the genuinely unheated canonical band \(V_N\), as in the cold omnibus source fc2c76ed. Write \(v_N=\mathbb E_{\rm CUE}V_N\to8/3\). Choose its positive determining weights \(u_j\) with \(\sum u_j\le1\) and \(\sum u_j(C_{\phi_j}+\|\phi'_j\|_1^2)<\infty\), always possible. Here \(C_{\phi_j}\) is the uniform constant in the proved CUE local variance bound. Define explicitly from the open row
\[
  S_N(Q)=\max_{|b|=1}D_N(P_b)+\max_{|b|=1}|V_N(P_b)-v_N|^2.            \tag{1}
\]
Then for **every** true opening of **every** \(U\), simultaneously for all its compatible missing phases,
\[
               D_N(U)+(V_N(U)-v_N)^2\ \le\ S_N(Q),
               \qquad
               \mathbb E_{\rm open\,CUE}S_N(Q)=O(1/N).                   \tag{2}
\]
Consequently one passing row per size, even a deterministic adaptively selected port, certifies both original native weak Sine and the original signed band limit if its actual positive numbers in (1) tend to zero. A sequence of genuine reference CUE rows passes in probability, and almost surely along \(N=41^n\) under arbitrary cross-size coupling by Markov and summability. This is a sufficient certificate, **not an equivalence for all deterministic inputs**; the signed statistically unbiased omnibus score is complementary. It does not assert that any native input passes. The phase maximizations, rather than one arbitrary determinant reinjection or averaging differently rooted windows, are crucial to the unconditional implication for a measured row.

## 1. Uniform phase envelopes at the correct reference fluctuation scale

For any real smooth common-rotation-invariant class function \(f\) and \(m=\mathbb E_{\rm CUE}f\),
\[
 \mathbb E_{\rm open\,CUE}\max_{|b|=1}|f(P_b)-m|^2
  \le C\left\{\operatorname{Var}_{\rm CUE} f+
           \frac{1}{N(N+1)}\int_{U(N)}\|\nabla f\|_{\rm HS}^2\,dU\right\}. \tag{3}
\]
This needs no character inverse: it uses the one-dimensional space of genuinely missing phases. For the proof let \(U\) be Haar, let \(v\) be an independent Haar unit ray, and let \(U_\psi=(I+(e^{i\psi}-1)vv^*)U\). This left rotation leaves the compression to \(v^\perp\) exactly unchanged. Its determinant runs once around the circle, so its possible characteristic polynomials are *precisely* the family \(P_b\), also for protected dark roots. The denominator phase parametrization differs from \(b\) only by a shared initial circular shift. For each fixed \(\psi\), \(U_\psi\) is again Haar and independent of \(v\), since conditional on \(v\) this is a fixed left translation. A fixed deterministic port has the same reference open class law by Haar conjugation invariance.

Write the left-trivialized gradient of \(f\) as Hermitian \(H(U_\psi)\), so the directional derivative is \(\operatorname{Tr}(Hvv^*)\). Common rotation invariance makes \(\operatorname{Tr}H=0\). The elementary second moment of a complex Haar ray (diagonalize \(H\) and use uniform simplex weights) gives the **exact** directional energy
\[
 \mathbb E_{U,v}|\partial_\psi f(U_\psi)|^2
     =\frac{\int\operatorname{Tr}H^2\,dU}{N(N+1)}.                     \tag{4}
\]
The right hand side is independent of \(\psi\). The elementary periodic Sobolev bound \(\max|g|^2\le C\int(|g|^2+|g'|^2)\,d\psi/(2\pi)\) (start at a point no larger than the RMS, then integrate \(g'\) by Cauchy) gives (3) after Fubini. No simultaneous independence of the *path* at different phase values is used.

For each compact-root Laplace functional \(f_{\phi,N}\), fc2c76ed gives \(\operatorname{Var} f_{\phi,N}\le C_\phi/N\) and \(\|\nabla f_{\phi,N}\|^2\) of reference integral at most \(N\|\phi'\|_1^2/(4\pi^2)\). Sum (3), using \(\max \sum u_j|\cdot|^2\le\sum u_j\max|\cdot|^2\), for the first term of (1). For the second, the centered \(V_N\) is supported on balanced characters of degree \(k\le AN\), \(A=7/4\). Their **upper** Hilbert–Schmidt Casimir bound \(C_\lambda\le2k^2+2Nk\le C_A N^2\) follows directly from 48c78184 §1. Orthogonality therefore bounds the integrated gradient by \(C_A N^2\operatorname{Var}V_N=O(N)\), using the exact finite plateau covariance already on main (cue_plateau_fourth_cumulant_and_tail.md). Apply (3) to obtain the second term. The maxima are Borel since the angle multiset varies continuously with \(b\), including at collisions, and a countable dense phase grid yields the same supremum. Positivity and the true completion identity prove (2) pathwise.

## 2. Robust certificate at polynomial working precision, with just one row

Suppose an observed unordered list of \(N-1\) complex roots matches the true compression row within absolute error \(\delta\) in the disk. Project and clip it to radius \(1-\delta\) if necessary, at most doubling the error, and call its polynomial \(\widehat Q\). Do **not** estimate the missing phase. The all-phase same-level comparison in b065865e §2, independent of the two-port contrast argument, gives simultaneously for every \(b\)
\[
 \min_{\rm matching}\max_j|\widehat\theta_{j,b}-\theta_{j,b}|_{\mathbb T}
       \le C\sqrt{N\delta}                                             \tag{5}
\]
in raw radians when \(N\delta\) is sufficiently small. The bound is uniform and includes true boundary multiplicities by radial continuity. The matched labelling can depend on \(b\), which is harmless for class functions. For compact local tests the componentwise integral derivative bound \(|\partial_{\theta_j} f_{\phi,N}|\le\|\phi'\|_1/(2\pi)\) is valid on the whole angle torus. By the Euclidean triangle inequality on the weighted test vector and the weight budget,
\[
 \sqrt{D_N(U)}\le \max_b\sqrt{D_N(\widehat P_b)}+C N\sqrt{N\delta}.
\]
For the band it is better conditioned to monitor its **amplitude**. The weight \(w\) in the actual band is nonnegative. For any angle matching of raw discrepancy at most \(h\) one has \(|p_m(U)-p_m(W)|\le mNh\). The reverse triangle inequality for \(N^{-1}(\sqrt{w_m}\,p_m)_m\) thus gives \(|\sqrt{V_N(U)}-\sqrt{V_N(W)}|\le h(\sum_{m\le AN}w_m m^2)^{1/2}\le C N^{3/2}h\). Hence for **every** compatible true original,
\[
 |\sqrt{V_N(U)}-\sqrt{v_N}|
     \le\max_b|\sqrt{V_N(\widehat P_b)}-\sqrt{v_N}|+ C N^2\sqrt\delta.
                                                                         \tag{6}
\]
There are no gaps, label weights, additional probes or stochastic restrictions on the measurement errors here. Polynomial noise \(o(N^{-4})\) suffices for the two observed amplitude envelopes tending to zero to certify the true conclusions. Under reference CUE the squared exact-row amplitude envelope is \(O(1/N)\) in expectation by (2) and the eventual lower bound on \(v_N\). When also \(\delta=O(N^{-5})\), the same \(O(1/N)\) bound holds for the noisy squared amplitude envelopes, by the symmetric two-row comparison of lists in (5), not by an implicit condition on open-to-closed polynomial roots.

## 3. Evaluation and limitations

Newton sums or the true one-parameter rank-one recurrence show that \(p_m(P_b)\) is a polynomial in \(b\) of degree at most \(m\): the monic coefficients of the paraorthogonal polynomial are affine in \(b\), so use Newton's recursive identity for each positive \(m\). Consequently \(V_N(P_b)\) is a real Laurent trigonometric polynomial of degree at most \(\lfloor7N/4\rfloor\) on the circle. Its max and min, hence both its squared or its amplitude discrepancy envelope, reduce to endpoints of the image and the real critical phases of that one polynomial (the constant case is immediate). This does not claim uniform numerical conditioning of every stationary phase.

The local maxima are also approachable on an arbitrarily fine one-dimensional grid. Under a rank-one left phase flow the eigenphase velocities are nonnegative and sum to one wherever they are regularly parametrized; alternatively the derivative of a common-root smooth class test in direction \(vv^*\) is a convex combination of its angular derivatives. At a repeated eigenspace the smooth class gradient is scalar within it, by isotropy, so the latter argument also works at collisions. Thus \(|d f_{\phi,N}(P_b)/d\arg b|\le\|\phi'\|_1/(2\pi)\), uniformly in \(N\) and the true port. Weighted test-vector triangle inequality gives an \(N\)-independent Lipschitz bound for \(\sqrt{D_N(P_b)}\). For any interior candidate row, one may realize it as a compression of one of its paraorthogonal completions: the rational finite Blaschke boundary relation gives positive Clark weights, or the usual rank-one paraorthogonal dilation. For clarity, if one does not use this structural fact for noisy lists, uniform continuity of the associated finite polynomial already suffices to define their exact phase maxima in (6). The finite precision certificate assumes a bound on measured eigenvalue matching, not an arbitrary untrusted error in the reported maximum. Nothing here proves that the native open data actually attain the positive test.
