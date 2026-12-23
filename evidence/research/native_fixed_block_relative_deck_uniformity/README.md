# Fixed-block relative deck uniformity and rare-noise determinant stability

23 December 2026. **Scope:** For fine probability deck powers b>=43, the ordinary traceless matched-channel nuclear norm is <=C_tau q_tau^(b-43), and the incoherent affine net-grade law has the same relative uniformity over all grades. The averaged ordinary noisy-block squared trace is 1+O(q^b) conditional on at least one such block; the residual canonical sum is explicitly damped actual noiseless statistics. Scalar-removed determinant ratio tends to one uniformly at radii e^(-c/N) for z=e^(-s/N). Physical adjoint contraction or unmarked limit is not inferred.

**Independent review:** Independent audit of weighted permutation singular products and Holder, relative density Fourier inversion, noisy contraction expansion and scalar mode, low-output trace-class tails, atomless classical Koopman measures and uniform interior resolvent/Fredholm comparison. Exact finite affine convolution replay tests the probability composition only.

**Reproduction:**
- `python computations/verification/native_near_block_noise_kinetic_exact.py` and `python -OO computations/verification/native_near_block_noise_kinetic_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_fixed_block_relative_deck_uniformity.md`](../../../mathematics/fixed-map/native_fixed_block_relative_deck_uniformity.md). No new Lean certification or external peer review is asserted.
