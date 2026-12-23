# Canonical energy stability under smooth microscopic paths and quadratic occupancy UI

23 December 2026. **Scope:** Using actual smooth-generator quantum variance Q_N=o(1), exact canonical kernel derivative and bin convolution give |V_N prime|<=C sqrt(Q_N A3); the sharper truncation bound CR sqrt(Q_N)+C sqrt(A2 T2(R)) establishes o(1) complete canonical energy stability for bounded smooth subprincipal perturbations under initial quadratic occupancy uniform integrability alone. Neither actual UI nor canonical BGS is proved.

**Independent review:** Independent audit of eigenangle derivatives at crossings, discrete second-difference kernel, weighted Holder/Young, UI transfer under bounded microscopic displacement. Prior subprincipal phase-motion theorem acknowledged; finite convolution replay only.

**Reproduction:**
- `python computations/verification/native_near_block_noise_kinetic_exact.py` and `python -OO computations/verification/native_near_block_noise_kinetic_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_smooth_subprincipal_canonical_energy.md`](../../../mathematics/fixed-map/native_smooth_subprincipal_canonical_energy.md). No new Lean certification or external peer review is asserted.
