# One-sided completion of the full pair law with a sharp positive taper

This is deterministic, for any unitary \(U_N\), in particular the original fixed kicked cat. It is an implication from a one-sided estimate, not a proof of that estimate. Angles include multiplicity and sums with \(j\ne k\) exclude indices, not equal angles.

**Status (2026-12-07):** proof of an implication, independently reviewed; neither BGS-TRACE-005 nor BGS-BGS-001 is closed. See the [fixed-model target](fixed_map_resolvent_frontier.md), [trace-to-local bridge](../trace-bridge/trace_to_local_statistics_bridge.md), and [open questions](../open_questions.md). The [replay](../../computations/verification/physical_pair_positive_taper_replay.mjs) independently checks 580 exact finite identities and 21,460 translated Fejér inequalities over Gaussian integers (spectra supported on fourth roots); 583 floating checks each test the two taper bounds. The replay is not a proof of the limiting implication or a computation on the kicked map.

## Exact positivity identity

Let \(a=(a_0,\dots,a_M)\) be a unit vector, extended by zero to the integers. Put \(c_m=\operatorname{Re}\langle a,T^m a\rangle\), where \(T\) shifts. Its symmetrized spectral kernel \(P(\theta)=(|\sum a_j e^{ij\theta}|^2+|\sum a_j e^{-ij\theta}|^2)/2\) is nonnegative, with expansion \(1+2\sum_{m=1}^M c_m\cos(m\theta)\). Put \(D_{m,N}=(\min(m,N)-|\operatorname{Tr}U_N^m|^2)/N^2\). For \(M\ge N-1\), exact algebra gives
\[
  \sum_{m=1}^M c_m D_{m,N} =
  \sum_{m=1}^{N-1}(1-c_m)(N-m)/N^2 -
  \frac1{2N^2}\sum_{j\ne k}P(\theta_j-\theta_k).
\]
Indeed the last sum equals \((N^2-N)+2\sum c_m(|\operatorname{Tr}U_N^m|^2-N)\), before division by \(2N^2\). No ensemble average is used.

For \(a_j=\sqrt{2/(M+2)}\sin(\pi(j+1)/(M+2))\), \(0\le c_m\le1\) and \(c_1=\cos(\pi/(M+2))\) by the tridiagonal eigenvector identity. Since \(1-c_m=\|T^m a-a\|_2^2/2\), telescoping gives \(1-c_m\le m^2(1-c_1)\). Consequently
\[
 \sum_{m=1}^M c_m D_{m,N}
 \le (N^2-1)(1-\cos(\pi/(M+2)))/12
 \le \frac{\pi^2(N^2-1)}{24(M+2)^2}.
\]
Here \(\sum_{m=1}^{N-1}m^2(N-m)=N^2(N^2-1)/12\).

## One-sided completion and automatic tails

Let \(\mu_N=N^{-2}\sum_{m\ge1}|\operatorname{Tr}U_N^m|^2\delta_{m/N}\). Suppose for every nonnegative continuous compactly supported test on \([0,\infty)\), \(\limsup_N\mu_N(f)\le\int_0^\infty f(x)\min(x,1)\,dx\), along the chosen dimensions. Then \(\mu_N\) converges vaguely to that exact target. One can instead supply equality on the pre-Heisenberg range and just the upper bound after it, provided the hypotheses jointly exclude an atom at the joining endpoint \(1\), and also control the endpoint \(0\).

The hypothesis gives local mass bounds, so every subsequence has a vaguely convergent further subsequence. Its deficit measure \(\sigma=\min(x,1)dx-\mu\) is nonnegative. At \(M=\lfloor TN\rfloor\) with fixed \(T>1\), the discrete sine autocorrelations converge uniformly to the autocorrelation \(c_T(x)\) of the real positive \(L^2\)-normalized sine on \([0,T]\) extended by zero; use uniform Riemann sums of the translated continuous, uniformly Lipschitz zero-extended function at fixed \(T\). The identity and bound above pass to the limit (uniform boundedness of the masses on a slightly larger compact set suffices), giving \(\int c_T\,d\sigma\le\pi^2/(24T^2)\). On \([0,b]\), \(c_T\ge1-\pi^2b^2/(2T^2)\). Every fixed compact deficit is therefore zero by \(T\to\infty\).

