# Independent critical centered cot-fluctuation audit

Source 8860468f526a5ac0196cb5c51b9925f842b95c008b07d772aad9806f5827a512,
with cc3466d5c2ec4d64317dffcc30b0d3ad2c20d576efb83df257c5673eacfe38a9
and Wick 175fbe96d43d5b4ab252792323092f1e8a52ac2b729a454b7e7af8159a1ef8ff at
3c474cef0bd51aa9bbb3f6750729ad2e92430aa2. **PASS** relative to the explicit
native relative-QE, short calculus/symbolic mixing, GK and thin-margin inputs
of those texts. The statement compares the actual normalized auxiliary Gaussian
fluctuation relative to its *trace-normalized covariance diagonal*, not relative
to the exact conditional mean intensity of the normalized direction.

1. For a sharp selection \(M\), surrogates \(F\ge M,S\ge M\ge0\), and Hermitian
\(D\), positive sandwich twice gives
\(\operatorname{Tr}(M D M D)\le\operatorname{Tr}(F D S D)\);
no commutation of \(D\) with any window, nor overlap of the two opposite windows,
is assumed. Wick's smooth inner majorant has coefficient
\(\|\alpha\|_\infty=O(L/N)\), derivative in the index \(O((L/N)^2)\).
Truncated times \(D_0,b^{-2}\) are powers of the inverse iterated log. After
the trace factor \(N\), freezing \(\alpha\) costs
\(O(L^2(D_0+b^{-2})/N)=L N^{-1/4+o(1)}=o(L a^m)\) for every fixed \(m\),
uniformly \(L\le N^{3/4}\). In particular the \(o(1)\) belongs in the exponent:
no bounded limit on \(a^{-2K}\) is claimed. Every other original error acquires
at most the factor \(L\): coefficient tails use \(\ell^1(\beta),\ell^1(\gamma)\)
and the supremum of \(\alpha\); the remaining zero-net quadrilinear integral has
constant \(N\alpha_0\). The classical GK mean should be the *exact* classical
mean squared in an infinite unweighted sum; truncation or \(\beta\)-weights,
with the native arbitrarily thin margin, yields the stated controlled error.
Separating clusters by a fixed large multiple of \(\log(1/a)\), choosing
\(K>A+2\), makes the exceptional short-central part \(L\,o(a^4)\).
Recentring \(\Theta\) for moving \(M\) changes the opposite separation by the
window center angle only; the fixed separated compact set still works.

2. Rechecking the \(P-aI\) term using \(K_T\) as in cc3466d5 gives averaged
\(O(L)\operatorname{tr}_N(K_T-aI)^2\); the \(P-K_T\) compression has operator
norm at most \(C T L/N\). Squaring costs the *first* expected count \(O(L)\).
Consequently (4) and \(\mathbb E\operatorname{Tr}(M R M)^2\le C L\) follow;
uniform convergence refers to expectation over the one common origin, not to
every center in one realization.

3. For complex \(h\) supported in the window, the exact proper-Gaussian
quadratic variance is \(\sum_{ij} h_i\bar h_j |R_{ij}|^2\), a nonnegative real
bounded by \(\|h\|_\infty^2\operatorname{Tr}(M R M)^2\). Opposite sign annuli
may be split into two intervals before Minkowski, or dominated by a single
interval of length \(4L\). The dyadic \(O(L^{-1/2})\) norms sum geometrically.
Beyond \(N^{3/4}\), use the *global* covariance HS bound
\(\mathbb E\operatorname{Tr} R^2\le C N/a^2\), not the local statement outside
its angular separation domain. The far-field \(O(N^{-1/4}/a)\) tends to zero.
Supremum on compact sets follows by larger off-real Cauchy circles and Fubini.
Taking a diagonal radius in the earlier local coupling does not disturb any
marginal used for the tails. For independent exponential marks the same proof
uses only exact common-origin first intensity. A covariance with all-ones
block demonstrates why looking at its diagonal alone would be incorrect.

4. On \(\lambda=\operatorname{Tr}B/L_N\ge1/2\),
\(\operatorname{Var}(\|\xi\|^2/\operatorname{Tr}B\mid\Theta)
\le 2\|g\|_\infty/L_N\); Chebyshev on this event gives a rate for the remaining
random normalization, requiring no rate on the probability of its complement.
The centered, unnormalized complete cot field is tight from the dyadic estimate
and fixed-window first intensity; \(\lambda^{-1}-1=o_p(1)\) can multiply it.
For the *uncentered* drift only \(O_p(\log N)\) is available at this stage:
uniform expected mass on each separated width-one bin and total expected mass
\(N\) outside that arc. This logarithm is multiplied by \(O_p(L_N^{-1/2})\),
not by uncontrolled \(o_p(1)\). Hence the product vanishes. No claim follows at
real poles, in an \(o(1)\) conditioned resonance event, or for the unmarked
spectrum's Sine law.

Independent finite replay: peer/check_centered_real_anchor.py and
peer/centered_real_peer.json (exact Gaussian fourth-moment formula checked
as the Hilbert–Schmidt norm of an independent coefficient-space quadratic form,
real-anchor normalization, near-periodic tails, dyadic comparison, adverse
perfectly-correlated block). Optimized execution is refused. These are finite
algebraic controls; the growing-window analytic input is audited above.
