# Reproduction: full first rare-period return of the literal 41-adic map

[Maintained proof](../../../mathematics/fixed-map/physical_native_41_n33_full_first_period_two_energy_gauges.md) and [deterministic hard-band antecedent](../../../mathematics/fixed-map/physical_native_41_n33_first_period_hard_band_antecedent.md).

The exact theorem is \(1-\operatorname{Re}(\overline{\omega}\,\mathrm{tr}_N U^T)<0.0751\) for the full original zero-character \(U=e^{isA}M\), \(N=41^{33}\), \(s=N10^{-80}\), \(T=5N/41\), \(M^T=\omega I\). It is a single finite clock, not a CUE comparison or an infinite fixed-strength statement.

Run the following deterministic exact arithmetic checks from the repository root:

1. `python computations/verification/replay_native_41_n33_J200_noB_long_halo_physical.py` and with `-OO`. The output radius \(M=5\) gives the hard J200 physical-to-short-H bound .088435357016086 at \(13T\), scaling linearly in the physical elapsed m/T to a bound \(<.006804\) at \(T\).
2. `python computations/verification/replay_native_41_n33_J200_antecedent_relaxed_HS.py` and with `-OO`. The head 2000 is only auxiliary: the analytical halo is \(2^{40}\). It gives the uniform normalized HS correction cap .0090222065380875 \(<.0091\). This verifies .0091, not the obsolete .009006 guard for this auxiliary head.
3. `node computations/verification/replay_native_41_n33_J200_first_signed_born_inverse_sine.cjs`. Exact finite signs/alias grouping yields signed mode-zero cap .08116526788134 \(<.081166\), with 36 inverse and 316 regular tangent raw pairs, regular signed hits [6188,296,0].
4. `python computations/verification/replay_native_41_n33_J200_first_period_two_energy_gauges.py` and with `-OO`. This does not evaluate eigenvalues of \(U\); it certifies both actual finite open energy gauges and Hilbert–Schmidt comparison constants. The final strict arithmetic upper is .07498357860996548. Primary replay SHA256 9dc5e70d8277b01a10c06a6bfedfbd43a0dd833aaa32eec81c50661197feb04c; ordinary and `-OO` stdout SHA256 86bb44639b55ddc6f6678138bca245307b53b9f14ee474e36bba7a560014f30a.

Independent replays confirmed the same bound, low-mode restrictions and common-seam minimization. None of these commands uses random trials or data from a separate evaluation.