For tails, write \(t_m=|\operatorname{Tr}U_N^m|^2/N^2\) for all integers, including \(t_0=1\). These are Fourier coefficients of the positive angular measure \(\nu_N=N^{-2}\sum_{j,k}\delta_{\theta_j-\theta_k}\). Let \(w_N(m)=(1-|m|/N)_+\) and \(F_N=\sum_m w_N(m)e^{im\theta}\ge0\). For every integer \(r\),
\[
 \sum_m w_N(m-r)t_m
 =\int \cos(r\theta)F_N(\theta)\,d\nu_N(\theta)
 \le\int F_N(\theta)\,d\nu_N(\theta)
 \le 1+2\mu_N([0,1]).
\]
Because \(w_N\ge1/2\) at distance \(\le N/2\), a bounded number of such blocks covers each translated interval of scaled length one. Thus \(\mu_N\) is uniformly translation-bounded, and rapidly decreasing or exponential Fourier test tails are uniformly negligible. This also yields the exact Abel target \(\int_0^\infty e^{-2sx}\min(x,1)dx=(1-e^{-2s})/(4s^2)\) for every \(s>0\).

For \(f\) Schwartz use the pair statistic \(N^{-1}\sum_{j\ne k}\sum_{\ell\in\mathbb Z} f(N((\theta_j-\theta_k)/(2\pi)+\ell))\). Exact Poisson summation writes it as \(\sum_{m\in\mathbb Z}t_m\widehat f(m/N)-\sum_{\ell\in\mathbb Z}f(N\ell)\). The translation bound just proved and the vague limit give \(\widehat f(0)+\int_{\mathbb R}\min(|x|,1)\widehat f(x)\,dx-f(0)\), which equals \(\int_{\mathbb R} f(u)[1-(\sin(\pi u)/(\pi u))^2]\,du\) by the triangular Fourier pair. Nonnegative smooth majorants of fixed compact sets give uniform bounds for the positive spatial pair measures on those sets, extending convergence to continuous compactly supported tests by uniform approximation. This is the full pair law, not convergence of higher correlations.

## Sharpness of the taper loss

The coefficient bound used here is the classical Fejér–Szegő–Egerváry–Szász bound, not a novelty claim. See [Egerváry and Szász, *Einige Extremalprobleme im Bereiche der trigonometrischen Polynome* (1928)](https://cir.nii.ac.jp/crid/1360011143619912448) and [Szász's earlier paper](https://publikationen.badw.de/en/003390917/003390917.pdf). The path proof below makes the normalizations needed here explicit.

For any unit vector of length \(M+1\), \(c_m\le\cos(\pi/(\lceil(M+1)/m\rceil+1))\), since the real part of the compressed \(m\)-shift is the direct sum of half-adjacency matrices of paths in the residue classes mod \(m\). The longest such path has \(\lceil(M+1)/m\rceil\) vertices. The same restriction applies to any even nonnegative trigonometric kernel of bandwidth \(M\) and constant coefficient 1 by the finite Fejér–Riesz factorization. For \(M/N\to\infty\), uniformly for \(1\le m<N\), \(1-c_m\ge(1-o(1))\pi^2m^2/(2(M+2)^2)\). Thus the leading coefficient \(\pi^2/24\) of the baseline loss is optimal in this construction as \(N\to\infty,\ M/N\to\infty\).

## A finite localization certificate

With the sine taper, write \(D^\pm_{m,N}=\max(\pm D_{m,N},0)\). For \(BN\le M\) let \(q=1-\pi^2 B^2N^2/(2(M+2)^2)\). The same inequality gives
\[
 \sum_{m=1}^M c_m D^-_{m,N}\ge
 q\sum_{m\le BN}D^+_{m,N}
 -\frac{\pi^2(N^2-1)}{24(M+2)^2}.
\]
Thus a positive deficit \(\delta\) in a fixed scaled-time window \([0,B]\) forces weighted overshoot at least \(\delta/2\) by time \(\lfloor TN\rfloor\) once \(T\ge\max(\sqrt{2}\pi B,\pi/\sqrt{6\delta})\) and \(M+2\ge TN\). This is finite and deterministic; it does not presume vague convergence. In particular a finite non-CUE form-factor deficit cannot be hidden solely at super-Heisenberg times that grow arbitrarily with \(N\), if that deficit is of order one in this scaled measure.

## Scope

We used no time averaging in the identities other than the stated positive tapers, no condition on \(\tau\), parity, or symbol, and no spectral computation on the actual map. The target supremum should be an upper bound on the true aggregated, signed form factor. An absolute bound on one orbit subclass does not establish it.
