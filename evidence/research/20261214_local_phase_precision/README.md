# The limitation of centered physical packet data

- BGS-TRACE-685. [Analytic proof](../../../mathematics/fixed-map/physical_native_local_phase_precision_barrier.md).
- Independent audit: real tangent sign and nonlinear tuning, exact weighted chordal optimizer, integer-plane tilt (including even dimensions), physical periodic area rather than bare Haar at harmonic zero, exponential Fourier bandwidth, clock-shift orthogonality, and the Newton consistency barrier.
- The exact replay `python3 computations/verification/replay_native_physical_local_phase_precision_barrier.py` checks 264,600 rational harmonic products, the sharp tangent floor, and 4,418 cyclic-shift inputs. It does not evaluate the physical scalar traces. Lean 4.33.1 compiles `formalization/Bgs/LocalPhasePrecisionGuard.lean` for the displayed finite quarter-phase arithmetic, not the analytic proof.
- The modified arrays are diagnostic. They preserve exact moduli and prescribed scalar sums, and only approximate the centered data. They are not another physical map or even the power traces of one matrix with the same earlier clocks.
