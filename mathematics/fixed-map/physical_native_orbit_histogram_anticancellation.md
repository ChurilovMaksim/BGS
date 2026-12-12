# Histogram lower bound for two actual periodic Gibbs samples

12 December 2026. **BGS-TRACE-619 auxiliary estimate.** Not a signed orbit estimate. Use the [fixed-radius assignment result](physical_native_orbit_assignment_entropy.md) and its symbolic Gibbs law \(\nu\) at the half potential \(G-P\); \(w\) is the actual normalized absolute root law. The proof uses only a Hölder mixing finite Markov coding, the pointwise periodic/Gibbs comparison and an exponentially small geometric boundary set. No independent-letters assumption about an orbit is made.

## 1. Statement

For each \(m\), let \(A_1,\ldots,A_K\) be deterministic, pairwise disjoint events in the symbolic code, each depending only on the symbols in \([-h,h]\), \(h\le C_0\log m\). Let \(p_i=\nu(A_i)\). Letters not in the listed events constitute one unused label. Assume uniformly
\[
 K=m^{y+o(1)},\qquad p_i=m^{-x+o(1)},\qquad 0<x<1,\qquad
 \sigma=y+(1-x)/2>1/2.
\]
Write \(X_i,Y_i\) for the full \(m\)-date counts of these labels at two independent roots with the original absolute weights, on nonboundary roots. Then for any fixed \(\epsilon>0\) there is \(\eta>0\) such that, including any boundary roots in the exceptional probability,
\[
 \Pr\left\{m^{\sigma-\epsilon}\le\sum_i|X_i-Y_i|\le m^{\sigma+\epsilon}\right\}
    \ge1-C_\epsilon \exp(-c_\epsilon m^\eta).
 \tag{1}
\]
One can take any \(\eta<2\sigma-1\). This estimate concerns the **sum** of differences, not a simultaneous lower bound on every individual coordinate.

## 2. A prefix-uniform future bound

Use the normalized future transfer \(\mathcal L\) in [the normalized periodic transfer](physical_native_two_short_links_absolute_bound.md) §3 (6)–(7), for the normalized future representative of \(G-P\). There are fixed \(C<\infty\), \(0<\rho<1\) such that for every event \(A\) in coordinates \(0,\ldots,\ell-1\) and every future event \(B\) depending on symbols from \(\ell+g\) onwards,
\[
 |\nu(A\cap B)-\nu(A)\nu(B)|\le C\rho^g\nu(A)\nu(B).
 \tag{2}
\]
Indeed \(\|\mathcal L^\ell 1_A\|_\theta\le C\nu(A)\) follows by summing the atom bounds on the prefix. The gap then gives a uniform sup error \(C\rho^g\nu(A)\) about the constant \(\nu(A)\). Integrate against the later indicator to get (2), uniformly in the length and complexity of both events. Consequently conditional laws of the far tail after **any** two positive-probability prefixes of the same length can be coupled to agree except with probability at most \(2C\rho^g\). For the finite tails needed here this follows directly by taking the common minimum of the two finite probabilities on each tail string and coupling residuals arbitrarily. The \(g\) intervening letters can then be sampled conditionally on prefix and tail. No simultaneous all-gap coupling is required.

## 3. Stationary first and fourth moments

