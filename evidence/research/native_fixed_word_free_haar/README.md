# TRACE-993 fixed-word derivative checks

From the repository root, run:

    python computations/verification/replay_native_fixed_word_free_haar.py

The deterministic exact output is in expected.jsonl. The replay uses only
rational and integer arithmetic. It checks the ordinary Weyl half-shift,
the native Hessian, nilpotent shears, the cyclic rank-one trace coefficient,
and reduced carrier normal forms. Repeat under Python optimization -OO.

These finite fixture checks support the conventions and algebra used in
the proof. The analytic Egorov/displaced-support argument is what proves
the fixed-word limit. No computation here demonstrates local spectral
statistics or a growing-length limit.
