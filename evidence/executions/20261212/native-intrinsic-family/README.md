# Finite fixed-kick family checks and zero-coupling negative controls

Run from the repository root with assertions enabled:

```sh
python computations/verification/replay_native_intrinsic_family_exact.py
python computations/verification/replay_native_family_zero_trace.py
```

The first uses exact integers and fractions. It checks frequency radius nine,
32 nonzero literal corrected modes, a rational coefficient bound, 18,100
modular-mode identities, 4,000 missing-parity mutations, 2,500 deck and
endpoint checks, and exact numerical inequalities for the retained strip
and Gaussian constants. The second uses pinned mpmath 1.3.0 at 85 digits on
72 zero-kick finite traces for odd primes and composites. It has exact
rational labels, and its finite approximate sums and matrix products are
not interval enclosures; compare the error to the recorded threshold,
not a portable last-digit value. Missing-character and inverted-scalar
mutations fail. Neither program proves the uniform asymptotic.