First work under two independent stationary symbolic samples on \(0,\ldots,m-1\), and count only dates \(h,\ldots,m-h-1\). Put \(M=m-2h\), and denote the resulting counts by \(X_i',Y_i'\). For one fixed label of probability \(p=p_i\), the variance of \(X_i'\) is at least
\[
 Mp(1-p)-C M(1+h)p^2\ge c m p
\]
for large \(m\): at lags up to \(2h\) use the nonnegativity of joint probability to lower bound covariance by \(-p^2\), and at larger lags use (2), summing the geometric tail. This does not require the label itself to be free of short self-overlaps.

For the centered fourth moment split the \(M\) dates into \(J=O(\log m)\) residue classes of step \(J>2h+1+C_1\log m\), with \(C_1\) sufficiently large. Within each residue class, all atom probabilities of the vector of Bernoulli outcomes are at most twice their independent counterparts for large \(m\): apply (2) successively to each specified next outcome (success or failure) and the event of all preceding outcomes, with the full preceding interval admitted as a prefix. Since \(m\rho^{C_1\log m}=o(1)\), the accumulated factor is bounded. This estimate transfers **nonnegative functions of the entire class**, including its centered fourth power. For a class of size \(k\), the independent fourth moment is at most \(kp+3(kp)^2\) by expanding the sum of centered independent Bernoulli variables. The inequality \(|\sum_{j\le J}u_j|^4\le J^3\sum_j|u_j|^4\) gives
\[
 \mathbb E|X_i'-Mp|^4\le C\bigl(J^3 mp+J^2(mp)^2\bigr)
       \le C'(mp)^2(\log m)^2 .
\]
Here \(mp\gg\log m\) uniformly since \(x<1\). The same fourth-moment bound holds up to constants for \(D_i=X_i'-Y_i'\); its second moment is twice the single-list variance by independence. Therefore
\[
 \mathbb E|D_i|\ge \frac{(\mathbb E D_i^2)^{3/2}}{(\mathbb E D_i^4)^{1/2}}
 \ge c\frac{\sqrt{mp_i}}{\log m}.
\]
The fourth moment also gives the upper \(O(\sqrt{mp_i\log m})\). Thus \(T'=\sum_i|D_i|\) satisfies \(\mathbb E T'=m^{\sigma+o(1)}\) without any independence across labels.

## 4. Concentration of the aggregate and return to periodic roots

Expose the first sample in increasing symbol order, then the second, and take the Doob martingale of \(T'\). Its increments are bounded by \(C\log m\). Indeed, for any fixed prefix just before the newly exposed symbol, compare any two allowable choices of this symbol. Use (2) to couple the remaining tail after \(g=\lceil C_2\log m\rceil\) further dates, choosing \(C_2\) so \(2C\rho^g\le m^{-3}\). If fewer letters remain, omit the coupling and take the entire suffix as exceptional letters. A second unexposed independent sample can be held fixed under this coupling. On successful coupling the two strings differ only on a contiguous interval of at most \(g+1\) symbols. Hence at most \(g+1+2h\) counted dates can have differing labels. A change at one such date alters the histogram \(\ell^1\)-difference by at most 2 because the labels are disjoint. On failed coupling the crude bound is \(2m\). Thus the conditional expectations for different symbol choices differ by \(O(\log m)\), which bounds each increment. Applying the bounded-increment martingale inequality gives
\[
 \Pr\{|T'-\mathbb E T'|>\tfrac12\mathbb E T'\}
 \le 2\exp[-c(\mathbb E T')^2/(m\log^2m)] .
\]
In particular the exponent can be weakened to \(c m^\eta\) for any \(\eta<2\sigma-1\).

Finally an off-boundary \(m\)-periodic root has a unique \(m\)-periodic lift. Its weight is at most a constant times the stationary Gibbs probability of its length-\(m\) cylinder by Part I (1) and the stationary Gibbs lower bound. There is at most one periodic symbolic sequence per such cylinder. Summing over cylinders and using the product measure transfers the preceding **upper probability of failure** with a constant factor. The dropped endpoints cost at most \(4h\) in the two-list histogram difference. Include the exponentially small boundary exception once. This proves (1); no lower comparison of the periodic and stationary event probabilities was used.

## 5. Using rectangular shields

Suppose \(K\) disjoint physical rectangles \(R_i\) have symbolic inner labels \(A_i\) as above, and all visits to \(R_i\) not represented by \(A_i\) lie in one deterministic outer word event \(E\) of radius \(O(\log m)\), whose stationary mass is at most \(m^{\sigma-1-\gamma}\) for some fixed \(\gamma>0\). Suppose likewise that visits to the \(\delta\)-neighborhood of the union of their boundaries are covered by such an event. By Part I (7) the resulting number of such boundary/error visits is at most \(m^{\sigma-\gamma'}\) on each list with stretched-exponentially high probability, for any sufficiently small \(\gamma'>0\) with \(\gamma'<\gamma\). The entire vector of rectangle counts thus has aggregate difference at least \(m^{\sigma-\epsilon}\) for each fixed sufficiently small \(\epsilon>0\), after allowing harmless constants by decreasing \(\epsilon\) in (1). In any partial matching at distance \(\le\delta\), a matched pair counted in different rectangles, or counted in only one, must have an endpoint in the indicated boundary neighborhood (use a short geodesic; fixed metric constants can be absorbed in the thickness). If \(B\) denotes the total number of these boundary/error visits on the two lists, the difference is at most \(2J_\delta+2B\): unmatched dates cost at most one each, mismatched labels at most two per pair. This proves \(J_\delta\ge m^{\sigma-o(1)}\) in the fixed-tolerance exponent sense. One may instead work directly with the inner labels, subtracting the same two kinds of boundary errors; no smooth indicator or central limit theorem for the changing rectangles is needed.
