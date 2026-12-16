# TRACE-807: actual Cayley spectral barriers

[Maintained proof](../../../mathematics/fixed-map/physical_native_41_cayley_spectral_barriers.md).

Run `python computations/verification/replay_cayley_spectral_barriers.py` from the repository root, and repeat with Python `-OO`. The two runs are byte-identical. Exact integers and fractions certify the barrier constants, dimensions, and strict form-factor comparisons; an independent BigInt implementation checked nine related guards. The verifier also enumerates the split dilation spectrum at the two smaller exponents 1 and 2 as a finite check of the multiplicity profile. It does not diagonalize U at exponent 31 or 32. The crossing argument and arithmetic norm estimate are analytic; none of these claims is a Lean certificate, a claim for exponent 33, or an asymptotic result.
