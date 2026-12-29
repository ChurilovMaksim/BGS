# Actual pure-two-observer proofs: author-side exact validation

Both Python programs passed in normal mode. Both stopped before verification under both `-O` and `-OO`. Both Lean kernels were checked with the pinned Lean 4.33.1 (commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6); all twelve propositions printed only the recorded standard axioms or none, not `sorryAx`. The two finite scopes are lattice/chord/covariance and calibrated word estimation; neither program formalizes the asymptotic semiclassical arguments. The analytic text hashes below identify the source to peer-review, not a substitute for that review.

| Artifact | SHA-256 |
|---|---|
| native_two_continuous_observer_off_diagonal_measure_rigidity.md | 8862f1f80919295ba0f0a3a42a5ae63e0f785ceb9344382ab4f970e0ce88c334 |
| native_clean_two_observer_all_order_quantum_expansion_square_root_alphabet.md | 81da8180640960ca7dd20033aa26cd674fdf0c7b33d6149b46153f0b4959150f |
| native_clean_two_observer_all_polynomial_and_sparse_stretched_echo.md | 84a85fd502b225ed9fb9923ee5fb9f6dc0fd3349527799708ca39d06442f1017 |
| verify_clean_two_observer_rigidity_and_probes.py | 950386e3ae7c90a25ad63de31276184a6bb96e8d3b6a9a8463c6bf2820fba526 |
| cleanpair-finite.json | c8463655385c0cacd1f44ebce567a64de9e02a7a431a999e2df11ca1edd45666 |
| NativeCleanTwoObserverRigidityFinite.lean | a6ca73b9091e58ac91dcc80792f25a65316441011711c6afa89c0f6d3d6e34c9 |
| cleanpair-lean.txt | d7e5b9136a07ec0a24a74679bba31ee6ae47727040f172853275ca71af08a185 |
| verify_clean_sparse_filtered_quantum_echo.py | 4a77e8a741fca3092600e556febed8e4c7900ec535bbca1ab7b3cf4f8f64f247 |
| sparse-echo-finite.json | 347cd075fc0dc06d6c621a632b58da8cdab1f14ac42c500cea28683bd331cf61 |
| NativeCleanSparseFilteredEchoFinite.lean | 505447a38ae29217ac998a0356514033e4c13ed03c4c8071225278633c69dea3 |
| sparse-echo-lean.txt | d4943c6a149b5a5444f813a767377a9bc0000db53629dff1d12eeb8ecd4ded15 |

New filtered controls: 192 true integer lattice calibrations on a rational surrogate for the fixed positive stripe scale, 86 cases require a nonunit final increment, 40 exact noncommuting final-generator identities including 35 wrong-order failures, 18 nonscalar-spectator counterexamples, 200 Fourier/alias and 72 signed-power lists. All numeric probes and countermodels are finite scoped components.
