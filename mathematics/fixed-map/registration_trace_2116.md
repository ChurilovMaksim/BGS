# BGS-TRACE-2116: Power savings for the full compatible fourth and higher scalar moments at every Heisenberg clock

At every clock m comparable to N the complete average over compatible boundary characters saves a fixed positive power in every fixed scalar moment of order 2r, r>1, compared with N^(2r−2). This does not give a bounded fourth moment, Haar statistics, or the trace on the single zero-character fibre.

The full independent-source-checked proof is preserved, rather than replaced by this registration anchor:

- [native_full_compatible_scalar_moment_power_saving.md](native_full_compatible_scalar_moment_power_saving.md), exact SHA-256 `8b385907b77fa3b7547cabfed97341004cb2ee78c9918078e0352277d975f989`.

Dependencies and scope: Exact second moment, native Bloch loop, strict geometric pressure inequality, Gibbs large deviations, the uniform all-twist frame comparison and the homoclinic density, respectively. TRACE1483 gives an optional numerical Hölder exponent; only positivity is needed.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
