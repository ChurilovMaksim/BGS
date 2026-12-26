# Independent analytic review: Intrinsic anisotropic balanced cancellation at every polynomial symplectic area

**Claim:** BGS-TRACE-1487.

Independent double PASS of intrinsic chart same-leaf transitions, exact rational threshold margins, physical shadowing and source good-run recovery, disjoint center uniqueness, uniform hard kernel rescaling, schedule entropy and parity-cycle factorial lower bound. Independent PASS of flat critical compact-area conditional integration, strict canonical ratio and uniform small/compact/large split. Partial Lean finite scale normalization and rational margins; exact finite regression only for the margins and combinatorics.

For arbitrary polynomially bounded stable and unstable root scales a_N,b_N in the stated intrinsic chart and common disjoint center families, exact threshold runs recover roots and cuts independent of aspect ratio. With M=N a_N b_N to infinity and log N<=k<=N^(1/3), rescaled hard kernel times physical volume pays duration entropy, leaving superpolynomially small signed union and unsigned mass at least k^(-C)(cM)^k at one center. At M tending to zero the same growing-k family is absolutely negligible. For compact M the normalized density is asymptotically flat, exact separate conditional Fourier integrations give .0068/N per root and exact schedule ratio 119/400; hence the full selected common-scale union has signed O(N^(-1/5)) uniformly over arbitrary polynomial scales, without M convergence. Overlapping centers, different scales in one union, small k and arbitrary partner geometries remain open.

Analytic internal proof checks, not external refereeing, not a proof of BGS.

Finite exact regression: `python -B computations/verification/replay_native_balanced_area_entropy.py`, repeated with `-OO`. Output matches [the pinned receipt](../native_balanced_kernel_all_free_durations/expected.txt). Scope: 374396 rational cycle exponent cases, 11325 exact schedule counts, all admitted lower cyclic orders k=3..9, exact rational chart-threshold margins. No orbit simulation or analytical/asymptotic proof is claimed.

Exact corrected-head #498 Lean job 160531027445 (ddf5faecf20745017d583a7a2b9b980209a4ba76) completed successfully, including all five FreeDurationEntropy and eight WeightedConvolutionGuard declarations. Ordinary foundational axiom receipts were checked; no analytic theorem or full BGS certification is inferred. #496 corrected exact formalization job 160526840333 also completed successfully. Full computation checks remain separate.
