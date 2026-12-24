# Global exact algebraic-unit auxiliary phase rigidity and dyadic twist classification

24 December 2026. **Scope:** Under exact K=1 unitary scalar cap on every invariant twist and positive period, algebraic unit-modulus primitive rephasing with genuine repeat law is completely classified: common scalar action plus one of four fixed order-two boundary characters indexed by dyadic valuation of primitive period. For 41-primary shifts only scalar possible, so exact all-dimension squared traces and full canonical statistic unchanged, without conductor/prefix exceptions. Arbitrary algebraic signs may change odd-dimension boundary twist; this is comparison rigidity not actual value.

**Independent review:** Two independent full audits of global triangle homometry, period4 denominator and exact rectangle isolation, reflection-repeat exclusion for algebraic units, L-invariant character and dyadic compatibility/converse; root replay exact triangle/rectangle and rational cyclotomic tests and D144 grid normal/-OO.

**Reproduction:**

- `python computations/verification/replay_native_K1_global_triangle_rigidity.py` and `python -OO computations/verification/replay_native_K1_global_triangle_rigidity.py` (limited exact or dependency replays; never an asymptotic proof).
- `python computations/verification/replay_native_K1_isolated_period4.py` and `python -OO computations/verification/replay_native_K1_isolated_period4.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [here](../../../mathematics/fixed-map/native_K1_global_algebraic_unit_rephase_classification.md). No new Lean certification or external peer review is asserted.

**Finite formalization candidate:** [`NativeTrianglePrimaryRigidity.lean`](../../../formalization/Bgs/NativeTrianglePrimaryRigidity.lean) contains the finite group-primary and triangle-homometry lemmas. Kernel build pending; no full phase-rigidity Lean certification is claimed.

**Scoped Lean kernel receipt (24 December 2026):** [mandatory formalization CI](https://github.com/ChurilovMaksim/BGS/actions/runs/51555787106/jobs/159338780670) completed successfully. Modules: `formalization/Bgs/NativeTrianglePrimaryRigidity.lean`, `formalization/Bgs/NativeSevenReflectionReduction.lean`. The scope is finite 41-primary annihilator and F_7 triangle normalization, and prime-43 reflection obstruction. The analytic chain and full BGS are not certified.
