# Independent analytic review: Dimension-free weighted nonbacktracking cell coefficients for arbitrary unitary block matrices

**Claim:** BGS-TRACE-1490.

Independent audit PASS of block S,T,J and edge reversal, TS involution, TJS unitary, high powers and cell-count-free norm estimates, determinant log/Cauchy coefficients and exceptional first coefficient. Exact rational Fourier replay directly checks D=2,3,5 ell=1..5. Classical weighted Ihara-Bass background acknowledged; no novelty claimed for the underlying determinant factorization. Partial Lean scalar cyclotomic/coefficient identities only.

For any finite-dimensional unitary F and arbitrary orthogonal partitions, exact weighted edge/vertex Ihara-Bass factorization and dimension-free error estimates in rho=max block norm give Z_ell/D -> 3*1_{3 divides ell}-1 for each fixed ell>=2 as rho->0; ell=1 exactly zero. The result is a general exact unitary cell-sum theorem, not an assertion that the native local chart connector is globally unitary or that these cycles are once-counted physical partners.

Analytic internal proof checks, not external refereeing, not a proof of BGS.

Exact finite replay: python -B computations/verification/replay_native_unitary_nb_flat.py, repeated with -OO; expected.txt verified byte-for-byte, all 15 direct cyclotomic Fourier phase count comparisons across D=2,3,5 and ell=1..5. This is a finite rational regression, not the general dimension-free theorem.

CI feedback: #499 computation job 160538311323 failed the repository assertion-entry policy because Python assert statements are removed under optimization, not because the 15 finite rational comparisons disagreed. Replaced all three assertions by explicit unconditional checks and delayed output until all comparisons passed. Static assertion policy, default and -OO pinned receipt, and local unit test passed; exact repaired heads ba3e154ec5346b9c098cb8a051080533487a5b30 and 78be895e7ae57087bf515d7f4e4ea3d4ae60932c require full reruns.
