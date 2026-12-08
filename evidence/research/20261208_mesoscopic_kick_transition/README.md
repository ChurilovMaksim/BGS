# Mesoscopic kick-transition checks

The proof concerns the literal kicked-cat map at fixed coupling. Its exact finite replay tests the Fourier table, the two nonzero bare time lags together with lag zero, and the walk moments used to distinguish limiting transition-block laws. The code uses Python's standard library and integer or rational arithmetic; it does not diagonalize a surrogate physical model.

From the repository root, after installation:

```sh
python3 computations/verification/mesoscopic_kick_transition_replay.py
```

The default run checks 32 occupied Fourier modes; the expanding cone rules out accidental returns beyond one step. It finds C₀ = 66033/160000 and C₁ = C₋₁ = −7/2000000 for the **bare classical** correlations. It checks all pairings through order four, their integral-polytope volumes, and eleven rational detunings from −5/2 through 5/2 against the fourth-moment spline, including its two boundary points. Expected generic/resonant moment pairs are (1,1), (2,8/3), (11/2,11), (281/15,908/15). The optional `--full` includes all 945 order-five pairings, yielding (2717/36,415). Optimized Python must fail explicitly rather than silently bypassing the assertions.

The analytic statements are established in the [proof](../../../mathematics/fixed-map/mesoscopic_kick_toeplitz_hankel_20261208.md), not by this replay. The limiting observables are weighted kick transitions between mesoscopic windows. The code is not a check of the unweighted microscopic eigenphase pair law or of Sine₂; no new Lean coverage is claimed.
