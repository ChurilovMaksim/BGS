## Full local TV recovery for a simple spectrum by thresholding one native state

This companion sharpens the interpretation of BGS-TRACE-2011 for *simple* passive spectra. Keep its one exactly closed subpower native pulse and deterministic vector, and put \(W_i=N|\langle\psi_i,Y_Nv_N\rangle|^2\). Under any joint coupling across \(N=41^n\), almost surely
\[
             \frac1N\sum_{i=1}^N\delta_{W_i}\ \Longrightarrow\ {\rm Exp}(1).       \tag{6}
\]
Indeed for a fixed positive integer \(m\), (3) and the uniform balanced-tensor error show that the mean of \(N^{-1}\sum W_i^m\) differs from \(m!\) by \(O_m(N^{-1})\). For \(i\ne j\), \(\mathbb E W_i^mW_j^m=(m!)^2+O_m(N^{-1})\), and \(\sup_i\mathbb E W_i^{2m}=O_m(1)\). Expanding the normalized squared sum therefore gives \(\mathbb E|N^{-1}\sum W_i^m-m!|^2=O_m(N^{-1})\). Chebyshev and first Borel--Cantelli yield convergence of all the moments simultaneously. The exact mean one gives tightness; on the common event the uniform next moments preclude loss under weak extraction. The limiting moments \(m!\) determine the exponential law by its moment-generating function, proving (6).

Consequently, on the same event, for **every** deterministic sequence \(\epsilon_N\ge0\) tending to zero (also pathwise for thresholds tending to zero on that event),
\[
 q_N:=N^{-1}\#\{i:W_i\le\epsilon_N\}\longrightarrow0.
\]
To see this compare eventually with the fixed closed sublevel \([0,a]\), use (6) and let \(a\downarrow0\). No rate for the smallest weight or for \(q_N\) is asserted.

If the eigenvalues are simple, the positive one-state spectral measure has atom \(W_i/N\) at each visible eigenvalue. Keep its *distinct locations* of mass greater than \(\epsilon_N/N\), forget their weights, and unfold and periodize these locations with the same uniform origin. This defines an observable unweighted process \(\xi_{N,\mathrm{visible}}^X\) without knowing the locations of the missing native eigenvalues. The full scalar return sequence determines its finite positive spectral measure by Fourier uniqueness; this is an exact-data statement, not an algorithm with a uniform finite-precision resolution bound. For every bounded Borel window \(J\),
\[
 d_{\rm TV}\!\left(\mathcal L_X(\xi_{N,\mathrm{visible}}^X|_J),
                    \mathcal L_X(\xi_N^X|_J)\right)
 \le \Pr_X\{\xi_{N,\mathrm{visible}}^X|_J\ne\xi_N^X|_J\}
 \le |J|\, q_N .                                                     \tag{7}
\]
Indeed the measures agree unless a discarded label enters \(J\), and the expected discarded count is exactly \(|J|q_N\) by origin integration. (7) holds simultaneously for moving windows of uniformly bounded Lebesgue measure. More generally the same displayed bound applies whenever each \(J_N\) is bounded; it is useful when \(|J_N|q_N\to0\). This is total variation of the *entire conditional local point-process laws*, so it controls every bounded measurable window statistic without continuity or moment hypotheses. It is not a bound for unbounded factorial moments. At multiple native eigenvalues a one-state spectral measure does not by itself identify multiplicity; the aggregated Laplace theorem (1), rather than this unweighted support interpretation, is then the general statement. Applying the simple variant to the literal pinned family uses a separately established simplicity input, not a phase-design inference.

Two additional boundaries are useful. First, the original Laplace comparison actually holds almost surely for every nonnegative integrable Borel test \(g\) in the form \(L_{\zeta_N}(g)-L_{\xi_N}(\log(1+g))\to0\): approximate \(g\) in \(L^1\) by nonnegative compact continuous functions and use \(|\log(1+x)-\log(1+y)|\le|x-y|\). Both origin-averaged Laplace functionals are 1-Lipschitz in the \(L^1\) distance by their exact frozen first intensities. This does not assert a uniform error over changing integrands.

Second, the order of quantifiers in the passive-family statement cannot be reversed. For any predetermined prepared vector \(w_N\), choose a deterministic passive unitary with equispaced spectrum in a basis containing \(w_N\). Its one-state spectral measure sees exactly one eigenangle, while the actual common-origin process is a unit lattice. The visible restriction converges locally to the empty process. For nonzero \(0\le f\in C_c\) supported in an interval of length \(<1\), the actual Laplace functional is \(1-\int(1-e^{-f})<1\), while the one-atom weighted readout tends to 1. Thus there is no universal assignment of one deterministic state working simultaneously for every adaptively selected observable, even under simplicity and perfect one-body spacing. Our almost-sure assertion fixes the observable array before sampling the pulse.
