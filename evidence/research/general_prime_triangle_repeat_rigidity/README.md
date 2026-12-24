# All-prime finite triangle character rigidity from exact repeat compatibility

24 December 2026. **Scope:** For any prime p>=5 and repeat k>=2 in finite abelian groups with the complete three-unit-character triangle sector, exact modulus equality and normalized repeat compatibility force the lower multiplier to be a character. A single finite residue field detects a reflected quotient pole. The literal isolated p=7 sector is an application; general existence of such sectors and BGS remain open.

**Independent review:** Independent arithmetic audit checked the cyclotomic residue map, numerator and denominator, all repeat classes and explicit finite support geometry. Ordinary proof; candidate Lean reduction is not claimed kernel-verified.

This is an independently inspected analytic argument; no new numerical run is asserted.

The canonical proof is [here](../../../mathematics/fixed-map/general_prime_triangle_repeat_rigidity.md). No new Lean certification or external peer review is asserted.

Candidate Lean module: [NativeSevenReflectionReduction](../../../formalization/Bgs/NativeSevenReflectionReduction.lean). The primitive seventh-root reduction into ZMod 43 is specified without admitted proofs; kernel certification awaits CI. The all-prime ordinary theorem is not claimed formalized.

**Scoped Lean kernel receipt (24 December 2026):** [mandatory formalization CI](https://github.com/ChurilovMaksim/BGS/actions/runs/51555787106/jobs/159338780670) completed successfully. Modules: `formalization/Bgs/NativeSevenReflectionReduction.lean`. The scope is seventh-root case only, exact prime-43 reduction; not the general prime theorem. The analytic chain and full BGS are not certified.
