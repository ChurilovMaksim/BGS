# Verification scope: cyclic genuine Weyl shadow deletion

**27 December 2026; separate tests, not proofs of the asymptotic.** Tests were run on the review machine, outside the repository. The native model and source SHA are in the main draft.

* `shadow-union-replay.py`: exact rational/integer endpoint vs every-date tests on 4 finite grids and 2 radii: 722 true, 20,334 false. Under the deliberately incorrect wrapped-final-only predicate, 290 failures of equivalence are detected. At actual \(L\) and reference denominator 41, 64 explicit exact periodic paths (\(m=157,160\)) from 5 independent pulses include exactly one all-calendar congruence exception, 32 nonclosing-reference cases, and 57 cases with multiple entrances. Direct cyclic inclusion–exclusion agrees with the union for all. The longest bare zero-digit run observed is 6. These path examples test short, nonasymptotic windows; they do not simulate the huge asymptotic \(H\).
* 2,430 independently enumerated integer phase/alias edges include 1,944 genuine nonzero congruence center wraps. At literal \(N=41\) two actual native matrices were reconstructed from the 32 Fourier coefficients of \(g\) and the metaplectic chirp in `fixed_map_path_model.md`. A **finite degree-two adjoint Taylor polynomial**, not a surrogate for the full Heisenberg return, was used so its bounded integer net innovations can be checked on the actual finite matrix directly: the cat covariance residual was \(1.44\times10^{-13}\) or lower, and the per-date and three-step telescoped gauge residual was \(1.84\times10^{-15}\) or lower. Negative control with incorrect right sign returned \(1.999978\). The checks used both literal \(\beta=41\cdot10^{-80}\) (too small for a meaningful kick-size measurement at double precision) and the explicitly nonliteral stress value \(0.37\); the latter detects nontrivial kick dependence. Neither computes the BGS limit.
* `rational-shadow-replay.py`: 3,731 genuine fractional-center, integer-Weyl edges were checked **exactly** with rational coordinates and nontrivial two-leg clock phases, including 2,823 center wraps; all seven-date gauge telescopes held. The centered wrap-digit coding was checked on all 4,032 torus points of orders \(\le24\), at \(\ell=12\) with nonwrapping-informative threshold \(1/20\): all words distinct, exactly one zero-word, and all nonzero digits preceded by informative dates. The labeled family is exactly \(L\)-invariant. 900 exhaustive two-union configurations with signed coefficients had the correct complement after intersection subtraction, with 667 nontrivial subtractions. This last finite test checks the combinatorics in §8, not the analytic compression norm.
* `ShadowTrack.lean` built without warnings on Lean 4.33.1 (commit 819816b2…). It imports only Std, has no sorry, and proves arithmetic unique-small lift and whole-path unwrapping induction, the precise \(A=S^t\) phase identity, telescoping along arbitrarily long finite chains, signed inclusion–exclusion counted exactly once, signed subtraction of the old selector, and the period-five 41-torsion arithmetic example. No claim of a Lean formalization of the analytic moving-aperture norm bound, Wiener interpolation, all asymptotic estimates, or BGS itself is made.

Review commands in a compatible environment (ordinary NumPy, Python 3, pinned Lean):

```sh
OPENBLAS_NUM_THREADS=1 python3 shadow-union-replay.py
python3 rational-shadow-replay.py
lean ShadowTrack.lean
```

Source digests after the clean verification run:
`shadow-union-replay.py` 2bce1d0e051eed208980b7d136fce05fc3e52c95a2a67884739eaf2bc18d8b9d;
`rational-shadow-replay.py` a6f1ba33071bfa20953f82136a7078943196b0f3c303843afcf09c2400a3be15;
`ShadowTrack.lean` 7300a6f3acf67b3515fa52a05bafe08669965e5c039b273e3795c3feceadb465.

The direct signed winding result has independent adversarial reviews of §§1–6 in `audit-shadow-alt.md` and `audit-shadow-deck.md`, which also have their own distinct finite replays. The optional fourth-moment corollary is on the other unmerged stack; the rational-reference extension uses the companion real-center excursion theorem. The positive-density larger-conductor variant remains separate and pending.
