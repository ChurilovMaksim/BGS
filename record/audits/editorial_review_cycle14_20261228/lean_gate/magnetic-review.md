# CAYLEY009 exact fourth-order affine histogram kernel proof

Exact version baseline `410bfb772edc758a1e7651ee3fb3d9e64cdbc14d`, tree `7f8c29560d7d1513217572726c80ca0e87583009`. The original `trace4 : canonical 4 = closedCanonical 4` proposition and all original definitions and other proofs remain byte-identical. Previously this fourth-order finite check used native_decide, unlike orders 1–3.

The original affine-word histogram at p=7, K=3 is an exact finite sum over seven phase coefficients and 6^4 words. Instead of evaluating `canonical 4`, which reuses the histogram and its final coefficient within a mapped normalization, the new proof first computes each exact affine coefficient separately by kernel decidability. The seven signed coefficients are [58,6,-16,-18,-18,-16,6]. `histogram_four_exact` establishes the actual original histogram equals this list, and `trace4` now rewrites the original canonical definition to its small explicit histogram and checks the remaining exact cyclic-convolution normalization. The candidate was actually compiled with pinned Lean 4.33.1 `lean -t 0 -M 2800 -j 1` exit0, and `trace4` discloses [propext] only; orders 1–3 and the anchor retain the same [propext] axiom footprint. No external oracle or native_decide remains in this module.

An independent Python replay aggregates exact affine-state multiplicities instead of the original list-of-words enumeration and checks the separate exact cyclic convolution for orders 1,2,3,4, including the explicit fourth histogram and all 6^m word mass counts. Default and optimized Python output exactly matched. This replay is supplemental, not the Lean proof.

CAYLEY009's finite scope is unchanged. This proves no new analytic semicircle theorem, magnetic asymptotic, or BGS spectral universality result.
