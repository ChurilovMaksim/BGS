# Reproduction: literal 41-power late-clock law

[Maintained proof](../../../mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md) · [Hash receipt](receipt.json).

For the full original zero-character fixed map at N=41^n and tau=10^-80, the kick spectrum has no rationally collinear triples. For every fixed support bound, nontrivial multiplicative eigenphase relations are confined to boundedly many ranks for all sufficiently large n. Cesaro averaging over starts M at each fixed N before taking N to infinity gives the standard complex Gaussian law of Tr U^M/sqrt(N), jointly at distinct fixed lags, and the shifted canonical squared-tent form factor converges in probability to 8/3. No sparse-exception bound uniform in moment order, full projective torus claim, Heisenberg onset estimate, start-zero value, or microscopic Sine2 law is asserted.

From the repository root, run `python -B computations/verification/replay_native_41_late_clock_gaussian_plateau.py` and `python -B -OO computations/verification/replay_native_41_late_clock_gaussian_plateau.py`. The two outputs were byte-identical:
SHA-256 `ef298c34698ea034bfcde5198dff14e050ad6983be475bd4960d1fa660bdfd67`. The finite replay checks 41 local branches, 21 low curvature certificates, all 10,660 five-jet triples, cycle/minor controls, and canonical weight samples. It does not evaluate phases of U or prove the analytic gluing, monodromy, or limits on its own.

The internal audit independently recomputed the degree-41 characteristic polynomial as a full polynomial before Hensel factoring all local pairs, checked the full 41-branch derivative table and zero survivors at five jets, and reviewed the analytic Tate gluing. A separate endgame audit checked sparse-wall products, the transport of branch labels, and Cesaro Wick moments and shifted-kernel variance. No Lean certificate or external referee report exists for this result.
