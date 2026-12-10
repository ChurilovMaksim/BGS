# Verification scope: resolved Pell trace mesh

The [proof](../../../../mathematics/fixed-map/pell_resolved_trace_energy.md)
estimates signed amplitudes on the actual matched clocks at varying
coupling, the normalized initial mean-square discrepancy uniformly
over initial horizons, and the weighted total variation from a
moving reference clock. The normalized cutoff in the very long
scale is controlled in an absolute, not relative, norm. Arbitrarily
translated windows have a distinct recurrence counterexample.

From the repository root, actually executed:

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python -O computations/verification/replay_pell_resolved_trace.py
~~~

There are 60 finite sampling-vs-integrated-H1 controls for nonconstant
complex Fourier fields. For odd periods 5, 7 and 9 (dimensions 41,
239 and 1393), direct unitary powers and independently computed full
and resonant Poisson resolvents were compared at different physical
couplings, including the bare case. The largest respective errors
were 3.72e-15 and 3.34e-15 in the independent packet; the independently
derived exact truncation guard is below 4.93e-14. This is floating-point
reproduction with no interval claim about the eigensolver. At the
fixed broadening 0.8 the script also checks every initial horizon
from one through 8192; it does not infer a limit from a finite sweep.
See results.ndjson for this optimized replay.

Lean 4.33.1 with the repository Mathlib pin compiled
ResolvedTraceSampling; lean.txt records the printed axioms for
its four lemmas. This covers bin index spans, amplitude-to-energy
comparison and finite weighted sample bounds, not phase matching,
Sobolev embedding, the complete-circle moment theorem or the limit.
The literal fixed-parameter dimension asymptotic remains open.
