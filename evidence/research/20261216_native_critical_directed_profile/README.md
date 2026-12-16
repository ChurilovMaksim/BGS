# Critical directed-sector profile

**Claim:** BGS-TRACE-804. **Date:** 16 December 2026.

The [analytic proof](../../../mathematics/fixed-map/physical_native_critical_directed_sector_profile.md) works with the original fixed-strength physical unitary at arbitrary growing blocked clocks. From the previously proved fixed-iterate translation rigidity and nonzero coordinate Fourier coefficients of the pulled-back area measure, it proves self-lag separation of the true nontrivial echo graphs. A block approximation in normalized Hilbert--Schmidt norm then computes the response to bounded complex marks divided by the clock length. This gives signed joint transition moments, not a positive trajectory distribution or a value for the unmarked trace. The sufficient averaged visit-twist bound is not proved.

Independent internal review checked the echo canonical maps, the centralizer argument with the actual invariant measure, fixed-block errors, sign and scale of directed marks, and the distinction between an auxiliary sufficient bound and the literal conclusion. This is not external peer review or a Lean formalization.

```sh
python computations/verification/replay_native_critical_directed_markers.py
python -OO computations/verification/replay_native_critical_directed_markers.py
```

The exact rational fixtures give matching outputs: 90 directed Taylor-jet checks, 90 cyclic marginal jet checks, and 30 checks of the unmarked trace term. They exercise finite identities only, not the physical fixed-lag echo limit, the growing-time approximation, or the sufficient angular bound.
