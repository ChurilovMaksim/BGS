# Independent controls: centered native all-Weyl scattering

1. `python3 replay_weyl_dirichlet_scattering.py` (stdlib, deterministic,
   about 7 s) generates `weyl_dirichlet_scattering_receipt.json`. There are
   141,120 finite cat flights, with actual nonzero Moyal insertions at odd
   dimensions up to 1,000,000,007 and lengths through 103. Integer modular
   shooting is compared in both directions. Reversing the exit-
   frequency sign gives forbidden-window counterexamples. A separate
   brute-force *centered spatial path* partition is transformed exactly in
   cyclotomic integer histograms (the ordinary half-Weyl phases do matter):
   1,121,679 doubled native words and 75,681 tested receiving Weyl cells,
   including odd composite 9. Bare signed partial-isometry fibers have
   exactly one output and one, generally nonprincipal, label per input.
   There are 126 exact digital-rectangle cardinality checks; the largest
   sample discrepancy is 3038/1189 and the maximum greedy digit is 5.
2. `python3 replay_literal_weyl_scattering.py` (mpmath; imports the local
   exact replay's integer helpers; about 8 s) generates
   `literal_weyl_scattering_receipt.json`. Independently exponentiate the
   actual translated native finite Hamiltonians at 165 digits and compare
   all 35 HS-unitary characters at N=3, length three, with the original
   doubled spatial words. At literal coupling the largest raw vs unwrapped
   cell difference is about 2.46825e-80: these are *not* labeled the same
   at all finite dimensions. Unwrapped shift-orthogonality, both marginals
   and recovery of the original full channel are within 1e-140. At stress
   coupling .037 an actual signed interval map has a singular value above
   1 (1.004077...), illustrating that the raw filter need not be a
   contraction. A separate N=5, length-three Weyl transfer lands at the
   nonprincipal bare label 7 mod 35; stress and literal values are distinct
   in the receipt. The finite dense figures are numerical high-precision
   controls, not proofs of asymptotic fixed-coupling tails.
3. `lean WeylDirichletScatteringGuard.lean` with Lean 4.33.1 validates
   the two endpoint signs, forcing equation, continued-fraction invariant,
   entrance deck insensitivity, exit lift rebasing and shooting ambiguity
   over arbitrary integers, with a direct calculation of five shooting
   denominators. `weyl_dirichlet_scattering_lean.txt` gives each named
   theorem's axiom report. It does **not** formalize the analytical proof,
   matrix-norm estimates, probability conclusion or fixed-map BGS.

The proof uses the native mixed Dirichlet arc Fourier construction and
its unwrapped physical-character alias estimate; the finite replays need
no checkout outside this directory. No phase ensemble, state averaging,
or conjectural eigenvalue statistics were put into the computation.
