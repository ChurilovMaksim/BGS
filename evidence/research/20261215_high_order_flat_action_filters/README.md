# Finite verification: higher-order flat action profiles

The proof concerns the original pinned map with a fixed smooth clock test and an additional smooth odd-dimension average. The finite work checks scalar Fourier moment and cyclic-matrix identities only. It does not formalize the transfer derivatives, mark estimates, smooth averaged theorem, or the prescribed squared-tent or order-one spectral comparison.

The fail-closed exact integer replay builds both Laurent profiles without floating arithmetic for \(K=2,\ldots,25\) and \(r=1,\ldots,8\) (192 combinations). It checks 1,728 full Fourier moments for the first profile and 23,328 residue-class moments for the binomial profile, including their separate absolute Fourier budgets. Another 2,592 exact polynomial clock tests verify the resulting residue-by-residue cancellation. The last 6,461 cases compare noncommuting \(2\)-by-\(2\) matrices with all admissible outer allocations to the cyclic mark independent of \(m\).

Ordinary and optimized Python runs give identical stdout SHA-256 290898d20f826bebdb776e27dcb213a66d0d17dbc3f7c8d64db320fbf81a037a. Replay SHA-256 44c3cdf8971ed23e119fae0067d712c320c1240947f933195724f57d3f1f891b.

Lean 4.33.1 compiled three finite residue-lane checks for K/r = 2/2, 3/2, 3/3. These check supplied exact Laurent coefficients only; the Python replay assembles them independently, and neither checks the analytical band theorem.

[Proof](../../../mathematics/fixed-map/physical_native_high_order_flat_action_filters.md) · [Python replay](../../../computations/verification/replay_native_high_order_flat_action_filters.py) · [Finite Lean guard](../../../formalization/Bgs/NativeHighOrderFlatActionGuard.lean).
