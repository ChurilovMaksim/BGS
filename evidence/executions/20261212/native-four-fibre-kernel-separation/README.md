# Four-fibre kernel separation evidence

Run the following from the repository root with assertions enabled:

- `python computations/verification/replay_native_four_fibre_kernel_separation.py` checks the lifted Weyl, deck and bare metaplectic identities, rational bounds for the canonical test, and finite cyclic neighbour charging with repeated angles.
- `python computations/verification/replay_native_four_fibre_microscopic_numeric.py` checks the actual literal coupling 10^-80 at 145 digits. It compares all four identified matrices at seven odd dimensions and 140 finite trace comparisons; reversing the microscopic kick shift changes the result. It is not an interval verifier.

The first replay's rational and discrete checks are exact. The second replay's precision is observational. Neither verifies the semiclassical Egorov or Gibbs mixing arguments, which are supplied analytically and reviewed separately.
