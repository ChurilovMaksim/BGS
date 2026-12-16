# Signed escape from proper coarse sectors

**Claim:** BGS-TRACE-803. **Date:** 16 December 2026.

The [analytic proof](../../../mathematics/fixed-map/physical_native_coarse_sector_escape_and_visits.md) uses previously established fixed-lag covariance of high Weyl marks for the original map. It proves negligible signed normalized mass for histories that visit any prescribed oldspace sector fewer than any fixed number of times, including at the genuine rare 41-adic clocks. It also proves vanishing trace for the real switch marker when the number of blocked steps times the attenuation tends to infinity. The boundary without attenuation remains open. The additional exact two-switch estimate depends on a difference of late survival energies, which is not bounded here at the rate needed to evaluate that subtotal.

Independent internal review checked the two-limit covariance argument, the exact row/column loss identities, the visit-marker complex disk with unmarked weights fixed at one, and the cyclic two-switch multiplicity. There is no external peer review or Lean formalization of this proof.

```sh
python computations/verification/replay_native_coarse_sector_markers.py
python -OO computations/verification/replay_native_coarse_sector_markers.py
```

The exact rational fixtures give matching outputs: 48 cyclic switch and visit polynomial checks, 480 contraction-loss checks, 720 projected Duhamel checks and 66 two-exit inequalities. These are small rational orthogonal matrices checking finite algebra only, not a numerical experiment on the literal map or a demonstration of Heisenberg escape. The actual covariance input and large-clock passage are analytic.
