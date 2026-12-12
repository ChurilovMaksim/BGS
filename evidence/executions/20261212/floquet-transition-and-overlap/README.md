# Finite Floquet transition and overlapping spectral slabs

From the repository root with assertions enabled:

- `python computations/verification/replay_native_finite_floquet_clock_transition.py`
- `python computations/verification/replay_native_finite_floquet_overlap_transport.py`

These runs reconstruct the exact dimensions, modular period and invariant
Weyl orbit classes; verify the directed moment/control inequalities; and
replay the finite numerical certificates using integer and rational
arithmetic. The first run covers 1,699,885 invariant classes at 93 periods
and the second 194,718 further classes at periods 201 through 208.
No large dense matrix is constructed and no floating eigensolve is used.

Independent review addressed the finite Floquet logarithm, the
orthogonal-slab comparison and the no-isolation transport argument.
