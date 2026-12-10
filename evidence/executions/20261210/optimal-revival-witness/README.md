# Verification scope: optimal compact revival witnesses

The [proof](../../../../mathematics/fixed-map/optimal_bounded_trace_revival_witness.md)
separates minimum homogeneous Fourier energy, exact finite-width sine
variance, and a bounded use of an independently given trace revival.
It does not certify any new fixed-strength sequence of such revivals.

From repository root, actually ran:

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -O computations/verification/replay_optimal_trace_revival_witness.py
python -O -m unittest discover -s computations/maintenance/tests -p test_optimal_trace_revival_witness.py
python -O -m unittest discover -s computations/maintenance/tests -p test_external_epoch_preservation.py
~~~

Five beta profiles were compared with independent beta moments and
Bessel quadrature cut off at finite frequency; a mass-zero
perturbation was checked through its cross and quadratic energies.
Five real-origin finite computations check Fourier recentering,
clipping and the difference between unmodulated and matched carrier
readout. These spectra are explicit clustered controls, not the
maintained model. Five Gauss–Legendre Nyström solves compare the
sine variance minimizer, the semicircle trial and the analytic
all-width interval; eigenvalues and integrals in these checks are
floating diagnostics, not interval certificates. A separately
implemented doubled-order Nyström check through L=32 agreed and
confirmed the optimizer's positive interior endpoint trace.
The rational first-four-term Fourier guard is exact.

Lean 4.33.1/Mathlib compiled TraceRevivalDeficit. The exact Lean
scope is the clipping and positive-part identity and rational
cosine-series witness, not the fractional or sine variational law.
