# TRACE-723 verification record

- Analytic source: [outer characteristic-root shell criterion](../../../mathematics/fixed-map/physical_native_plateau_shallow_critical.md).
- Exact verification: [repeated-clock and cyclic-bin replay](../../../computations/verification/replay_native_physical_shallow_shell.py); [Lean rational threshold guards](../../../formalization/Bgs/NativeCriticalShellGuard.lean).
- Independent review checks the phase factorization at repeated eigenvalues, interpolation between the actual nodes, conversion of short gaps to count variance, and the Poisson estimate for cells around the periodic boundary. The 45,743 finite controls check count identities, bin separation and the explicit threshold in ordinary and optimized Python.
- The analytic result is a sufficient criterion for a deficit. No numerical or asymptotic estimate of the required shell count is asserted for the original fixed kick.
