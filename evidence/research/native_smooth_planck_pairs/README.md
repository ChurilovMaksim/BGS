# BGS-TRACE-843: smooth linked and interlaced Planck pairs

## Scope

The [analytic theorem](../../../mathematics/fixed-map/physical_native_fixed_tau_smooth_planck_pairs.md)
uses the original odd fixed-strength quantizer and its exact rooted
coefficients. It proves a vanishing squared band for two prescribed
smooth physical marks, including genuinely interlaced dates at the
typical short clock in the stated range. It does not count all
translated starts, evaluate a hard event, or settle BGS.

## Independent internal proof review, 18 December 2026

The linked pair, the midpoint Hilbert–Schmidt and coherent operator
prerequisites, the interlaced two-box proof, the clipped lift extension,
and the fixed-fraction central exchange passed separate internal
line-by-line reviews before consolidation. The reviewers checked:

| Component | Independent scope checked |
| --- | --- |
| Three-source physical comparison | Exact common middle fibre, integer Weyl product and zero merged pulse; ordinary Wiener derivative cost and two normalized HS gains. |
| Short packet bounds | Absolute weighted Taylor columns on both midpoint lifts; finite Fourier alias and Fejér normalization; compatible fractional closure and actual coherent graph weights; Gaussian inversion restricted to a fixed scaled cell. |
| True four-source two-box estimate | Exact joint scalar and chronological internal insertion; normalized low Weyl projection; use of an actual packet op gain as well as an HS gain. |
| Clipped propagation | Input cap in reverse charged to the forward output, all joined paths controlled by both low integer endpoints; fixed clipping before Moyal comparison; wrap counted by monotone adapted cone slices. |
| Central exchange | Exact noncommuting factor order; appropriate periodic operator domain before fibre restriction; bounded interaction equation, scaled six-derivative \(\ell^1\) estimate and both true p-leg gains. |

Read the maintained [comb calculus](../../../mathematics/fixed-map/physical_native_raw_synchronized_analytic.md),
[shifted roots, phases, and contour graphs](../../../mathematics/fixed-map/physical_native_raw_macroscopic_chord.md),
[short adjoint column estimate](../../../mathematics/fixed-map/physical_native_weyl_deck_eighty_percent.md)
and [relative trace scalars](../../../mathematics/fixed-map/physical_native_exact_wiener_sector_harmonics.md).
The primary read-only source revision was
[9fe90bb0d38b8a820cd6dd48d04ee02e062c1697](https://github.com/ChurilovMaksim/BGS/tree/9fe90bb0d38b8a820cd6dd48d04ee02e062c1697).
This is an internal mathematical review, not external refereeing or
formal verification.

## Reproducible finite checks

From the repository root:

```sh
python -B computations/verification/replay_bgs_smooth_planck_pairs.py
python -B -OO computations/verification/replay_bgs_smooth_planck_pairs.py
```

The replay uses only Python's standard library and exact arithmetic.
It tests ordinary midpoint Weyl multiplication including the odd
alias sign, the linked merged source and its scalar, and the
central exchange through genuinely noncommuting finite matrices.
It checks conservative logarithm enclosures by a rational convergent
series with an explicit remainder, including the half-grid, Moyal,
cone/wrap, time-overlap and power margins. These computations
do not simulate the physical map, prove the analytic transfer,
or estimate any unmarked trace.
