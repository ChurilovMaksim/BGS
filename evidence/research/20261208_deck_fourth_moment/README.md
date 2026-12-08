# Exact arithmetic behind the physical Weyl fourth-moment estimate

The [pointwise and fifth-moment estimates](../../../mathematics/fixed-map/physical_deck_order_four_sparse_star_20261208.md) and the [fourth-moment estimate](../../../mathematics/fixed-map/physical_deck_fourth_moment_20261208.md) concern the literal kick and the auxiliary neutral-clock observables. The unmarked pair law remains open.

From the repository root, run:

    python3 computations/verification/physical_deck_order_four_symbolic_replay.py
    node computations/verification/physical_deck_order_four_interval_replay.cjs
    node computations/verification/physical_deck_fourth_jacobian_replay.cjs

The first command uses the pinned SymPy 1.14.0 for exact polynomial identities and coefficient bounds. The two JavaScript commands use integer BigInt arithmetic and no packages. The first interval replay checks 35,492 profile subdivision nodes (26,620 leaves, depth 15) and 65,538 momentum grid probes. The second certifies the Jacobian on the full angular circle with 100,330 subdivision nodes (50,166 leaves, depth 20). These commands reproduce the algebraic and interval certificates; they do not compile a Lean theorem or mechanically prove the oscillatory analysis.
