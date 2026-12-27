# Source audit: Nissim, uniform growing-genus unitary Weingarten coefficients

**Reviewed 27 December 2026.** Proposed maintained location:
literature/nissim_2026_growing_weingarten_sources_20261227.md.

Project claim BGS-TRACE-1730, growing-genus-reconstruction.md §4 and its polynomial-resolvent companion. This audit concerns the external Haar coefficients only; the true native same-deck channel error and its weak-strength/long-clock hypothesis are independent mathematical work.

## Primary identity and exact version

Ron Nissim, [Sharp estimates for large N Weingarten functions, arXiv:2502.15892v2](https://arxiv.org/abs/2502.15892v2). The author abstract page records initial submission 21 February 2025 and v2 on 6 January 2026, 28 pages, with significant revisions especially Section 3. The displayed DOI 10.48550/arXiv.2502.15892 is an arXiv-issued identifier, not a claim of a separate journal version. We pin the [actual v2 PDF](https://arxiv.org/pdf/2502.15892v2), rather than a versionless permalink. Its title and author match the abstract record.

Directly inspected PDF text and visual pages:
* printed/PDF p. 2 (zero-based PDF 1): equation (1.4) gives the signed path expansion with **positive** normalization \(N^{n+|\sigma|}\); Theorem 1.1 states the uniform unitary leading estimate.
* p. 4 (zero-based 3): Section 2.2 defines the unitary Weingarten graph. A path counted by \(\mathcal P(\sigma,\ell)\) has exactly \(\ell\) solid arrows, plus n dashed deletions from level n to empty. Definition 2.1 / equation (2.1) gives the exact normalized path expansion for \(n\le N\).
* p. 5 (zero-based 4): Definition 2.2 and Lemma 2.3 identify leading magnitude as the absolute Moebius value, a product of Catalan numbers. Theorem 2.4 gives the exact balanced Haar entry integral.
* p. 12 (zero-based 11): Corollary 3.17 and Lemma 3.18, equation (3.6), display \(p_g(\sigma)/p_0(\sigma)\le(6\sqrt8\cdot10^6n^3)^g\) for every n, permutation and nonnegative g. The proof explicitly iterates the first-excess path estimate.

There is an apparent negative-normalization-exponent typo in the introductory comparison (1.3) and the displayed proof just after Lemma 3.18. We use the coherent, correct exact equations (1.4) and (2.1), and the explicitly defined normalized function on p. 5. Their normalization also agrees with Theorem 1.1's statement and with the standard \(r=1\) Haar value \(1/N\). No theorem is imported using the incorrect exponent.

These observations are from the pinned primary abstract and visually/textually inspected PDF. No PDF byte hash, new journal acceptance, or check of a potential version later than the pinned v2 is asserted.

## Hypothesis and normalization mapping

Project register r is the source's n; N is the unitary dimension; \(\pi\in S_r\) is the source's \(\sigma\), \(|\pi|=r-\#\text{cycles}(\pi)\). Set
\[
 p_g(\pi)=|\mathcal P(\pi,|\pi|+2g)|,\qquad
 p_0(\pi)=|\operatorname{Moeb}(\pi)|=\prod_{C\ {\rm cycle}}\operatorname{Cat}(|C|-1),
 \qquad C_{\rm W}=6\sqrt8\,10^6 .
\]
Then \(p_0\ge1\). The source path identity has condition \(r\le N\) (the project in fact imposes this before using the nonsingular permutation Gram). The coefficient bound is uniform for all positive r and integers \(g\ge0\). The project additionally takes \(x_N=C_{\rm W}r^3/N^2<1\). That strict inequality gives the convergent geometric majorant, which yields
\[
 \left|\operatorname{Wg}_N(\pi)
    -(-1)^{|\pi|}N^{-r-|\pi|}
        \sum_{g=0}^G p_g(\pi)N^{-2g}\right|
 \le N^{-r-|\pi|}p_0(\pi)\frac{x_N^{G+1}}{1-x_N}
\]
for arbitrary integer \(G\ge0\). The geometric step is an internal elementary deduction, not an additional quoted theorem. The sign of coefficients is the same at every genus because the excess solid-arrow count has parity 2g. The project may use the literal displayed constant or any larger absolute one. The leading scale \(r=o(N^{2/3})\) is the external source's uniform Haar scale. It is not a project improvement of that asymptotic.

For normalized Hilbert–Schmidt product \(N^{-r}\operatorname{Tr}\), the permutation Gram equals \(N^{-|\sigma^{-1}\tau|}\). Its inverse is \(N^r\) times the standard Weingarten matrix. Multiplying the last bound by \(N^r\) yields precisely the project's finite contraction estimate against the **absolute** sum of the sign-free leading diagram weights. The estimate is not relative to a vanishing or nearly canceling signed contraction. Native same-return operator-vs-Haar error is additive, from the separate internal transfer theorem; for a single distinct-index coefficient its comparison scale is \(N^{-r-|\pi|}p_0\). None of the imported identities supplies that native error or removes its long-clock restriction.

The project uses only unitary graph half-excess length g. It does not import orthogonal or symplectic formulas, identify g with arbitrary geometric orbit genus, prove growing-degree moments at the Heisenberg clock, or prove the original fixed physical coupling/individual pinned spectrum.

## Attribution and avoidance of redundant registry entries

[Collins–Matsumoto, Weingarten calculus via orthogonality relations: new applications, arXiv:1701.04493v2](https://arxiv.org/pdf/1701.04493v2), printed pp. 6 and 8, Lemma 2.5 / equation (2.5) and Theorem 2.7, is the earlier path expansion source. Its abstract version page records Benoît Collins and Sho Matsumoto, 21 June 2017 v2, ALEA 14 (2017), 631–656. The proof should cite its historical contribution. The new dependency record need not separately register it if the exact identity is explicitly imported from Nissim's restatement, Definitions 2.1–2.2 and Lemma 2.3. Nissim's cited Theorem 2.4 also directly states the exact Haar entry formula. The new growing-order input is Nissim Lemma 3.18, not the earlier weaker uniform asymptotic.

[Collins–Śniady, Integration with respect to the Haar measure on unitary, orthogonal and symplectic group, arXiv:math-ph/0402073v1](https://arxiv.org/pdf/math-ph/0402073v1), printed pp. 4–5, Proposition 2.2, Proposition 2.3 and Corollary 2.4 / equation (11), were also directly inspected; they supply the exact Haar conditional expectation, inverse character and entry formula. The existing EXT-CS-2006 already has these theorem locators but its older mapping was for a fixed derivative degree. If its registry linkage is desired on BGS-TRACE-1730, append the separately supplied narrow additional_uses record for the exact formula at \(r\le N\); preserve its older mapping and historical observations. No duplicate external-dependency ID or substitution of the old fixed-degree asymptotic for Nissim is appropriate. The clean one-new-ID integration can leave EXT-CS-2006 unchanged and state that Nissim's explicit Theorem 2.4 and Definition 2.1 are the imported identities.

## Cache integration instructions

The supplied Nissim registry entry and matching single cache row are ready to append to the current selected reviewed metadata cache (expected 20261227_trace1722 at integration), producing a new selected 20261227_trace1730 cache or the actual successor chosen by the integrator. Retain every prior source-identity observation and sealed registry-field mapping. Recompute **all** direct/transitive claim-impact lists from the final assembled claims registry; the new row is directly used by BGS-TRACE-1730 and has no known later claims in the preintegration snippet. An absent edge in the snippet is not a claim about mathematical nonuse. Regenerate the full cache digest and update the explicit pointer only after actual assembly and verification. Do not copy the snippet hash as the full-cache hash.

An offline cache PASS certifies source metadata agreement and graph-accounting, not theorem correctness or absence of other literature. The independent proof reviews and maintained finite evidence remain separate.

