# Exact algebraic auxiliary twist rigidity for 41-primary rational primitive shifts

24 December 2026. **Scope:** At actual nonzero algebraic coupling, rational dimension-independent 41-primary rephase preserving every K=1 invariant-twist scalar modulus must respect disjoint exact action-sum classes by Lindemann-Weierstrass. For odd periods not divisible by 3 extremal two-element classes give index-two coset characters; 41-adic lifting kills their ratios at physical N when d is not divisible by N. With protected period-one phases this forces full primitive phase and trace unchanged at these canonical clocks (density 1/3); rational comparison constraint, not native trace sign. For all canonical periods except a vanishing fraction of high 41-adic conductors, at least one quarter of bare roots are additionally rigid under protected period-one and period-two phases, by cyclotomic Galois and sparse Fourier support; not weighted mass. The isolated period-three algebraic mean class and exact cyclotomic enumeration further give full physical root and trace rigidity for odd d or 3 divides d, density 2/3 of canonical clocks up to vanishing high-41-conductor exceptions. Not a trace energy bound.

**Independent review:** Two independent full analytic audits of sections 1–5, including exact rational-twist comb Gauss algebraicity, LW coefficient separation, extremal level sets, index-two Fourier support and arithmetic 41-adic lifting. Own finite exact replay of residue counts and modular lifting instances normal/-OO. Both independent auditors also PASS section 6 Galois conductor, sparse unique difference lemma and even quarter-coset anchors.

**Reproduction:**

- `python computations/verification/replay_native_auxiliary_k1_rational_rigidity.py` and `python -OO computations/verification/replay_native_auxiliary_k1_rational_rigidity.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [here](../../../mathematics/fixed-map/native_auxiliary_one_dimensional_all_twist_rational_phase_rigidity.md). No new Lean certification or external peer review is asserted.

**Finite formalization candidate:** [`NativePellAuxiliaryLifting.lean`](../../../formalization/Bgs/NativePellAuxiliaryLifting.lean) states the arithmetic congruence and lifting leaves. Kernel compilation is pending mandatory CI; it does not formalize the algebraic fibre analysis or Lindemann--Weierstrass.

**Additional exact replay:** `python computations/verification/replay_native_auxiliary_k1_isolated_period3.py` and `python -OO computations/verification/replay_native_auxiliary_k1_isolated_period3.py` both passed; 614656 points, 7482 orbits, unique target three-cycle. Independent reviewers checked the Galois denominator and class support argument.

**Scoped Lean kernel receipt (24 December 2026):** [mandatory formalization CI](https://github.com/ChurilovMaksim/BGS/actions/runs/51544054483/jobs/159300059064) completed successfully. Modules: `formalization/Bgs/NativePellAuxiliaryLifting.lean`. The scope is exact finite matrix order seeds and 41-adic matrix lifting. The analytic chain and full BGS are not certified.
